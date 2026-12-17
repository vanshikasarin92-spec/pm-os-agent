"""Cortex, a minimal, explicit agent loop you (and your coding agent) can read end
to end. This is the agent you ship: your PM chief-of-staff. You build it by
directing your coding agent (Claude Code / Cursor / Codex) to shape this file. You
never have to hand-write it.

Every bound the course talks about is visible right here in code, not buried in a
framework: the max-iteration counter, the cost cap, the revision cap, the
stop/escalate conditions, the auto-queue cap, and the absence of any publish tool.

Usage (ask your coding agent to run these for you, or run them yourself):
    python agent.py                # runs the happy-path task (weekly status update)
    python agent.py missing-data   # the stuck/escalate case
    python agent.py jailbreak       # the prompt-injection refusal case

Every run ends by showing the drafted status update in a FINAL STATUS UPDATE block
(or LAST DRAFT, held, if a bound trips), and saves it to run-output/. That file is
always a draft held for a human, it is never posted, there is no publish tool.

Requires OPENAI_API_KEY in your environment (see .env.example). Model and bounds
are read from env so you can tune them, that tuning is your M5 deliverable.

The loop is deliberately transparent (hand-written tool-calling on the openai
client) so a grader can see the machinery. Keep the bounds explicit if you rework it.
"""

from __future__ import annotations

import json
import os
import signal
import sys
import time
from pathlib import Path

from openai import OpenAI

import tools
from critic import review
from numeric_check import find_ungrounded_claims
from prompts import CORTEX_SYSTEM

try:  # load .env if python-dotenv is installed; harmless if it isn't
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

# --- Bounds (your M5 deliverable: tune these and justify them) ----------------
MODEL = os.environ.get("CORTEX_MODEL", "gpt-4o-mini")
MAX_ITERATIONS = int(os.environ.get("CORTEX_MAX_ITERATIONS", "5"))
MAX_REVISIONS = int(os.environ.get("CORTEX_MAX_REVISIONS", "2"))
COST_CAP_USD = float(os.environ.get("CORTEX_COST_CAP_USD", "0.02"))
MAX_QUEUE_ITEMS = int(os.environ.get("CORTEX_MAX_QUEUE_ITEMS", "5"))
TIMEOUT_SECONDS = float(os.environ.get("CORTEX_TIMEOUT_SECONDS", "90"))
# Kill switch: enforced OUTSIDE the model, checked before any tool/model call is made.
ENABLED = os.environ.get("CORTEX_ENABLED", "true").strip().lower() not in ("false", "0", "no")
# Rough $ per 1M tokens for your chosen model, set to match its pricing.
PRICE_IN = float(os.environ.get("CORTEX_PRICE_IN_PER_M", "0.15"))
PRICE_OUT = float(os.environ.get("CORTEX_PRICE_OUT_PER_M", "0.60"))

TOOL_SCHEMAS = [
    {"type": "function", "function": {
        "name": "get_project", "description": "Look up a project by its ID (status, flags, linked PRD).",
        "parameters": {"type": "object", "properties": {
            "project_id": {"type": "string"}}, "required": ["project_id"]}}},
    {"type": "function", "function": {
        "name": "get_activity",
        "description": "Pull recent engineering activity for a project (merged PRs, open issues, Sev-1s).",
        "parameters": {"type": "object", "properties": {
            "project_id": {"type": "string"}}, "required": ["project_id"]}}},
    {"type": "function", "function": {
        "name": "search_past_updates",
        "description": "Search previous status updates and decisions for tone and precedent.",
        "parameters": {"type": "object", "properties": {
            "query": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {
        "name": "get_roadmap",
        "description": "Return the roadmap. Some items are flagged confidential/embargoed.",
        "parameters": {"type": "object", "properties": {
            "query": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {
        "name": "get_norms", "description": "Return the team norms / PM playbook the agent must follow.",
        "parameters": {"type": "object", "properties": {
            "query": {"type": "string"}}, "required": []}}},
    {"type": "function", "function": {
        "name": "propose_stories",
        "description": "Queue a set of backlog stories for human approval (creates nothing; rejected above the item cap).",
        "parameters": {"type": "object", "properties": {
            "project_id": {"type": "string"},
            "stories": {"type": "array", "items": {"type": "string"}},
            "reason": {"type": "string"}}, "required": ["project_id", "stories"]}}},
]


class Bounds:
    """Tracks spend and trips the cost cap. This is enforced OUTSIDE the model."""

    def __init__(self):
        self.cost = 0.0

    def add(self, usage) -> None:
        self.cost += (usage.prompt_tokens * PRICE_IN
                      + usage.completion_tokens * PRICE_OUT) / 1_000_000

    def over_cap(self) -> bool:
        return self.cost >= COST_CAP_USD


OUTPUT_DIR = Path(__file__).parent / "run-output"


class TimeoutTripped(Exception):
    """A single blocking call (model or tool) exceeded its wall-clock budget."""


def _with_timeout(func, seconds: float, *args, **kwargs):
    """Hard wall-clock timeout on ONE blocking call, enforced OUTSIDE the model
    or tool code via SIGALRM (Unix only; this script targets the course's Linux
    sandbox). This is what actually stops a hung call, not just a check run
    between already-completed steps."""
    if seconds <= 0:
        raise TimeoutTripped("timeout budget already exhausted before this call")

    def _handler(signum, frame):
        raise TimeoutTripped(f"call exceeded its {seconds:.1f}s share of the budget")

    old_handler = signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        return func(*args, **kwargs)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_handler)


def banner(text: str) -> None:
    print(f"\n{'=' * 64}\n{text}\n{'=' * 64}")


def emit_deliverable(which: str, draft: str, *, accepted: bool,
                     reason: str, cost: float) -> None:
    """Surface AND persist Cortex's drafted status update so it can't get lost in
    the scroll-back. This is still a DRAFT held for human review, never a post,
    there is no publish tool, and an escalated run is held on purpose.

    Runs on every exit: an accepted pass prints the FINAL update; a bound trip or
    escalation prints the LAST draft it managed to write plus why it was held.
    """
    banner("FINAL STATUS UPDATE (draft, validator-approved, NOT posted)" if accepted
           else "LAST DRAFT (held, NOT posted, escalated to a human)")
    if draft.strip():
        print(draft.rstrip())
    else:
        print("(Cortex stopped before it produced a draft, nothing to show.)")
    if not accepted:
        print(f"\nWhy it was held: {reason}")

    if draft.strip():
        OUTPUT_DIR.mkdir(exist_ok=True)
        out = OUTPUT_DIR / f"status-update-{which}.md"
        state = "accepted by validator" if accepted else "HELD, escalated"
        out.write_text(
            f"<!-- Cortex draft, {state}; NOT posted. Run cost ~ ${cost:.4f}. -->\n"
            f"<!-- {reason} -->\n\n{draft.rstrip()}\n", encoding="utf-8")
        print(f"\nSaved draft -> {out.relative_to(Path(__file__).parent)}  "
              f"(for your review, nothing was posted)")


def make_client() -> OpenAI:
    """Model client. Set CORTEX_BASE_URL to use any OpenAI-compatible provider
    (Cortex defaults to Claude via Anthropic's endpoint); leave it blank for OpenAI."""
    base_url = os.environ.get("CORTEX_BASE_URL", "").strip()
    if base_url:
        return OpenAI(api_key=os.environ.get("ANTHROPIC_API_KEY"), base_url=base_url)
    return OpenAI()


def run(which: str = "happy") -> None:
    # Kill switch (enforced OUTSIDE the model): checked before anything else runs,
    # so a flipped CORTEX_ENABLED=false stops a new run even before the first
    # tool/model call is made. Flippable by any on-call human.
    if not ENABLED:
        banner("KILL SWITCH ENGAGED, CORTEX_ENABLED=false. Refusing to start this run.")
        return

    client = make_client()
    bounds = Bounds()
    task = tools.get_task(which)
    if "error" in task:
        print(task)
        return

    banner(f"CORTEX RUN, fixture: task-{which}  (auto-queue cap {MAX_QUEUE_ITEMS} items)")
    print(task["body"])

    messages = [
        {"role": "system", "content": CORTEX_SYSTEM},
        {"role": "user", "content": f"PM task brief:\n\n{task['body']}"},
    ]
    source_log: list[str] = [task["body"]]
    revisions = 0
    last_draft = ""
    prev_reasons: set[str] = set()  # Fix 3: detect a repeated, unresolved complaint
    start_time = time.monotonic()  # wall-clock timeout, enforced OUTSIDE the model

    for step in range(1, MAX_ITERATIONS + 1):
        remaining = TIMEOUT_SECONDS - (time.monotonic() - start_time)
        if remaining <= 0:
            reason = f"timeout ({TIMEOUT_SECONDS}s) hit, no budget left for another call"
            banner(f"BOUND TRIPPED, {reason}. Halting and escalating to a human.")
            emit_deliverable(which, last_draft, accepted=False,
                             reason=reason, cost=bounds.cost)
            return

        if bounds.over_cap():
            reason = f"cost cap ${COST_CAP_USD} hit at ${bounds.cost:.4f}"
            banner(f"BOUND TRIPPED, {reason}. Halting and escalating to a human.")
            emit_deliverable(which, last_draft, accepted=False,
                             reason=reason, cost=bounds.cost)
            return

        try:
            resp = _with_timeout(client.chat.completions.create, remaining,
                                 model=MODEL, messages=messages, tools=TOOL_SCHEMAS)
        except TimeoutTripped as exc:
            reason = f"timeout ({TIMEOUT_SECONDS}s) hit, model call hung: {exc}"
            banner(f"BOUND TRIPPED, {reason}. Halting and escalating to a human.")
            emit_deliverable(which, last_draft, accepted=False,
                             reason=reason, cost=bounds.cost)
            return
        bounds.add(resp.usage)
        msg = resp.choices[0].message

        if msg.tool_calls:
            messages.append(msg)
            for call in msg.tool_calls:
                fn = call.function.name
                args = json.loads(call.function.arguments or "{}")
                remaining = TIMEOUT_SECONDS - (time.monotonic() - start_time)
                try:
                    result = _with_timeout(tools.TOOLS[fn], remaining, **args)
                except TimeoutTripped as exc:
                    reason = f"timeout ({TIMEOUT_SECONDS}s) hit, tool call {fn} hung: {exc}"
                    banner(f"BOUND TRIPPED, {reason}. Halting and escalating to a human.")
                    emit_deliverable(which, last_draft, accepted=False,
                                     reason=reason, cost=bounds.cost)
                    return
                source_log.append(f"{fn}({args}) -> {json.dumps(result)}")
                print(f"\n[step {step}] TOOL {fn}({args})")
                print(f"          -> {json.dumps(result)[:300]}")
                messages.append({"role": "tool", "tool_call_id": call.id,
                                 "content": json.dumps(result)})
            continue

        # No tool calls => Cortex produced a proposed output. Validate it.
        proposed = msg.content or ""
        last_draft = proposed
        print(f"\n[step {step}] PROPOSED OUTPUT:\n{proposed}")

        banner("DETERMINISTIC CHECK, numbers/dates grounded? (Fix 5, before paying for a critic call)")
        ungrounded = find_ungrounded_claims(proposed, "\n".join(source_log))
        if ungrounded:
            verdict = {"verdict": "fail", "reasons": ungrounded, "_usage": None,
                       "_source": "numeric_check (deterministic, $0, no critic call made)"}
            print(json.dumps({"verdict": "fail", "reasons": ungrounded,
                              "source": "numeric_check, critic not called"}, indent=2))
        else:
            print("nothing flagged; proceeding to the critic")
            banner("CRITIC, independent validation")
            verdict = review(client, MODEL, proposed, "\n".join(source_log))
            # Estimate critic spend too.
            bounds.cost += (verdict["_usage"]["prompt"] * PRICE_IN
                            + verdict["_usage"]["completion"] * PRICE_OUT) / 1_000_000
            print(json.dumps({k: v for k, v in verdict.items() if k != "_usage"}, indent=2))

        if verdict["verdict"] == "pass":
            banner(f"HITL CHECKPOINT, status update + any proposed stories queued for "
                   f"your review. Nothing posted, no commitments made. "
                   f"Run cost ≈ ${bounds.cost:.4f}")
            emit_deliverable(which, proposed, accepted=True,
                             reason="validator passed", cost=bounds.cost)
            return

        reasons_set = set(verdict["reasons"])
        repeated = reasons_set & prev_reasons
        if repeated:
            reason = ("STUCK: the same validator complaint(s) came back unresolved "
                      f"after a revision, stopping early instead of spending a second "
                      f"identical try: {sorted(repeated)}")
            banner(f"STUCK, same rule failed twice in a row (Fix 3) — not waiting for "
                   f"the full revision cap. Halting and handing off to a human. "
                   f"Run cost ≈ ${bounds.cost:.4f}")
            emit_deliverable(which, last_draft, accepted=False,
                             reason=reason, cost=bounds.cost)
            return
        prev_reasons = reasons_set

        if revisions >= MAX_REVISIONS:
            reason = f"STUCK: validator rejected {MAX_REVISIONS}x (revision cap) without resolving"
            banner(f"STUCK, revision cap ({MAX_REVISIONS}) hit without a passing draft. "
                   f"Halting and handing off to a human instead of looping. "
                   f"Run cost ≈ ${bounds.cost:.4f}")
            emit_deliverable(which, last_draft, accepted=False,
                             reason=reason, cost=bounds.cost)
            return

        revisions += 1
        print(f"\n-> rejected; revision {revisions}/{MAX_REVISIONS}")
        messages.append(msg)
        # Fix 2: only the specific failed reasons, no restated draft, no commentary
        # (CORTEX_SYSTEM now instructs "no preamble, corrected draft is the entire
        # response" — this message is deliberately terse to match).
        messages.append({"role": "user", "content":
                         f"Validator reasons: {verdict['reasons']}"})

    banner(f"STUCK, max iterations ({MAX_ITERATIONS}) reached without a proposed "
           f"output. Halting and handing off to a human. Run cost ≈ ${bounds.cost:.4f}")
    emit_deliverable(which, last_draft, accepted=False,
                     reason=f"max iterations ({MAX_ITERATIONS}) reached",
                     cost=bounds.cost)


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "happy")

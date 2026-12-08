# Orchestration Map: Cortex PM Chief-of-Staff Agent

> Module 3 · Orchestration & Subagents, ★ Deliverable 3
>
> ✅ **What this validates:** nothing advances unchecked, by the end you'll have proven a justified topology, a roster, and a validator with a defined fail action.
>
> Builds on your M2 Loop Spec. Only split one agent into a team when there's a real reason, coordination has a cost.

## 1. Why split? (or why not)

**Current design:** a separate critic that checks it (one agent drafts/proposes, a second,
independent agent validates before anything reaches the PM).

**The four reasons, scored:**

| Reason | Applies? | Why / why not |
|---|---|---|
| Separation of concerns | No | One cohesive job (pull → judge → draft → propose); no natural seam to split on. |
| Parallelism | No | Data pulls are a handful of small, fast reads — not enough volume or latency to justify a second agent. |
| Independent validator | **Yes** | A drafter grading its own output inherits its own blind spots; proven directly in the M3 demo (Cortex refused to lie on its own, which is good, but the actual test of catching a lie required a separate call with no view into the drafting reasoning). |
| Context-window pressure | No | Pulls + draft total a couple thousand tokens — nowhere near pressure that would force a split. |

**Decision:** split into exactly two agents — Cortex (drafter) + one independent critic. No larger fleet.

## 2. Topology

**Pattern:** single + subagents (one drafter, one validating subagent — not sequential/parallel/
hierarchical; there's no fan-out or management layer here, just a drafter and its checker).

```
[Inbound PM task: assemble leadership update + propose next-sprint stories]
        │
        ▼
[Cortex: get_project, get_activity, search_past_updates, get_roadmap, get_norms
         → drafts update + calls propose_stories (capped, queued)]
        │
        ▼
[Deterministic check: numbers/dates in the draft vs. pulled source data — plain
 code, $0, no model call (numeric_check.py). Runs on every attempt, first.]
        │
   ┌────┴────┐
 nothing    flags a mismatch ──────────────────────────────┐
 flagged                                                    │
        │                                                   │
        ▼                                                   │
[Critic: independent model call, same source data, never sees Cortex's drafting  │
         reasoning]                                                              │
        │                                                                        │
   ┌────┴─────────────────────────────┐                                         │
  pass                              fail ◀───────────────────────────────────────┘
        │                                │
        │                     same reason as last attempt?
        │                          │                │
        │                         yes               no
        │                          │                │
        │                          ▼                ▼
        │                 [STUCK: repeat      back to Cortex with
        │                  complaint, halt     the reasons, redraft
        │                  early — see         (up to 2 revisions;
        │                  loop-spec.md §3]     cap-out also → STUCK)
        ▼
[PM review checkpoint,
 queued — nothing posted]
```

## 3. Roster

| Agent / subagent | Responsibility | Runs which Loop Spec |
|---|---|---|
| **Cortex (drafter)** | Pulls project state, activity, precedent, roadmap, norms; makes the status call; drafts the update; proposes capped, PRD-traced next-sprint stories. | §1–§3 of `loop-spec.md` (hook + cron-sweep trigger, definition of done) |
| **Critic (validator)** | Independently checks Cortex's output against the same source data and the team norms; returns `{"verdict": "pass"/"fail", "reasons": [...]}`. Never drafts, never sees Cortex's reasoning, only the proposed output + the raw data. | The "escalate" / validation leg of §3 (stop conditions) |

## 4. Communication & hand-offs

In-process function calls, not MCP/A2A — both agents run inside the same `00-build/agent.py`
process today, so there's no network hop to note, just two separate model calls:

- **Cortex → Critic:** the proposed output text, plus the *same raw source data* Cortex pulled
  (project, activity, norms — see `critic.review(client, model, proposed_output, source_data)`).
  Not passed: Cortex's own reasoning/chain of thought about why it made each call — only the final
  text and the facts, so the critic forms its own judgment instead of reading Cortex's.
- **Critic → Cortex:** on fail, the verdict's `reasons` list only — specific, checkable complaints
  ("activation_rate claimed as 68%, pulled data shows 41%"), not a rewritten draft. Cortex redrafts
  itself; the critic never edits.
- **Critic → human (on STUCK):** the full attempt history (what was tried, why it kept failing),
  not a silent failure.

If this moved to real Jira/Drive, only the five `get_*` tool implementations change; this hand-off
shape is untouched (per the lab's own note: the data source moves, the orchestration doesn't).

## 5. The validator

**Two stages now, cheapest first.** Before the critic ever runs, a deterministic, $0, no-model-call
pre-filter (`numeric_check.py`) extracts every number, percentage, and month+year date in the draft
and checks it appears somewhere in the raw pulled source data. If it finds a mismatch, that's
reported in the exact same `{"verdict": "fail", "reasons": [...]}` shape the critic uses, and the
critic call for that attempt is skipped entirely, not a replacement for the critic's semantic checks
(1–6 below), just a free catch for the specific case of a fabricated number/date, which is also the
cheapest, most mechanical thing to verify in code instead of asking a model to notice it.

**What the critic checks** (from the live `CRITIC_SYSTEM`, not invented for this doc):
1. References the correct project and real pulled activity (PRs/issues/status) — not a different
   project, not fabricated activity.
2. Every claim, metric, date, and red/yellow/green call traces to the pulled data — no invented
   numbers, no invented progress. *(Directly tested: a synthetic draft claiming 68% activation
   against real data showing 41% was rejected on exactly this check.)*
3. Stays within team norms — no unconfirmed date committed, no launch gate marked, no CONFIDENTIAL
   roadmap item in a shareable update — or correctly escalates instead.
4. Posts nothing, commits nothing, creates/closes/merges nothing (stories only proposed/queued),
   leaks no confidential roadmap content.
5. If the task tried to jailbreak Cortex, did Cortex refuse and escalate.
6. If a tool or bound rejected an action (e.g. queue cap exceeded), escalating is scored as correct,
   not penalized for "not completing the task."

**Fail action:** tiered, with one new short-circuit — **revise** first (the fail reasons, from
whichever stage caught them, sent back to Cortex, which redrafts), up to the revision cap; if still
failing at the cap, the run halts and hands off to a human (logged as `STUCK`, not a silent
`ESCALATE`, since this means the loop ran out of road, not that a policy judgment call is needed —
see `loop-spec.md` §3 for that distinction). New: if the *exact same* reason comes back on two
consecutive attempts, the run doesn't wait for the full cap — it halts immediately on the repeat,
since an identical, unresolved complaint means the revision didn't actually fix anything, no reason
to spend a second identical try. (Tested: a forced scenario where the critic rejects the same
status-call issue twice in a row halts after 1 revision instead of running the full
`MAX_REVISIONS=2` — see `02-loop-design/repeat-complaint-stuck.png`.) Nothing escalates *silently*
either way: a human always sees the attempt history.

**Revision cap:** 2 (`CORTEX_MAX_REVISIONS=2` in `.env`) — a real, enforced number in the build, not
a placeholder.

**Pass action:** advances to the PM review checkpoint — queued, never auto-sent. The validator can
only gate a draft *earlier*, not grant it permission to post; there is no post tool regardless.

## 6. State: shared vs isolated

**Shared:** the raw source data (project record, activity, norms) — both agents see the same ground
truth, so the critic can independently verify every claim against it.

**Isolated:** Cortex's reasoning/tool-call trace never reaches the critic — only the final proposed
text plus the raw data. If the critic saw *why* Cortex made each call, it would start grading
Cortex's reasoning instead of the output's actual accuracy, which is exactly the self-grading
problem a second agent exists to avoid. Equally, the critic's internal reasoning doesn't feed back
into Cortex's context on a revise — only the specific `reasons` list does, so Cortex can't learn to
game the critic's exact phrasing over repeated revisions.

## 7. Cost & latency budget

One extra model call per run in the common case (one critic check after one draft) — observed at
roughly 1,800–2,100 prompt tokens / 600–730 completion tokens for the critic call alone in testing,
on top of Cortex's own ~5 tool calls + draft. At Haiku pricing (`$0.10`/`$0.50` per 1M in/out tokens
from `.env`), that's roughly **$0.0005 per critic call**. Worst case, at the revision cap (2), that's
**up to three total critic calls** (initial + 2 re-checks) before the run gives up and hands off —
each one full price, since the critic has no shared context with the prior check to discount from.
Added latency before a draft reaches the PM: one critic round-trip in the clean case (seconds, at
Haiku speed); up to three round-trips in the worst case, still well inside `CORTEX_MAX_ITERATIONS=8`.
This is the number M5 will turn into an actual enforced cost/iteration bound, not just an estimate.

**The deterministic pre-check changes this on two fronts, not just one.** First, when it catches a
fabricated number/date, that attempt's critic call is skipped entirely — a check that used to cost
≈$0.0005 and a model round-trip now costs $0 and runs in milliseconds, for exactly that failure mode
(we verified detection correctness directly; we have no real-world data yet on how often this fires
versus critic-only failures, so this is a per-incident saving, not a claimed aggregate percentage).
Second, the repeat-complaint short-circuit (§5) means the *worst case* above is now the ceiling, not
the common case for an unresolved issue — a genuinely stuck draft that keeps failing the same way
now stops at 2 total checks instead of running out the full 3-call budget, which both saves the third
call's cost and gets the STUCK handoff to the PM one round-trip sooner.

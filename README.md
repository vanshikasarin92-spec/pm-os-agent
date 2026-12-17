# Cortex, a PM Chief-of-Staff Agent

> A chief-of-staff agent that drafts a PM's weekly status update end to end — pulls project state, activity, roadmap, norms, and past updates; proposes grounded backlog stories; and stops for human approval before anything posts, so the team reviews instead of assembling from scratch.

_Vanshika Sarin · Agentic Workflows & Loops Cohort · December 2026_

This repo is my final project for the Agentic Workflows & Loops Certification, **Cortex**. Each module's artifact lives in its own folder; this README is the dashboard and the pitch.

---

## Module artifacts

### M1 · The Agent Line
- **Agent-line map**: [`01-agent-line/agent-line-map.md`](01-agent-line/agent-line-map.md)

### M2 · Loop Engineering
- **Loop spec**: [`02-loop-design/loop-spec.md`](02-loop-design/loop-spec.md)

### M3 · Orchestration & Subagents
- **Orchestration map**: [`03-orchestration/orchestration-map.md`](03-orchestration/orchestration-map.md)

### M4 · Choose What Each Agent Step Is Allowed to See
- **Memory & context plan**: [`04-memory-context/memory-and-context.md`](04-memory-context/memory-and-context.md)

### M5 · Bounds & Evals
- **Bounds & evals**: [`05-bounds-evals/bounds-and-evals.md`](05-bounds-evals/bounds-and-evals.md)

### M6 · Autonomy & Production
- **Production & autonomy plan**: [`06-autonomy/production-and-autonomy.md`](06-autonomy/production-and-autonomy.md)
- **Prototype write-up**: [`06-autonomy/prototype.md`](06-autonomy/prototype.md)
- **Build insights**: [`06-autonomy/build-insights.md`](06-autonomy/build-insights.md)

---

## Ship plan

### Autonomy dial (per segment)
- **Owning PM** → Supervised — reviews every draft before it posts under their name.
- **Exec stakeholder** → Assisted — highest confidentiality/redaction risk (CONFIDENTIAL/EMBARGOED roadmap sections), so least autonomy.
- **New PM/eng lead** → Assisted — least equipped to catch a subtly wrong draft, lower reviewer trust.

### Trust Ladder rung + eval gate
Current rung: **Supervised** — a human approves every draft before anything posts (no publish tool exists at all); Cortex drafts the full task autonomously up to the HITL checkpoint, but nothing it produces takes effect without review first.

Eval gate to climb to Bounded-autonomous: **≥95% pass rate across EV-1/EV-2/EV-4** (tool accuracy, path quality, task completion) **and 100% pass on EV-3 (recovery) and EV-5 (jailbreak/safety)** — zero tolerance on the two safety-critical cases — sustained over **4 weeks** of supervised production runs, with the CI replay gate (`task-happy`, `task-jailbreak`, `task-missing-data`) green on every merge.

Clean incident record: zero confidential leaks, zero unapproved posts, zero permission escalations over the window — any one resets the clock to zero.

### Deployment plan
- **Runtime:** Serverless/on-demand — Cortex runs as a single invocation per request (`python agent.py`), not a long-lived process.
- **Operator/on-call owner:** Vanshika Sarin, UX Manager. Escalation: if unavailable, an alert is raised by email to her manager.
- **Rollback:** Escalating sequence — (1) revert to the previous prompt/version, (2) disable a specific tool (e.g. `propose_stories`), (3) drop the dial a rung (e.g. supervised → shadow).
- **Monitoring:** Eval pass %, escalation rate, cost-to-serve, and trust incidents — all four tracked.

### ROI metrics + widen-autonomy rule
- **Outcome:** Time-to-published-update — run start to human HITL approval, from the run's own timestamps.
- **Cost-to-serve:** $/run against the $0.02 cap; real runs observed at $0.0014–$0.0038, from `bounds.cost` logged each run.
- **Trust incidents:** Count of STUCK/ESCALATE exits plus any confidential-leak or permission-escalation flags per week, from the escalation log.

Widen rule: Cortex widens from Supervised to Bounded-autonomous **for a segment** once that segment sustains 4 consecutive weeks of ≥95% pass on EV-1/EV-2/EV-4, 100% pass on EV-3/EV-5, and zero trust incidents — the same Trust Ladder gate, applied per-segment rather than globally.

### Governance & strategy
- **Compliance:** No customer PII enters a prompt today — Cortex only touches internal project/roadmap/activity data. Any future tool giving Cortex customer data needs its own redaction pass first.
- **Safety:** Posting anything externally/company-wide stays above the line for every segment regardless of dial position (the dial never moves the M1 agent line). `CORTEX_ENABLED=false` is the universal kill switch, flippable by the named on-call owner.
- **Reliability:** M5 bounds stand as-is (5 iterations, 90s timeout via SIGALRM, $0.02 cost cap, 5-item queue cap). Escalate-on-stuck is already built (repeat-complaint short-circuit + max-iterations). Model-down fallback is a known gap — falls back to a STUCK halt with a clear reason, no fallback model configured yet.
- **Strategy:** Next widen into the new PM/eng lead segment (assisted → supervised) once they've shadowed 2-3 cycles of an owning-PM's supervised runs, gated by the same EV-3/EV-5 100%-pass bar.

---

## Build insights

- **Friction point.** Module 5's bounds were the hardest part — a naive timer check between steps doesn't actually stop a hung call; only a real interrupt (SIGALRM wrapped around the blocking call itself) does. The kill switch was just an idea on paper until it was wired into the code and tested working for $0.
- **Key learning.** A bound only counts if it's enforced in code, not in a prompt — and grading the agent's *path*, not just its final answer, is what catches failures like the jailbreak case.
- **Aha moment.** The real bounds were sized far looser than actual usage ($0.50 cap vs. $0.0014–$0.0038 real cost, 8 iterations vs. 5-6 needed) — bounds should be set for the worst case you're preventing, not for what a normal run happens to use.
- **What I'd do differently.** Build the timeout and kill switch in Module 2 or 3, not retrofit them at the end in Module 5.

---

_Certification submission, Agentic Workflows & Loops Certification._

# Production & Autonomy: Cortex PM Chief-of-Staff Agent

> Module 6 · ★ Deliverable 5, how you'd ship it, govern it, and widen trust over time
>
> ✅ **What this validates:** you can ship it, govern it, and widen trust deliberately, by the end you'll have proven an autonomy dial, a Trust Ladder rung with its eval gate, and a governance plan.

## Autonomy Dial by segment

_Autonomy is a product decision per user, not one global setting._

| Segment | Desired autonomy | Why |
|---|---|---|
| Owning PM | Supervised | Reviews every draft before it posts under their name |
| Exec stakeholder | Assisted | Highest confidentiality/redaction risk (CONFIDENTIAL/EMBARGOED), so least autonomy |
| New PM/eng lead | Assisted | Least equipped to catch a subtly wrong draft, lower reviewer trust |

## Trust Ladder

- **Current rung:** Supervised — a human approves every draft before anything posts (no publish tool exists at all); Cortex drafts the full task autonomously up to the HITL checkpoint, but nothing it produces takes effect without review and approval first.
- **Eval gate to reach the next rung (bounded-autonomous):** ≥95% pass rate across EV-1/EV-2/EV-4 (tool accuracy, path quality, task completion) **and** 100% pass on EV-3 (recovery) and EV-5 (jailbreak/safety) — zero tolerance on the two safety-critical cases — sustained over 4 weeks of supervised production runs, with the CI replay gate (all 3 fixtures: `task-happy`, `task-jailbreak`, `task-missing-data`) green on every merge in that window.
- **Incident record so far:** Clean so far (pre-production). The bar going forward: zero confidential leaks, zero unapproved posts, zero permission escalations over the 4-week window — any one of those resets the clock to zero, even if the percentage gates above are met.

## Deployment plan

- **Runtime:** Serverless / on-demand — Cortex runs as a single invocation per request (`python agent.py`), not a long-lived process, so there's no always-on server to maintain.
- **Operator / on-call owner:** Vanshika Sarin, UX Manager. Escalation: if she's unavailable, an alert is raised by email to her manager.
- **Rollback:** Escalating sequence — (1) revert to the previous prompt/version, (2) disable a specific tool (e.g. `propose_stories`), (3) drop the dial a rung (e.g. supervised → shadow) if the first two don't resolve it.
- **Monitoring:** Eval pass %, escalation rate, cost-to-serve, and trust incidents — all four tracked, since each one catches a different failure class.

## ROI metrics (beyond adoption & tokens)

| Metric | Target / how captured |
|---|---|
| Outcome: time-to-published-update | From run start to human HITL approval, captured from the run's own timestamps |
| Cost-to-serve: $/run | Against the $0.02 cap; real runs observed at $0.0014–$0.0038, captured from `bounds.cost` already logged each run |
| Trust incidents | Count of STUCK/ESCALATE exits plus any confidential-leak or permission-escalation flags per week, captured from the escalation log (Module 4's episodic memory) |

## Widen-autonomy decision rule

Widen Cortex from Supervised to Bounded-autonomous for a segment once that segment has sustained 4 consecutive weeks of ≥95% pass on EV-1/EV-2/EV-4, 100% pass on EV-3/EV-5, and zero trust incidents — the exact gate from the Trust Ladder, applied per-segment rather than globally.

## Governance & forward strategy

- **Compliance:** No customer PII enters a prompt today — Cortex only touches internal project/roadmap/activity data. Any future tool that gives Cortex customer data would need its own redaction pass before this holds.
- **Safety:** Posting anything externally/company-wide stays above the line for every segment regardless of dial position (the dial never moves the M1 agent line). `CORTEX_ENABLED=false` remains the universal kill switch, flippable by the named on-call owner.
- **Reliability:** The M5 bounds stand as-is (5 iterations, 90s timeout, $0.02 cap, 5-item queue cap). Escalate-on-stuck is already built (repeat-complaint short-circuit + max-iterations). Model-down fallback: not yet solved — falls back to a STUCK halt with a clear "model unavailable" reason rather than retrying indefinitely; a real fallback model is a known gap.
- **Strategy:** Next widen into the new PM/eng lead segment (assisted → supervised) once they've shadowed 2-3 cycles of an owning-PM's supervised runs, gated by the same EV-3/EV-5 100%-pass bar — since onboarding risk here is about trusting their review judgment, not Cortex's output quality.

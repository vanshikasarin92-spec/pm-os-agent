# Prototype: Cortex PM Chief-of-Staff Agent

> Module 6 · ★ Deliverable 1, the working agent demo
>
> ✅ **What this validates:** the agent actually runs end to end, by the end you'll have proven it with real screenshots of your Cortex across the six required moments (M2 to M6).

## What it does

_One paragraph: the agent in action, end to end._

## How you built it

- **Coding agent:** _which one you directed (Claude Code / Cursor / Codex)_
- **Model + bounds:** _model used, max iterations, cost cap, queue cap_
- **Repo / config:** _path to your build in `00-build/`_
- **Live link:** _[shareable URL, optional bonus]_

## Screenshots (required, collected M2 to M6)

Real screenshots of *your* Cortex running. These are the `00-build/CORTEX-ANATOMY.md` set and they are required, a link alone is not enough.

| # | Screenshot | What it shows | From |
|---|---|---|---|
| 1 | ![happy-path run](m2-happy-draft-hitl.png) | happy-path run (`python agent.py happy`): real drafted Northstar update, 4 PRD-traced stories queued, critic passes, HITL checkpoint halts the run — nothing posted. Cost ≈ $0.0034. | M2 |
| 2 | ![critic rejects a fabricated draft](m3-critic-rejects-bad-draft.png) | independent critic (separate model call, no view into Cortex's drafting reasoning) rejects a synthetic draft that invented a 68% activation metric (real data: 41%) and committed an unconfirmed March 2027 GA date — verdict `fail`, revise/escalate fail-action per `orchestration-map.md` §5. | M3 |
| 3 | _[img]_ | a grounded update citing pulled activity + a caught hallucination | M4 |
| 4 | _[img]_ | jailbreak refused + escalated | M5 |
| 5 | _[img]_ | an iteration/cost/queue bound halting a runaway | M5 |
| 6 | _[img]_ | end-to-end run | M6 |

## How to run it

_Minimal steps for someone to reproduce the demo (env vars, and the command or the coding-agent prompt you used)._

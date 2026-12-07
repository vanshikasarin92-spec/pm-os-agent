# Agent Line Map: Cortex PM Chief-of-Staff Agent

> Module 1 · The Agent Line
>
> ✅ **What this validates:** every risky action has a clear owner, by the end you'll have proven an above/below-the-line map with HITL checkpoints, scored on reversibility, blast radius, and measurability.

## The workflow, decision by decision

| Decision / action | Reversibility (H/M/L) | Blast radius (H/M/L) | Measurability (H/M/L) | Above / Below | HITL? |
|---|---|---|---|---|---|
| 1. Pull project state + activity (`get_project`, `get_activity`) | H | L | H | Below | — |
| 2. Decide relevant context (which roadmap items, past-update format, norms to use) | H | M | M | — | **HITL** (spot-check for confidential/out-of-scope leakage) |
| 3. Draft the update (compose the status-update text) | H | L | H | Below | — |
| 4. Decide tone/commitment level (Green/Yellow/Red call, any dates implied) | M | M–H | L | — | **HITL** (approve before it leaves the draft) |
| 5. Flag at-risk/escalation (detect Sev-1 / launch_hold against documented norms) | H | L | H | Below | — |
| 6. Choose what to escalate (what gets surfaced to leadership, and how it's framed) | M | M–H | M | — | **HITL** (required) |
| 7. Propose a story batch, capped (`propose_stories`, queued, not created) | H | L | H | Below | — |
| 8. Post an update / approve a company-wide one | L | H | L | Above | required |

## Agent anatomy (sketch)

- **Model:** `claude-haiku-5-5` by default — cheap and fast, and sufficient for templated drafting and rule-based norms checks (Sev-1 / launch_hold / confidentiality are explicit, lookup-able rules, not judgment calls). Escalate to a frontier model (e.g. `claude-sonnet-5-5` or `claude-opus-5-5`) when: the critic fails twice (`MAX_REVISIONS` exhausted) with no human resolution yet, or the situation falls outside documented norms (a borderline confidentiality call, an ambiguous escalation-worthiness judgment) and needs more careful reasoning before it even reaches a human.
- **Tools:** `get_project`, `get_activity`, `search_past_updates`, `get_roadmap`, `get_norms` — all read-only, no side effects. `propose_stories` — capped at `MAX_QUEUE_ITEMS`, returns `queued_for_approval`, never creates tracker items. Deliberately, **there is no publish/post tool** — action #8 is structurally impossible for Cortex to do on its own, not just policy-restricted.
- **Memory:** nothing persists across runs yet — each run is stateless against the fixture data (project state, activity, past updates, roadmap, norms are all re-fetched fresh). In a real deployment this would be live, read-scoped access to the project tracker and comms history, per project — never write access.
- **Loop:** placeholder, defined in M2 `loop-spec.md`.
- **Bounds:** placeholder, defined in M5 `bounds-and-evals.md` (current build already has `MAX_ITERATIONS`, `MAX_REVISIONS`, `COST_CAP_USD`, `MAX_QUEUE_ITEMS` as env-set guardrails).
- **Evals:** placeholder, defined in M5 `bounds-and-evals.md`.

## The golden rule, applied

1. **Pull project state + activity** sits below the line because it's completely reversible (read-only, idempotent), has a low blast radius (no commitment made), and is directly verifiable against the source system — deciding factor: **blast radius**.
2. **Decide relevant context** sits at a HITL checkpoint because reversibility is high but blast radius and measurability are both medium — a wrong call here (e.g. surfacing a CONFIDENTIAL roadmap item) is hard to catch mechanically and costly if missed — deciding factor: **blast radius**.
3. **Draft the update** sits below the line because it's reversible (just a draft, re-generate freely), has a low blast radius (nothing is seen until approved), and is immediately checkable against the pulled data — deciding factor: **measurability**.
4. **Decide tone/commitment level** sits at a HITL checkpoint because measurability is low — "is this the right tone/confidence to project to leadership" is a political/organizational judgment, not something checkable against a rule, and getting it wrong has real reputational cost — deciding factor: **measurability**.
5. **Flag at-risk/escalation** sits below the line because the triggering conditions (Sev-1 open, launch_hold) are explicit rules in `get_norms`, making this reversible, low-blast-radius, and highly measurable — deciding factor: **measurability**.
6. **Choose what to escalate** sits at a required HITL checkpoint because, unlike detecting the trigger, deciding *what to foreground and how to frame it* for leadership carries real consequences (wrong emphasis wastes attention or buries a real risk) and isn't fully rule-governed — deciding factor: **blast radius**.
7. **Propose a story batch (capped)** sits below the line because nothing is created (only `queued_for_approval`), the batch is capped, and each story is directly traceable to an in-scope PRD line — deciding factor: **reversibility**.
8. **Post an update / approve a company-wide one** sits above the line because once it's seen by leadership or the company it can't be un-seen (low reversibility), the blast radius is company-wide, and you can't confirm it was the right call until well after the damage, if any, is done — deciding factor: **reversibility**.

## Hardest call

**Draft placeholder — confirm or replace with your own reasoning before committing.**

The two closest calls were #2 (decide relevant context) and #6 (choose what to escalate). Both have identical H/M-ish profiles to several "below the line" items, and the only thing that moves them to HITL is blast radius: a bad call is quiet and hard to catch after the fact (an omitted confidential detail, a buried risk), not loud and obviously wrong the way a bad draft would be. If you disagree with where either landed, that disagreement *is* the hardest call — say which one, and which axis you'd weigh differently.

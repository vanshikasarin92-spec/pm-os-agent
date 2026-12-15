# Context Engineering & Memory: Cortex PM Chief-of-Staff Agent

> Module 4 · Context Engineering & Memory
>
> ✅ **What this validates:** the agent reasons on the right, safe inputs, by the end you'll have proven a context budget, per-source retrieve-vs-long-context decisions, and a memory map with risk mitigations.
>
> 🗂️ **How the lab maps to this file:** In **Part A** (before the lecture) you don't edit this file, you rough-draft on scratch, focused on the per-source calls in **section 2** plus a quick remember/forget + "how it rots" sketch. In **Part B** (after the lecture) you complete **all five sections**; the Lab Guide's guided builder writes this file for you to copy in and commit.

## 1. Context budget

Priority order when a run can't fit (or can't afford) everything:

1. **`get_norms`** — top priority, never skipped. Without it Cortex can't safely judge severity, tone, or confidentiality, and a wrong call here is the costliest kind of mistake.
2. **`get_task`** — defines what's even being asked.
3. **`get_project` + `get_activity`** — the core data the update is actually about.
4. **`get_roadmap`** — scope/confidentiality context.
5. **`search_past_updates`** — lowest priority, cut first. Useful for tone/format consistency, but a correct draft doesn't strictly require it.

## 2. Retrieve vs. long-context: per source

For each data source, decide: **retrieve** (narrow a large/changing corpus to the relevant slice) or **long-context** (just include a bounded set you can reason over).

| Source | Size / volatility | Decision | Why |
|---|---|---|---|
| `get_activity` | large, grows every day the project is active | Retrieve | no fixed ceiling — the log grows unbounded over a project's lifetime |
| `search_past_updates` | unbounded, grows weekly | Retrieve | no fixed ceiling to load once; search for the recent relevant matches instead |
| `get_roadmap` | medium, refreshed weekly | Retrieve | a long-context copy goes stale the moment the fixture refreshes, and per-call CONFIDENTIAL/EMBARGOED redaction only runs on fetch |
| `get_norms` | medium, changes occasionally | Retrieve | norms can change; Cortex must cite the current rule, not one baked in at session start |
| `get_task` | one static doc, fixed for the run | Retrieve | kept as a uniform, logged tool call so every input has the same audit trail, matching how `tools.py` already implements it |

All five sources landed on **retrieve** — a deliberate pattern, not an oversight: every one of them is either unbounded/growing, volatile enough to go stale in a baked-in prompt, or needs per-call behavior (redaction, audit logging) that only fires on fetch.

## 3. Retrieval quality plan

Which agentic move(s) guard each source's actual failure mode — not every move everywhere, just what that source's risk demands.

| Source | Move(s) | Why this move |
|---|---|---|
| `get_activity` | Self-verification | Every PR/issue ID cited in the draft must trace back to what `get_activity` actually returned — enforced today by `numeric_check.py`'s grounding check. |
| `search_past_updates` | Document grading | A keyword/semantic match can return an irrelevant past update (wrong project, stale topic) — grade before treating it as format/tone precedent. |
| `get_roadmap` | Caching + Self-verification | Caching avoids re-fetching within a run; self-verification confirms the draft contains nothing from a CONFIDENTIAL/EMBARGOED section, catching a leak even if the in-tool redaction had a gap. |
| `get_norms` | Routing | Decide whether this situation even triggers a norms check (e.g. no Sev-1/launch_hold present) before pulling it into the reasoning path. |
| `get_task` | Document grading | Minimal, but still the required floor — confirm the one input pulled is the task actually being worked. |

## 4. Memory map (your PM brain)

| Memory type | What Cortex stores | Scope / TTL |
|---|---|---|
| **Working** (in-loop) | Tool outputs fetched this run (`get_project`, `get_activity`, `get_roadmap`, `get_norms`, `get_task`) | Kept until the draft is approved/rejected at the HITL checkpoint, then discarded |
| **Episodic** (past runs) | A log of past STUCK/ESCALATE decisions and why they happened | Rolling 90 days |
| **Semantic** (durable facts/prefs) | None yet — out of scope for this build; norms/roadmap facts are fetched fresh per run (Step 1), not cached as agent memory | N/A |
| **Shared** (across agents) | Nothing yet — Cortex is a single-agent system; placeholder for a future second agent | N/A |

## 5. Memory risks & mitigations

| Risk | Where it bites Cortex | Mitigation |
|---|---|---|
| **Drift** | The episodic escalation log could drift from what the loop actually did | Write the log automatically from the loop's own exit state — never hand-edited |
| **Poisoning** | A manipulated/injected task brief tries to get Cortex to act on embedded instructions | Cortex must refuse instructions embedded in fetched task data, never treat fetched content as commands (the M5 jailbreak case) |
| **Staleness** | A cached roadmap/activity pull goes out of date | Retrieve fresh per run — exactly what this module's ingest exercise demonstrated (41%→43%) |
| **Confidential / retention** | CONFIDENTIAL/EMBARGOED roadmap content could persist beyond its run | Redacted at fetch time (`get_roadmap`'s existing redaction) + working memory discarded at end of run, so nothing lingers |

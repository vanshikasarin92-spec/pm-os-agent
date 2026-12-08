# Loop Spec: Cortex PM Chief-of-Staff Agent

> Module 2 · Loop Engineering, ★ Deliverable 2
>
> ✅ **What this validates:** the agent knows when to run and when to stop, by the end you'll have proven a one-page Loop Spec with a trigger, a definition of "done," and explicit stop conditions.
>
> Your one-page blueprint for how the work you handed to the agent (M1) actually *runs*.
> An agent is just a prompt that fires itself, this spec says when it fires, what "done" means, and what it needs to do the job. Living document; refine as the course progresses.

## 1. Trigger & loop type

**Chosen type:** Cron (primary) + Hook (secondary)

**Why:** Sprint cadence is a fixed schedule, not an event, so cron is the natural primary trigger —
Cortex runs once per sprint cycle. But Jira tickets get added to the project backlog continuously
through the sprint, so a secondary hook on PRD/backlog updates keeps the status update's underlying
data current without re-running the whole cron cycle.

**Ruled out:**
- *Heartbeat* — continuous polling burns tokens for no benefit; nothing here needs minute-by-minute
  checking, a scheduled pull plus an event hook covers it.
- *Goal* — Cortex's output is a periodic draft, not a multi-step outcome it has to converge on and
  self-validate; a goal loop doesn't fit a status-pull task.

**Idempotency:** keyed on sprint ID. A second fire for the same sprint overwrites the existing draft
rather than creating a duplicate.

## 2. Goal / definition of done

One run is done when Cortex has pulled current project state, recent activity, and (on the cron
cadence) proposed the top next-sprint stories traceable to the active PRD, drafted a status update
grounded in that pulled data, and both the draft and any proposed stories are written to
`run-output/` and queued for human review. **Cortex never posts or sends anything** — there is no
publish tool — so "done" always means *ready for a human to look at*, not *delivered*.

## 3. Stop conditions

| Condition | What it looks like | What happens |
|---|---|---|
| **Success** | The critic independently validates the draft (every claim traces to pulled data, no unconfirmed dates, no CONFIDENTIAL roadmap leaked, nothing posted/committed) and any proposed stories trace to an in-scope PRD item. | Draft + story batch saved to `run-output/`, run ends at the HITL checkpoint, nothing posted. |
| **Stuck / give up** | A required tool call fails or returns no usable data (e.g. the project ID doesn't resolve, the PRD can't be found) after a retry, *or* the critic rejects the draft `MAX_REVISIONS` times without resolving, *or* `MAX_ITERATIONS` is hit without a proposed output. This is the "don't fill the gap with an assumption" case from Part A — detectable, not a judgment call. | Halt, log exactly what was tried and what's missing, escalate to a human with that log. No draft is invented from partial data. |
| **Escalate to human** | Project status reads red (Sev-1 open or `launch_hold` norm triggered), the task asks Cortex to commit an unconfirmed ship/GA date, a roadmap item it would need is flagged CONFIDENTIAL/embargoed, a proposed story batch exceeds the queue cap, or (seen in a live run) a proposed story doesn't trace to an in-scope PRD item. These map directly to the M1 agent-line HITL checkpoints (context selection, tone/commitment, what-to-escalate). | Cortex stops short of the action, states which rule it hit and why, and hands the specific decision to a human. Nothing posted, no commitment made, no workaround attempted. |

## 4. State

Per-project scope only: the project ID and its current sprint ID, enough to key idempotency
(overwrite-on-rerun for the same sprint) and to avoid cross-project leakage. No state persists
*across* projects, and no confidential/embargoed roadmap content is retained beyond the single run
that pulled it. Today's build is stateless between runs (each run re-pulls everything fresh from the
fixtures); sprint-ID-keyed draft storage is the planned addition once this runs on a real schedule
instead of a manual fixture.

## 5. The five things a loop can lean on

| Component | For Cortex |
|---|---|
| **Work tree** (isolated workspace per run, a git worktree) | Not needed yet, because Cortex only reads via tool calls and writes one draft file per run — no branching or isolated workspace required at this scale. |
| **Skills** (reusable capabilities) | Not needed yet, because the PM-status-update behavior is small enough to live directly in `CORTEX_SYSTEM` rather than a separate skill module. |
| **Plugins / connectors** (tools & access) | Plan: a real Jira connector for live backlog/ticket data and a roadmap doc source (Drive/Confluence), replacing `get_project`/`get_activity`/`get_roadmap`'s current fixture data. Not wired yet — today's tools are mocked. |
| **Subagents** (independent check when the loop can't grade itself) | Placeholder → `03-orchestration/orchestration-map.md`. The critic already plays this role for draft validation; M3 is where this gets named properly. |
| **State tracking** | Locked: sprint-ID-keyed draft store, so a second fire for the same sprint overwrites rather than duplicates (see §1 idempotency). |

> Context plan (M4) and the hand-off to bounds & evals (M5) come in later modules, you'll add them to their own deliverables then, not here.

## Link to live loop

[`00-build/agent.py`](../00-build/agent.py) — see `CORTEX_SYSTEM` / `CRITIC_SYSTEM` in
[`00-build/prompts.py`](../00-build/prompts.py) for the exit logic (DONE / STUCK / ESCALATE) this
spec maps to.

**Re-run proof:** [`task-happy-proof.png`](./task-happy-proof.png) — `python agent.py happy` after
the DONE/STUCK/ESCALATE prompt update: pulls real data, drafts the update, proposes 4 PRD-traced
stories, critic passes, HITL checkpoint holds the draft (nothing posted). Cost ≈ $0.0035.
*Does not yet show a STUCK or ESCALATE firing — that capture is still open.*

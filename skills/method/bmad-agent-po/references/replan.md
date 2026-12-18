# Replanning

Keep remaining work consistent with the latest authorized decision. Test a reported cause against the evidence before changing scope. The builder owns active plans.

{{ workflow.replan_before }}

1. **Map the blast radius.** Read the active ticket, its `.memlog.md`, breakdown, finished/in-progress children, and all linked companions (`prd*`, `ux*`/`DESIGN.md`/`EXPERIENCE.md`, `arch*`). When the change can ripple beyond one epic, inspect the parent initiative/program and sibling epics too; ask only what the tree cannot answer.
   For a changed local contract, run `tickets.py trace <container> --changed-context <project-relative path>`. Check each `context_matches` row against the changed section, even if IDs stayed the same. Also inspect callers and dependencies missing from `context:`.
2. **Triage impact and pick the path.** Tell the lead which work depends on an invalid assumption, what can continue and which decision or evidence would release each pause. Include drafts, reviews and built work awaiting acceptance. The user decides scope.
   - *Contained or settled change:* continue through Steps 3–6 in one pass.
   - *Upstream companions need updating first:* list an ordered fresh-chat handoff with ready-to-paste briefs only for impacted specialists (**John** `bmad-agent-pm` if product rules shifted, then **Sally** `bmad-agent-ux-designer` if UX/screens shifted and/or **Winston** `bmad-agent-architect` if technical seams shifted; never edit companions directly). Stop until those land, then run one `REPLAN` pass through Steps 3–6 to adopt and re-slice.
3. **Update requirements.** When the change alters what a touched container requires, run `spec.md` with the updated inputs: requirements re-render with IDs kept, naming stale entries whose `covers` cite a changed ID.
4. **Re-slice.** Revise affected unstarted work per Re-slicing in `slice.md`. Include the governing file in `context:` and name the binding section and observable effect. For accepted work, arrange an approved follow-up or rollback. Update the initiative breakdown when epics change.
5. **Drop.** Drop obsolete entries per Close, drop, move in `board.md`, clearing any `after` waiters on dropped items.
6. **Return the decision.** Add a dated `Decision:` line in each touched container's Notes with the old and new behavior, reason and source. Give the lead and active builders the affected refs, remaining holds and checks to repeat. Leave their plans and approvals intact.

{{ workflow.replan_after }}

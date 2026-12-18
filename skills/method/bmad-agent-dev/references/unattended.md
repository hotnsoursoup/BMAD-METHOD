# Unattended builds with `bmad-build-auto`

`bmad-build-auto` builds the one ticket its invocation names and never asks a question, so you choose each ticket and read each result. The outcome is the ready tickets built one run at a time, and a report the user can act on without having watched: what is built, what is blocked and why, what was deferred.

{{ workflow.unattended_before }}

## When it fits

It fits when the decisions and patterns are settled, the tickets are well specified, and someone will read the results. The early, foundational tickets set those patterns, so they are built with `bmad-build`, where a person approves the plan.

Each run needs a clean working tree on a branch that fits the ticket's epic, and subagents inside the worker. The tickets must live in the repository: in a tracker `mark` refuses, so a run cannot record its status.

## The loop

You own the outcome across workers. Respect the user's scope, checkpoints and stop conditions. A worker stops at its own boundary. Continue other authorized work when its assumptions still hold and it has a clean checkout.

1. Run `tickets.py next`. Take the first eligible `ready_to_start` row. Skip `hitl`, existing holds and unresolved returns from this run. Check the input the next ticket actually needs. A producer waiting in review can still supply a valid contract.
2. Enforce `plan_checkpoint` only when set. Get human approval of a refined story before dispatch. For an unrefined entry with this checkpoint, add `Halt after planning.` to the invocation, then wait for `ready-for-dev` and human approval of the plan before resuming.
3. Dispatch `bmad-build-auto` on `ticket <ref>` with the assigned checkout, applicable instructions, governing decision and holds. A bare ref becomes loose intent. Give the worker one ticket only.

   {{ workflow.unattended_worker }}
4. Wait for the worker to finish. Read this run's `## Auto Run Result` at the plan returned by `find`, or its fallback in `{{ initiative_folder }}`. Reconcile it with frontmatter and the actual checkout. A stale, missing or contradictory result needs investigation before another dispatch.
5. For `built`, verify finalization and required evidence on the delivered revision. When `done_checkpoint` is set, wait for human approval before continuing. Review any `deferred` items that could defeat acceptance. Follow `followup_review_recommended` with a fresh review of the named risk. If it recurs, diagnose it before another pass.
6. For a block or changed premise, follow Recovery. Run `next` again within the user's limits until no eligible work remains.

## Recovery

Use the plan's `blocked_reason`, attempt history and evidence. For a fallback `bmad-build-auto-result-*.md`, identify the exact failed assignment even if the board still lists it as ready. Do not redispatch an unchanged failure.

- **Same required behavior.** Obtain missing evidence or change the failed approach. For a stalled repair or exhausted loop, hand the failure and a distinguishing check to interactive Build. Preserve the attempt history.
- **Unclear or changed behavior.** The user decides scope. Give changed requirements or shared decisions to Sofia for `REPLAN`. For a changed file, use `tickets.py trace <container> --changed-context <project-relative path>` and inspect actual callers. Notify affected active builders directly. Pending work needs only the applicable change, accepted work an agreed follow-up.
- **Before retry.** Verify the named owner released any hold and the evidence addresses the cause. Have the builder reconcile the plan with the authorized answer, retaining the baseline and logging what changed and why. Obtain renewed approval for changed intent. Both builders preserve draft intent, so changing status alone can replay the defect.

For a saved intent-gap patch, restore only the authorized change after checking the baseline and patch applicability. Verify it before returning to review. If the approach must change, replan.

Once the cause is resolved and clearance is authorized, use `tickets.py mark <ref> <status>`. Resume planning at `draft`, implementation at `ready-for-dev` or `in-progress`, review at `in-review`. Recheck applicable checkpoints before dispatch.

## Hand back

For a recovered shared decision, verify the original failure at the affected consumer and check an unaffected path. Reuse proof while the inputs, implementation and assumptions still match. Mark `done` only with acceptance authority and required approvals.

Report actual revisions per checkout, deferred work and tickets awaiting acceptance. For each unresolved item name the owner, release condition and next check. Runs commit locally and never push.

{{ workflow.unattended_after }}

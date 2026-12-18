---
title: How a Decision Reaches a BMad Build
description: Trace a changed decision from a review finding through replanning, specialist handoffs, an active build and acceptance.
sidebar:
  order: 10
---

**Workspace branch on BMad Method 7.2.1.** The links and experiment below describe the upstream baseline. The workspace branch adds the recovery steps shown here. Start with the [official delivery diagram][overview] for a new request. For a story in progress, ask whether **the current design still supports the agreed behavior**. A complex fix can stay with Build. A one-line change can reopen a shared decision.

## When a story hits trouble

Verify the reported failure first. If evidence is missing, run a check that separates the possible outcomes. If the claim is false, record the counterevidence. For a real problem or a changed instruction, follow the decision below.

![Story recovery from a local repair, an unclear requirement or a changed contract through review and acceptance](/diagrams/native-workflow.svg)

Arrows show who acts next. A new finding reopens the question within the limits of the current run. Respect every stop and use a fresh session for specialist handoffs. **The dotted arrow returns a decision to the active builder.** When a decision changes, the lead and builder compare it with active plans and affected callers before resuming. Keep unrelated work moving and preserve explicit holds.

[Sofia's REPLAN][replan] maps the impact. The user decides scope. If product rules changed, John goes first. Involve Sally or Winston only where the experience or technical contract changes. Sofia adopts revisions, updates unstarted work, flags active builds to pause and creates follow-ups for completed work. She leaves active plans to their builders.

## Which record carries the decision?

| Stage | Owner and record | What the next reader needs |
| --- | --- | --- |
| Intake | A bounded request can go straight to Build. Mary can investigate an uncertain premise. For a [bug][ticket], Sofia captures reproduction, a cause hypothesis and a check that can prove no change is needed. | An `Unknown` must be settled before starting. A spike can investigate a question others depend on. An `Open question` can be resolved during the work. |
| Design | John owns product requirements, Sally owns the user experience and Winston owns shared technical decisions. For internal, launch or regulated work, [Sofia offers UX and architecture help][slice] before slicing if UI flows or shared contracts lack an epic design. | Winston can discuss a choice informally or use [Solution Design][options] to compare two credible alternatives and the status quo. [Epic architecture][arch] records `AD-n` decisions and, when needed, `contract.yaml`. |
| Adoption | [Sofia's SPEC][spec] derives the container from cited inputs and, where used, an append-only `.memlog.md`. Record a changed user decision with its reason. Surface conflicts with other sources. | `sources` supply planning inputs. `companions` identify documents needed downstream. A document can be both. Change requirements through SPEC before work starts and REPLAN once an entry has started. |
| Slicing | Sofia writes `tickets.toml` and usually a refined story with requirement IDs, invariants, measures, `context` paths and `after` dependencies. | [Build][entry] reads the story or entry, epic and relevant references and companions. It expects sources to be distilled. Same-epic prerequisite plans give continuity. Link cross-epic contracts explicitly. |
| Implementation | The [plan][plan] carries intent, traced IDs, design notes, context and verification. Full interactive Build locks intent after approval. Auto uses an intent contract. | The [full implementation worker][worker] receives the plan and reads its context. Oneshot implements directly. A decision left in an earlier conversation can be lost here. |
| Review | Build records findings and evidence in the Review Triage Log. The Plan Change Log preserves failed approaches and what to keep. [Standalone Code Review][review] normally appends dated findings to a linked plan and leaves status alone. Explicitly read-only assessments stay in chat. | Interactive Build defers findings to `deferred-work.md`. Auto uses plan frontmatter. Check whether a deferred issue still prevents acceptance. |
| Acceptance | [Amelia or another lead][lead] directs unattended runs and honors checkpoints. A human or authorized orchestrator can mark an accepted `built` ticket `done`. | The [retrospective][retro] assesses the whole epic and proposes actions. Sofia [checks closure][closure] against requirements, invariants, measures, companions and `Done when`. The user confirms closure. |

## Which step resumes?

When tickets live in Git, the lead checks eligibility with `tickets.py next` and resolves the ticket with `find`. On this branch, direct ticketed plan resumes also use `find` to verify the current assignment and the exact plan path. [Resume from plan status][resume] after resolving any block. `draft` returns to planning, `ready-for-dev` or `in-progress` to implementation and `in-review` to review. An interactive run pinned to oneshot hands `in-review` and `built` back for full review. For a `done` plan, use standalone Code Review for an interactive review.

- **Same intent.** In [full Build review][triage], `patch` fixes a trivial defect and `bad_plan` revises the approach before repeating implementation and review. [Interactive oneshot][oneshot] stops for a nontrivial review repair.
- **Ambiguous intent.** Full Build returns `intent_gap` to the human. [Auto review][auto] saves a patch and blocks. Once the contract is settled, restore a matching patch for review or replan a different outcome. Both [interactive][draft] and [Auto][autodraft] planning preserve existing draft intent. Check that the authorized answer reached the plan.
- **Repeated failure.** When a fix fails again, compare its assumption with the new evidence and check what would distinguish another approach. Auto can stop before the five-repair limit if no distinct repair is supported. Inspect the cause, clear the block after resolution and resume interactively. A blocked plan stops both builders. Party Mode is optional and the retrospective uses it only on request.
- **Unattended return.** [Build Auto][contract] handles one ticket. The lead enforces the plan and completion checkpoints, reads `Auto Run Result` and checks [finalization][finalize] when using Git. `built` can appear before finalization finishes. A follow-up on `built` returns to review. Keep the plan with the ticket because it [holds live status][lifetime].

## Which work needs to change?

Run `tickets.py trace <container> --changed-context docs/retries.md` with the changed file relative to the project root. Each leaf scope lists `context_matches` from ticket and plan context, including completed work. The lookup uses file references. It cannot detect an edit by itself or tell whether the changed section affects a particular caller.

The lead checks the actual behavior and contacts affected builders. A hold on a producer in review can leave its consumers free to proceed while the shared guarantee still holds. A changed assumption pauses the work that depends on it. Record the owner, what releases the pause and the check to run on return. Use the existing ticket decision and plan logs.

## What the upstream ticket tools detect

In a disposable epic with three stories, the test changed the architecture decision `AD-1` so only the service could retry a send. The service plan still assigned retries to the client. The editor story was independent.

| Change | Stock [ticket tool][script] result |
| --- | --- |
| Link a final design only as a source | It disappeared from `unadopted_runs`. `tickets.py trace` stayed clean even when both entry and plan omitted its path. |
| Adopt as a companion, then reverse the rule at the same path and ID | Trace stayed clean and the client remained ready. Removing a required context path from the plan alone made trace fail. |
| Hold the service in review, then mark it `blocked` | The hold left the client ready. The status change blocked an unstarted client. An already active client stayed in progress. The editor stayed ready throughout. |
| Forward a note before and after work starts | The note reached an unstarted entry. The tool refused it once a plan existed. Marking the service plan `draft` preserved its old intent and repair counter. |

**What closes this example?** Tell the active client builder who now owns retries. Reconcile both plans. Verify a lost reply cannot cause a second send and a normal send still works. The editor can proceed independently.

**Upstream baseline.** All 352 installed Core Tools and Method source files matched [7.2.1][pin] after newline normalization. In the upstream ticket, decision-log and retrospective evidence suites, 263 tests passed and two skipped on Windows. The table reports separate runs of `status`, `trace`, `next`, `find`, `note` and `mark` against the example. Live agent behavior and product acceptance remain untested.

[pin]: https://github.com/bmad-code-org/BMAD-METHOD/tree/5b9138e610fb5f9d16e302b4be3f5f031f440864
[overview]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/docs/images/bmad-delivery-loop.png
[contract]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/docs/reference/autonomous-loop-contract.md
[ticket]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-agent-po/references/ticket.md#L37-L40
[slice]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-agent-po/references/slice.md#L70-L105
[replan]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-agent-po/references/replan.md#L7-L14
[spec]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-agent-po/references/spec.md#L22-L84
[options]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmod-method/doc-templates/template-solution-design.md#L54-L60
[arch]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmod-method/doc-templates/template-arch-epic.md#L36-L76
[entry]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build/step-01-clarify-and-route.md#L47-L61
[plan]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build/plan-template.md
[worker]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build/step-03-implement.md#L24-L48
[review]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-code-review/step-05-present.md#L7-L43
[lead]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-agent-dev/references/unattended.md#L13-L38
[retro]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-retrospective/workflow.md#L90-L102
[closure]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-agent-po/references/validate-checks.md#L78-L80
[triage]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build/step-04-review.md#L78-L98
[oneshot]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build/step-oneshot.md#L82-L88
[auto]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build-auto/step-04-review.md#L107-L109
[draft]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build/step-02-plan.md#L9-L45
[autodraft]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build-auto/step-02-plan.md#L9-L29
[passes]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-agent-dev/references/review.md#L23-L27
[script]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmod-method/scripts/tickets.py
[finalize]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build-auto/step-04-review.md#L174-L183
[lifetime]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmod-method/help/artifact-lifetime.md#L14-L16
[resume]: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-build/step-01-clarify-and-route.md#L17-L20

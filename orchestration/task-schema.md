# Task Board Schema

Each machine-readable task block must use this Markdown shape:

#### TASK-001: Task title
**Task ID**: TASK-001  
**Phase**: CPMAI Phase I  
**Status**: Ready  
**Owner Agent**: Requirements BA  
**Required Inputs**: paths or `None`  
**Dependencies**: None  
**Acceptance Criteria**: measurable criteria  
**Evidence Required**: `docs/verification/TASK-001/verify.md`  
**Verification Command or Method**: command or review method  
**Handoff Target**: Scrum Master  
**Gate Impact**: none / blocks gate / advances gate  
**Requires Authority**: none  
**Human Gate**: no  
**Plan**: `docs/verification/TASK-001/plan.md` (required when Human Gate is yes)  
**Story ID**: US-001 (required for build work)

`Requires Authority` is the structured authority declaration the dispatcher
checks before dispatch. Use `none`, or a comma-separated list of:
`implementation`, `source-admission`, `external-write`, `tracker-write`,
`deploy`, `real-data`, `cdrl-submit`, `risk-accept`, `control-close`.
Free text elsewhere in the task never removes an authority check. Wording that describes a controlled action,
such as deploying or updating Linear, adds one.

A value may run over several lines, for example a bulleted list under `Acceptance Criteria`.

`Status` is one of:

| Status | Meaning |
|---|---|
| `Backlog` | Proposed. Never dispatched until the operator sets it to `Ready` |
| `Ready`, `Pending`, `In Progress` | Dispatched once its dependencies are done |
| `Planned`, `Plan Approved` | See `Human Gate` below |
| `Blocked: reason`, `On Hold: reason`, `Awaiting: reason` | Stopped. Once resolved, set it to `Ready`, or `Plan Approved` if it was being built |
| `Done`, `Complete`, `Approved` | Finished. Counts only if the latest factory run of the task passed |

`Story ID` names the user story in `docs/product/user_stories.md` that the task works on. A task with
`Requires Authority: implementation` needs one, or `None: <reason>` when it serves no story, such as setting up the
build server. The factory refuses to start work on a story that has no points, requirement or acceptance criteria.
A QA Engineer task with a Story ID accepts the story: the factory records it as accepted only if every other task of the
story is done and the evidence confirms its tests and each criterion. `.agent/souls/qa-engineer.md` shows the form.
Projects set up before story tracking don't need the field.

`Dependencies` lists task IDs or `None`. Put each `Evidence Required` path in backticks; text without them is not checked. Every one must exist and
have content when the task is done, and at least one must have changed.

`Gate Impact` is exactly `none`, `blocks gate` (work a gate waits for) or `advances gate`; put any detail in the
Acceptance Criteria. `Gate Impact: advances gate` marks a decision only the operator makes. It counts as done only after
`python3 automation/gatekeeper.py approve-gate TASK-001 <decision record>` signs it.

Valid owner agents are the 15 accountable agents in `.agent/AGENT-ROSTER.md`.

`Human Gate: yes` puts the task behind a written, approved plan
(plan-before-build). Its statuses run:

1. `Ready`: the dispatcher sends a plan-only packet; the agent writes the plan
   at `Plan` from `directives/templates/implementation-plan.md`, sets the status
   to `Planned`, and stops. The plan-only run carries no authority.
2. `Planned`: waiting for the Human Director. The Director reviews the plan and
   runs `python3 automation/gatekeeper.py approve-plan TASK-001 <plan path>`,
   which records a signed approval of that exact plan, then sets `Plan Approved`
   and commits.
3. `Plan Approved`: dispatched for implementation, with the normal authority
   checks. Editing the plan after approval invalidates it.

A Phase IV–VI task whose Gate Impact is not `none` must have `Human Gate: yes`.

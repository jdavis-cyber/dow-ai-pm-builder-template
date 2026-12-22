# ADR-003: Approval Integrity and Detective Controls

## Status
Accepted as is for now by the Human Director, Jerome Davis, 2026-12-22 (KGS-1409). Proposed 2026-12-21.

## Context

A review reproduced defects that let the factory record something untrue or stop before any software was built:
an agent could mark a gate as approved, hide a write from the audit, or reuse an approval in another project, and
no signed path led from Gate 1 to a build task.

## Decision

- **Gate decisions are signed.** `gatekeeper.py approve-gate` signs the decision record's digest, the task and the
  authority granted. A gate task marked `Done` without it stops the factory.
- **Signatures belong to one project and one moment.** Each covers a project identifier derived from
  `TEMPLATE_PROVENANCE.md` and its signing time. The operator's store keeps the newest time per record, so an older
  approval can't be restored.
- **The override register is never signed unseen.** `approve-gate` refuses a register that changed since it was last
  signed, and `sign` names any authority an override row grants.
- **`Done` must be earned.** A task that was dispatched counts only if its latest run passed.
- **The board is read exactly, by one module** (`automation/task_board.py`). A value it can't read is refused.
- **A run may change only its own task's status,** move open tasks between open statuses and propose `Backlog` tasks.
- **Control files are compared directly, not through git** (`automation/control_audit.py`), including git's own
  settings, because git can be told to hide a change.
- **`implementation` covers the whole project except controls.** Software needs tests, CI and build files. The
  factory's own files, and files that steer or empower a tool in any folder, stay denied under every authority.
- **Every stop has a way forward.** Copies of results and packets outside the project allow a restore, and a check
  that breaks is recorded as a violation.
- **A control violation stays open** until each changed control is back to its value before the run, or the operator
  accepts it. The earlier values are kept outside the project, and also cover a run that kills the factory.

## Threat model

The factory assumes an agent that is mistaken or manipulated by content it reads, running as the operator's user.

| Threat | Control |
|---|---|
| Agent grants itself authority or approves a gate | Signatures made with a key outside the project |
| Agent writes outside its authority | Checked before dispatch, then compared after the run |
| Agent hides a write (ignore rules, index flags, symlinks) | Direct hashing of control paths and git settings |
| Agent plants code the factory runs later | Cached bytecode never loaded. Git settings, hooks and nested repositories checked first, with git unable to fetch |
| Agent leaves files that hang or crash the checks | Only regular files are read, and a failed check is recorded |
| Agent slips an override row in before the operator signs | Changed register refused, granted rows named |
| Approval copied to another project, or an old one restored | Project identifier and latest-signature record |
| Records edited or removed | Hash chain with its head stored outside the project |

## Residual risk

- The checks after a run detect a violation. They do not prevent it.
- An agent running as the operator's user can read the signing key and the operator's store. Where that matters,
  run the adapter under a separate account or in a container, as `SECURITY.md` says.
- A process that detaches into its own session outlives the run on macOS and Linux. What it writes to ignored files
  or git settings afterwards is not reported.
- A run that kills the factory is recorded as interrupted. Its changes to controls and git settings stop the next
  run, but its other writes are not checked. The message tells the operator what to review.
- In assisted mode hooks and most git settings are reported as a note, and provider settings are not watched,
  because a person working in an assistant changes both. A git setting that makes reading the project run a command
  or hides files is a violation in both modes.
- Changes inside a repository that was already nested in the project, such as a submodule, are not audited.
- A run that changes a finished task's evidence is noted in its result, not refused.
- Ignored files outside the control paths are not audited, including any an agent hides with its own `.gitignore`.
- Commits made while an assisted task is open are trusted as the operator's. The result lists them.
- CI workflows, package scripts and tests are ordinary software files, so an agent with `implementation` can write
  code that runs when the operator pushes, installs or tests. Review it first.
- `--accept-history` trusts the operator to have reviewed what was added on the other computer.

## Consequences

Existing projects need `gatekeeper.py sign` once after upgrading, and may stop on a board value that used to be
guessed. The message names the value and the accepted ones. The operator guide is `orchestration/OPERATING.md`.

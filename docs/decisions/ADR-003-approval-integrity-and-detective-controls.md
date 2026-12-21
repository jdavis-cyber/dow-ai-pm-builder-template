# ADR-003: Approval Integrity and Detective Controls

## Status
Proposed 2026-12-21 (KGS-1409). Needs Human Director acceptance.

## Context

A review reproduced defects that let the factory record something untrue or stop before any software was built:
an agent could mark a gate as approved, hide a write from the audit, or reuse an approval in another project, and
no signed path led from Gate 1 to a build task.

## Decision

- **Gate decisions are signed.** `gatekeeper.py approve-gate` signs the decision record's digest, the task and the
  authority granted. A gate task marked `Done` without it stops the factory.
- **Signatures belong to one project.** Each covers a project identifier derived from `TEMPLATE_PROVENANCE.md`. The
  operator's store keeps the latest signed gate state, so an older one can't be restored.
- **`Done` must be earned.** A task that was dispatched counts only if its latest run passed.
- **The board is read exactly, by one module** (`automation/task_board.py`). A value it can't read is refused.
- **A run may change only its own task's status,** move open tasks between open statuses and propose `Backlog` tasks.
- **Control files are compared directly, not through git** (`automation/control_audit.py`), including git's own
  settings, because git can be told to hide a change.
- **`implementation` covers the whole project except the factory's controls.** Software needs tests, CI and build
  files. Control paths stay denied under every authority.

## Threat model

The factory assumes an agent that is mistaken or manipulated by content it reads, running as the operator's user.

| Threat | Control |
|---|---|
| Agent grants itself authority or approves a gate | Signatures made with a key outside the project |
| Agent writes outside its authority | Checked before dispatch, then compared after the run |
| Agent hides a write (ignore rules, index flags, symlinks) | Direct hashing of control paths and git settings |
| Agent plants code the factory runs later | Cached bytecode never loaded, git hooks and monitors disabled |
| Approval copied to another project, or an old one restored | Project identifier and latest-signature record |
| Records edited or removed | Hash chain with its head stored outside the project |

## Residual risk

- The checks after a run detect a violation. They do not prevent it.
- An agent running as the operator's user can read the signing key and the operator's store. Where that matters,
  run the adapter under a separate account or in a container, as `SECURITY.md` says.
- Ignored files outside the control paths, such as build output, are not audited.
- `--accept-history` trusts the operator to have reviewed what was added on the other computer.

## Consequences

Existing projects need `gatekeeper.py sign` once after upgrading, and may stop on a board value that used to be
guessed. The message names the value and the accepted ones. The operator guide is `orchestration/OPERATING.md`.

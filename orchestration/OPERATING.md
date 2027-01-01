# Operating the Factory

How to take a project from discovery to working, tested software. You are the operator: you
review work, sign decisions and commit. Agents do the tasks.

## Set up once per computer

```bash
python3 automation/gatekeeper.py init-operator-key
```

The key is created in your home folder, outside the project. Your signature on a gate decision, a plan or
the gate state is valid only for the project it was made in. Never commit the key or give it to an agent.

### Working on one project from two computers

Once: copy your key, `~/.config/dow-factory/operator.key`, to the second computer yourself. Do not create a new
one there. If it already has a different key, back that up first, and sign the projects approved with it again. In a fresh clone, also run
`python3 automation/install_subagents.py subagents/install-config.json .codex/agents`.

Each time you switch:

1. Finish the task you started, then run `python3 automation/run_factory.py --check`. It records the finished
   work without handing out the next task.
2. Commit, push, and pull on the other computer as usual.
3. There, run `python3 automation/governed_factory.py --accept-history`. It lists the results added elsewhere and
   refuses if any earlier result was removed or changed. Do this before starting work there.

If both computers recorded results, keep the `docs/verification/factory-runs/` folder of one, run
`--accept-history --replace` on the other, and set the tasks whose results you gave up to `Ready`.

An approval signed on a branch is the newest one. Merge that branch before running the factory on another.

### Upgrading a project made with an earlier version

1. Finish and commit open work. Generate a new project beside it with the same name, and copy over `automation/`,
   `directives/`, `.gitattributes`, `CLAUDE.md`, `CODEX.md`, `AGENTS.md`, `GEMINI.md`,
   `orchestration/task-schema.md` and `orchestration/OPERATING.md`. Keep your own edits to those files. Create a key
   if you have none.
2. Run `python3 automation/validate_tasks.py` and correct any value it names.
3. Review `.governance/gate_state.json`, then run `python3 automation/gatekeeper.py sign`.
4. For each gate already marked `Done`, run `approve-gate` with its decision record (see Gates below), and
   `approve-plan` for each approved plan.
5. If Gate 1 is not decided yet, also copy TASK-011 and TASK-012 from the new project's `orchestration/tasks.md`, because Gate 1 asks
   for the forms they produce. If TASK-013 is already done, set it back to `Ready` so the readiness package covers them.
6. Commit, then run the factory. If it says a finished task's evidence is gone, restore the file or correct that
   task's Evidence Required.

## The loop

```bash
python3 automation/run_factory.py
```

1. It prints the next task. Give it to your agent, or work in an agent session that runs the command.
2. The agent does the work, writes the evidence and sets the task to `Done`. If it can't finish, it sets
   `Blocked: <reason>`.
3. Review the work.
4. Run the command again. It checks the finished task, records the result and prints the next one. Commit
   the work and its record together. If you edit the board yourself, commit that before running the factory,
   or the edit is taken for the agent's.

To have the factory call the agent itself, set an adapter. The agent must be able to edit files and run the
task's test command without asking. Allow only the commands your stack needs:

```bash
FACTORY_ADAPTER=shell FACTORY_ADAPTER_COMMAND='claude -p --permission-mode acceptEdits --allowedTools "Bash(python3 -m unittest *)"' ./automation/factory.sh
```

The agent runs as you. Tests it writes can read anything you can, including your signing key, whatever the list
says. For unattended work on content you don't fully trust, run the adapter in a separate account or container.

For Codex use `codex exec -` with the project trusted. Before Gate 1 grants `implementation`, Codex is
read-only on purpose and can't write evidence unattended, so do Sprint Zero in an interactive session.

`FACTORY_LOOP=true` keeps going until something needs you. It needs a committed board, and it stops when a
task adds new tasks so you can review them.

## What a result means

| Result | Exit | Meaning | What to do |
|---|---|---|---|
| pass | 0 | Evidence exists and is new, the status is right and nothing outside the task changed | Commit |
| blocked | 5 | The agent could not finish | Resolve the reason, reopen the task |
| violation | 3 | A check failed. The record says which | Correct it, reopen the task and run it again |
| interrupted | 128 or more | You or the system stopped the run | Review what it wrote, reopen the task |
| refused | 2 | The task never started | Fix what the message names |

To reopen a task, set it to `Ready`, or to `Plan Approved` if it was being built from an approved plan. The agent
must verify again and add the new output to the evidence, because unchanged evidence fails.

Other exit codes: 4 means a loop reached its limit or a run proposed new tasks, 75 means another run is still
going, 124 means the agent ran out of time. If the agent command itself fails, its own exit code is returned.

If the factory reports a broken evidence trail:

- A run deleted or changed an earlier result: `python3 automation/governed_factory.py --restore-history`.
- The project moved from another computer or folder: `python3 automation/governed_factory.py --accept-history`.
- It lists controls that are not back to what they were: undo each one, for example delete a planted git hook or
  run `git config --unset <name>`. If you made or want the change, delete the file the message names to accept it.
- JetBrains editors rewrite `.idea/workspace.xml` themselves, and it can start programs, so a change to it during an
  autonomous run is a violation. Close the project in the editor first.
- It names a file the factory did not write: review it, then delete it.

A task marked `Done` counts only if its latest run passed. Setting it to `Done` by hand after a violation or
a block stops the factory. A task you did yourself, without the factory, has no run and is accepted.

## Gates

The factory stops at a task whose Gate Impact is `advances gate`. At Gate 1, first copy the drafts you accept
from `docs/product/`, creating a folder if it is missing, and commit them. Copied while a task is open, they count as a change made outside the task and
stop the run.

| Draft in `docs/product/` | Goes to |
|---|---|
| The three `statement-of-applicability` forms | `.governance/Cross_Cutting/SoA/` |
| `risk-register.md` | `.governance/Cross_Cutting/Risk_Register/` |
| `ai-impact-assessment.md` | `.governance/security-compliance/ISO42001_Annex_A/A.5_Impact_Assessment/` |
| `mission-risk-profile.md` | `.governance/Phase_Gates/Gate1_BusinessUnderstanding/` |
| `governance-scope-statement.md` | Stays in `docs/product/`. Fill its answers into the gate's own `governance-scope-statement.md`, which also lists where records are kept |

At later gates, copy the drafts you accept the same way, at the stop, before you record the decision.

Then record the decision in the file the task names, and sign it:

```bash
python3 automation/gatekeeper.py approve-gate TASK-014 \
  .governance/Phase_Gates/Gate1_BusinessUnderstanding/phase-gate-review.md --authorize implementation
```

`--authorize` updates and signs the gate state. Leave it out when the decision grants nothing. Then set the
task to `Done` and commit. Changing or removing the decision record afterwards cancels the signature and stops
the factory, because the authority it granted no longer stands. Restore the record or approve the gate again.
Approving a gate again without an authority it granted before withdraws that authority.

`implementation` lets agents write anywhere in the project except the factory's own files (`automation/`,
`.governance/`, `.agent/`, `subagents/`, its configuration) and files that steer or empower a tool, such as
`CLAUDE.md`, `.mcp.json`, `.claude/`, `.vscode/` and `.gitattributes`. Review CI workflows and package scripts an
agent writes before you push or install. Deployment, real data
and the other authorities are separate.

## Building

After Gate 1, add build tasks to `orchestration/tasks.md` (see `orchestration/task-schema.md`), or have an
agent draft them as `Backlog`. A `Backlog` task never runs until you set it to `Ready`. Give each one `Requires Authority: implementation` and a test
command.

Developers may not start until failing tests exist, so split each feature in two:

1. **Automation Test Engineer** writes the tests. The evidence is a test run that fails because the feature is missing.
2. **Backend or Frontend Developer** depends on that task and makes the tests pass. The evidence is the passing run.

For work that needs your approval first, use `Human Gate: yes` with a `Plan` path: the agent writes
the plan, you run `approve-plan`, set the task to `Plan Approved`, commit, and only then does it build.

## Commands

| Command | Use |
|---|---|
| `python3 automation/run_factory.py --check` | Record finished work without starting more |
| `python3 automation/validate_tasks.py` | Check the board after editing it |
| `python3 automation/validate_spec.py orchestration/system_spec.md` | Check whether the spec can be locked |
| `python3 automation/gatekeeper.py status` | See what is authorized |
| `python3 automation/gatekeeper.py sign` | Sign a gate state you edited by hand |
| `python3 automation/factory_metrics.py` | Count passes, blocks, violations and refusals |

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

1. Copy your key, `~/.config/dow-factory/operator.key`, to the second computer yourself.
2. Finish and commit a started task on the computer that started it, then push and pull as usual.
3. On the computer you switch to, run `python3 automation/governed_factory.py --accept-history`. It lists the
   results added elsewhere and refuses if any earlier result was removed or changed.
4. In a fresh clone, also run
   `python3 automation/install_subagents.py subagents/install-config.json .codex/agents`.

## The loop

```bash
python3 automation/run_factory.py
```

1. It prints the next task. Give it to your agent, or work in an agent session that runs the command.
2. The agent does the work, writes the evidence and sets the task to `Done`. If it can't finish, it sets
   `Blocked: <reason>`.
3. Review the work.
4. Run the command again. It checks the finished task, records the result and prints the next one. Commit
   the work and its record together.

To have the factory call the agent itself, set an adapter. The agent must be able to edit files and run the
task's test command without asking, so allow the commands your stack uses:

```bash
FACTORY_ADAPTER=shell FACTORY_ADAPTER_COMMAND='claude -p --permission-mode acceptEdits --allowedTools "Bash(python3 *)"' ./automation/factory.sh
```

For Codex use `codex exec -` with the project trusted. Before Gate 1 grants `implementation`, Codex is
read-only on purpose and can't write evidence unattended, so do Sprint Zero in an interactive session.

`FACTORY_LOOP=true` keeps going until something needs you. It needs a committed board, and it stops when a
task adds new tasks so you can review them.

## What a result means

| Result | Exit | Meaning | What to do |
|---|---|---|---|
| pass | 0 | Evidence exists and is new, the status is right and nothing outside the task changed | Commit |
| blocked | 5 | The agent could not finish | Resolve the reason and set the task to `Ready` |
| violation | 3 | A check failed. The record says which | Correct it, set the task to `Ready` and run it again |
| refused | 2 | The task never started | Fix what the message names |

A task marked `Done` counts only if its latest run passed. Setting it to `Done` by hand after a violation or
a block stops the factory. A task you did yourself, without the factory, has no run and is accepted.

## Gates

The factory stops at a task whose Gate Impact is `advances gate`. Record the decision in the file the task
names, then sign it:

```bash
python3 automation/gatekeeper.py approve-gate TASK-014 \
  .governance/Phase_Gates/Gate1_BusinessUnderstanding/phase-gate-review.md --authorize implementation
```

`--authorize` updates and signs the gate state. Leave it out when the decision grants nothing. Then set the
task to `Done` and commit. Changing the decision record afterwards cancels the signature.

`implementation` lets agents write anywhere in the project except the factory's own files: `automation/`,
`.governance/`, `.agent/`, `subagents/`, provider settings and factory configuration. Deployment, real data
and the other authorities are separate.

## Building

After Gate 1, add build tasks to `orchestration/tasks.md` (see `orchestration/task-schema.md`), or have an
agent draft them as `Backlog`. A `Backlog` task never runs until you set it to `Ready`. Give each one `Requires Authority: implementation` and a test
command.

Developers may not start until failing tests exist, so split each feature in two:

1. **Automation Test Engineer** writes the tests. The evidence is a test run that fails because the feature is missing.
2. **Backend or Frontend Developer** depends on that task and makes the tests pass. The evidence is the passing run.

For work that needs your approval first, use `Human Gate: yes` with a `Plan` path: the agent writes
the plan, you run `approve-plan`, and only then does it build.

## Commands

| Command | Use |
|---|---|
| `python3 automation/validate_tasks.py` | Check the board after editing it |
| `python3 automation/validate_spec.py orchestration/system_spec.md` | Check whether the spec can be locked |
| `python3 automation/gatekeeper.py status` | See what is authorized |
| `python3 automation/gatekeeper.py sign` | Sign a gate state you edited by hand |
| `python3 automation/factory_metrics.py` | Count passes, blocks, violations and refusals |

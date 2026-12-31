"""The task board: how tasks are read, what makes a board valid, and what a run may change.

The dispatcher, the validator CLI and the tests all read the board through this
module, so a task means the same thing everywhere. The board is agent-writable
Markdown. Anything it says that cannot be read exactly is reported as a problem
rather than guessed at.
"""

from __future__ import annotations

import re
from pathlib import Path

import control_audit

REQUIRED = ["Task ID", "Phase", "Status", "Owner Agent", "Required Inputs", "Dependencies",
            "Acceptance Criteria", "Evidence Required", "Verification Command or Method",
            "Handoff Target", "Gate Impact", "Requires Authority"]
FIELDS = [*REQUIRED, "Human Gate", "Plan", "Story ID"]
# Values that may run over several lines, for example a bulleted list.
MULTILINE_FIELDS = {"Required Inputs", "Acceptance Criteria", "Evidence Required",
                    "Verification Command or Method", "Handoff Target"}
AUTHORITIES = {"none", "implementation", "source-admission", "external-write", "tracker-write",
               "deploy", "real-data", "cdrl-submit", "risk-accept", "control-close"}
ACCOUNTABLE = {
    "Requirements BA", "User Story BA", "UI/UX Designer", "Architecture SE", "Database Engineer",
    "Backend Developer", "Frontend Developer", "Pipeline DevOps", "Performance DevOps", "QA Engineer",
    "Automation Test Engineer", "Scrum Master", "Program Analyst", "Documentation SE",
    "Security & Compliance Officer",
}
# Exact status values and what each one means to the dispatcher.
STATUS_KINDS = {
    "backlog": "backlog",
    "pending": "open", "ready": "open", "ready to start": "open", "in progress": "open",
    "planned": "planned",
    "plan approved": "plan-approved",
    "done": "complete", "complete": "complete", "completed": "complete", "approved": "complete",
}
# Only a blocked status may carry a reason ("Blocked: waiting for the API key").
BLOCKED_RE = re.compile(r"(?:blocked|on hold|awaiting)\b", re.IGNORECASE)
STATUS_HELP = "Backlog, Pending, Ready, In Progress, Planned, Plan Approved, Done, or Blocked: <reason>"
NO_GATE_IMPACT = {"none", "n/a"}
WORK_A_GATE_WAITS_FOR = "blocks gate"
GATE_IMPACTS = {*NO_GATE_IMPACT, WORK_A_GATE_WAITS_FOR, "advances gate"}
TASK_ID_RE = re.compile(r"TASK-\d+")
STORY_ID_RE = re.compile(r"US-\d+")
NO_STORY_RE = re.compile(r"none: *\S.*", re.IGNORECASE)
DEPENDENCIES_RE = re.compile(r"(?:none|n/a|(?-i:TASK-\d+)(?:\s*(?:[,;]|\band\b)\s*(?-i:TASK-\d+))*)", re.IGNORECASE)
PLAN_PATH_RE = re.compile(r"[\w-][\w.-]*(?:/[\w-][\w.-]*)+")
LATE_PHASE_RE = re.compile(r"\bphase\s+(?:iv|v|vi|4|5|6)\b", re.IGNORECASE)
FIELD_LINE_RE = re.compile(r"^\*\*([^*\n]+)\*\*:[ \t]*(.*)$")


def read_board(path: Path) -> str:
    """Board text. A byte-order mark would otherwise hide the first task."""
    return control_audit.read_regular(path).decode("utf-8-sig").replace("\r\n", "\n")


def _blocks(text: str) -> list[str]:
    """The board's task blocks, each starting at its #### heading."""
    return [c for c in re.split(r"(?=^####\s+)", text, flags=re.M) if re.match(r"####\s+", c)]


def _field_values(block: str) -> dict[str, list[str]]:
    """Every value given for each known field, in order."""
    found: dict[str, list[list[str]]] = {}
    current: list[str] | None = None
    for line in block.splitlines()[1:]:
        match = FIELD_LINE_RE.match(line)
        if match and match.group(1) in FIELDS:
            current = [match.group(2).strip()]
            found.setdefault(match.group(1), []).append(current)
            if match.group(1) not in MULTILINE_FIELDS:
                current = None
        elif match or re.match(r"#{1,6}\s|---\s*$", line):
            current = None
        elif current is not None and line.strip():
            current.append(line.strip())
    return {name: ["\n".join(lines).strip() for lines in values] for name, values in found.items()}


def parse_tasks(text: str) -> list[dict]:
    """The board's tasks, in order. The heading supplies the ID a task is known by."""
    tasks: list[dict] = []
    for block in _blocks(text):
        heading = re.match(r"####\s+([^:\n]+):?[ \t]*(.*)", block)
        if not heading:
            continue
        task = {"Task ID": heading.group(1).strip(), "Title": heading.group(2).strip(), "raw": block}
        task.update({name: values[0] for name, values in _field_values(block).items()})
        tasks.append(task)
    return tasks


def status_kind(status: str) -> str:
    """backlog, open, planned, plan-approved, complete, blocked, or unknown for any other text."""
    value = " ".join(status.strip().strip("`*").split()).lower()
    if BLOCKED_RE.match(value):
        return "blocked"
    return STATUS_KINDS.get(value, "unknown")


def human_gate(task: dict) -> bool:
    """Whether the task needs an approved plan before it is built."""
    return str(task.get("Human Gate", "")).strip().lower() == "yes"


def gate_impact(task: dict) -> str:
    """The task's Gate Impact in lower case, or empty when it affects no gate."""
    value = str(task.get("Gate Impact", "")).strip().lower()
    return "" if value in NO_GATE_IMPACT else value


def is_gate_decision(task: dict) -> bool:
    """Whether finishing this task decides a phase gate, which only the operator can do.

    Work a gate waits for says exactly "blocks gate"; every other gate impact is a decision.
    """
    return gate_impact(task) not in {"", WORK_A_GATE_WAITS_FOR}


def plan_path(task: dict) -> str:
    """The task's plan path without Markdown backticks."""
    return str(task.get("Plan", "")).strip().strip("`")


def required_authorities(task: dict) -> list[str] | None:
    """The task's structured Requires Authority values; None when absent or invalid."""
    items = [v.strip().lower() for v in str(task.get("Requires Authority", "")).split(",") if v.strip()]
    if not items or any(v not in AUTHORITIES for v in items) or ("none" in items and len(items) > 1):
        return None
    return [v for v in items if v != "none"]


def owner(task: dict) -> str:
    """The task's Owner Agent."""
    return str(task.get("Owner Agent", "Unassigned")).strip().strip("[]")


def _task_problems(task: dict) -> list[str]:
    """Why one task can't be read exactly; empty when it can."""
    problems = []
    name = task["Task ID"]
    values = _field_values(task["raw"])
    problems += [f"missing task schema field {f}" for f in REQUIRED if f not in values]
    problems += [f"{f} is given more than once" for f, given in values.items() if len(given) > 1]
    for line in task["raw"].splitlines():
        misplaced = re.match(r"\s*(?:[-*+]\s+)?\*\*([^*:]+?)\s*:\s*\*\*", line)
        if misplaced and misplaced.group(1).strip() in FIELDS:
            problems.append(f"{misplaced.group(1).strip()} must be written as **{misplaced.group(1).strip()}**: value")
        # A field that decides who approves or what is allowed must not be lost to its spelling.
        # A plain list item is a value, such as an acceptance criterion about dependencies.
        lookalike = re.match(r"[\s*+_-]*(human gate|requires authority|gate impact|dependencies)"
                             r"[\s*_]*:", line, re.I)
        if lookalike and re.match(r"\s*[-*+]\s+\w", line) and lookalike.group(1).lower() != "human gate":
            lookalike = None
        exact = FIELD_LINE_RE.match(line)
        if lookalike and not misplaced and not (exact and exact.group(1).strip() in FIELDS):
            field = lookalike.group(1).title()
            problems.append(f"{field} must be written as **{field}**: value; if {line.strip()!r} is not that field, reword it")
    if not TASK_ID_RE.fullmatch(name):
        problems.append("Task ID must look like TASK-123")
    elif "Task ID" in task and values.get("Task ID", [name])[0] != name:
        problems.append(f"Task ID {values['Task ID'][0]} does not match its heading")
    if "Status" in values and status_kind(task["Status"]) == "unknown":
        problems.append(f"Status {task['Status']!r} is not recognized; use {STATUS_HELP}")
    if "Dependencies" in values and not DEPENDENCIES_RE.fullmatch(task["Dependencies"].strip()):
        problems.append(f"Dependencies {task['Dependencies']!r} must be None or a list such as TASK-001, TASK-002")
    if "Human Gate" in values and task["Human Gate"].lower() not in {"yes", "no"}:
        problems.append("Human Gate must be yes or no")
    if "Gate Impact" in values and task["Gate Impact"].lower() not in GATE_IMPACTS:
        problems.append(f"Gate Impact {task['Gate Impact']!r} must be none, blocks gate or advances gate")
    plan = plan_path(task)
    if human_gate(task) and not plan:
        problems.append("has Human Gate: yes but no Plan path")
    elif human_gate(task) and not PLAN_PATH_RE.fullmatch(plan):
        problems.append(f"Plan {plan!r} must be a single path inside the project, such as docs/verification/{name}/plan.md")
    if "Story ID" in values and not (STORY_ID_RE.fullmatch(task["Story ID"]) or NO_STORY_RE.fullmatch(task["Story ID"])):
        problems.append(f"Story ID {task['Story ID']!r} must be US-001 or None: <reason>")
    if LATE_PHASE_RE.search(task.get("Phase", "")) and gate_impact(task) and not human_gate(task):
        problems.append(f"is a Phase IV-VI task with Gate Impact {gate_impact(task)!r}; it needs Human Gate: yes")
    if "Requires Authority" in values and required_authorities(task) is None:
        problems.append(f"has no valid Requires Authority: invalid Requires Authority {task['Requires Authority']!r}; "
                        f"allowed: {', '.join(sorted(AUTHORITIES))}")
    if "Owner Agent" in values and owner(task) not in ACCOUNTABLE:
        problems.append(f"unknown accountable owner {owner(task)}")
    return [f"{name}: {p}" for p in problems]


def board_problems(text: str) -> list[str]:
    """Everything that stops the board being read exactly; empty when it is valid."""
    tasks = parse_tasks(text)
    problems = [] if tasks else ["no task blocks found"]
    for level in re.findall(r"^(#{1,3}|#{5,6})\s+TASK-\d+[^\n]*", text, flags=re.M):
        problems.append(f"a task heading uses {level}; tasks must start with ####")
    names = [t["Task ID"] for t in tasks]
    problems += [f"{name}: appears more than once" for name in sorted({n for n in names if names.count(n) > 1})]
    for task in tasks:
        problems += _task_problems(task)
    return problems


def _content(task: dict) -> dict:
    """The task's title and schema fields, for comparing two boards."""
    return {k: task.get(k, "") for k in ["Title", *FIELDS]}


def unexpected_changes(before: list[dict], after: list[dict], task_id: str,
                       accepted: list[dict] | None = None,
                       removed: set[str] | frozenset = frozenset()) -> tuple[list[str], list[str]]:
    """What a run changed on the board beyond its own status: (problems, added task IDs).

    A run may set the dispatched task's Status, move another task between open
    statuses, and propose new tasks as Backlog. ``accepted`` is a board the
    operator has committed; a task that matches it is the operator's own edit.
    ``removed`` names the tasks the operator's commits took off the board.
    """
    old, new = ({t["Task ID"]: t for t in tasks} for tasks in (before, after))
    committed = {t["Task ID"]: _content(t) for t in accepted or []}
    problems, added = [], []
    for name in sorted(set(old) - set(new) - removed):
        problems.append(f"{name} was removed")
    for name, task in new.items():
        if committed.get(name) == _content(task):
            continue
        kind = status_kind(task.get("Status", ""))
        if name not in old:
            added.append(name)
            if kind != "backlog":
                problems.append(f"{name} was added as {task.get('Status')}; a new task starts as Backlog until the "
                                "operator releases it")
            continue
        changed = [k for k, v in _content(task).items() if v != _content(old[name])[k]]
        if "Status" in changed and (name == task_id or {kind, status_kind(old[name].get("Status", ""))} == {"open"}):
            changed.remove("Status")
        if changed:
            problems.append(f"{name} had its {', '.join(changed)} changed")
    return problems, added

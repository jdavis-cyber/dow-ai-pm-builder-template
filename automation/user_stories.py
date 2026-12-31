"""Requirements, user stories and story acceptance: what each must say, and when a story is accepted.

The spec's Requirements table gives every requirement a target milestone.
``docs/product/user_stories.md`` gives every story its requirement, story points
and acceptance criteria. A story is accepted when its work is finished and the QA
Engineer's evidence records its tests as passed and every criterion as confirmed.

All of these files are agent-writable Markdown. Anything that cannot be read
exactly is reported as a problem rather than guessed at.
"""

from __future__ import annotations

import hashlib
import re
from datetime import datetime
from pathlib import Path

import control_audit
from task_board import owner, required_authorities, status_kind

SPEC = "orchestration/system_spec.md"
STORIES = "docs/product/user_stories.md"
# Not in TEMPLATE_PROVENANCE.md: approvals are signed for that file, so turning this on later would void them.
MARKER = ".governance/story-tracking.md"
WRITER = "User Story BA"
CHECKER = "QA Engineer"
POINTS = ("1", "2", "3", "5", "8", "13", "21")
TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
STORY_ID_RE = re.compile(r"US-\d+")
NO_STORY_RE = re.compile(r"none: *\S.*", re.IGNORECASE)
REQUIREMENT_ID_RE = re.compile(r"REQ-\d+")
REQUIREMENT_LIKE_RE = re.compile(r"(?!REQ-\d+ (?:comes|of|was|covers|and)\b)[\W_]*REQ[-_ ]?\d", re.IGNORECASE)
REQUIREMENT_COLUMNS = ("id", "requirement", "target milestone")
STORY_LIKE_RE = re.compile(r"[\W_]*(?:(?:user\s+)?story\s+)?US[-_ ]?\d", re.IGNORECASE)
STORY_FIELDS = ("Requirement", "Story Points", "Acceptance Criteria")
FIELD_RE = re.compile(r"\*\*([^*]+?)\s*(?::\*\*|\*\*\s*:)\s*(.*)")
CRITERION_RE = re.compile(r"(?:(?:[-*+]|\d+[.)])\s+)?\**(AC\d+)\**\s*:\s*\**\s*(.*)")
# A line meant as a criterion even when CRITERION_RE can't read it. Only plain remarks such as "AC1 of the
# earlier draft" are left out, so a criterion is never dropped in silence.
CRITERION_LIKE_RE = re.compile(r"(?!AC\d+ (?:of|was|covers|and)\b)[\W_]*(?:\d+[.)][\W_]*)?AC[\s_-]*\d", re.IGNORECASE)
LIST_ITEM_RE = re.compile(r"(?:[-*+]|\d+[.)])\s+\S")
NO_MILESTONE_RE = re.compile(r"(?:none|n/?a|tb[acd]|unknown|undecided|not (?:yet|recorded|set|decided|known|planned)|"
                             r"to be (?:determined|decided|defined|confirmed|agreed|set|scheduled))\b.*|"
                             r"(?:later|pending|future|someday)\b\D*|[\W_]*", re.IGNORECASE)
# A passed test result, with nothing in parentheses but counts, a duration and names of test files. Anything else is
# refused: a list of words that mean failure would always miss one.
TEST_COUNT = (r"(?:\d+ (?:(?:sub)?tests? )?(?:passed|skipped)|(?:0|no) (?:tests? )?(?:failed|failures?|errors?)|"
              r"(?:failed|failures|errors)[:=] ?0)")
TEST_FILE = r"[\w./\\-]*\w\.(?:py|jsx?|tsx?|go|rs|java|rb|sh)(?:(?:::\w+)+(?:\[[^\]]*\])?)?"
TEST_NOTE = rf"(?:{TEST_COUNT}|{TEST_FILE}|\d+(?:\.\d+)? ?s)"
TESTS_PASSED_RE = re.compile(rf"Passed(?: ?\({TEST_NOTE}(?:(?:[,;]| and| in)? {TEST_NOTE})*\))?\.?", re.IGNORECASE)
RESULT_RE = re.compile(r"(?:[-*+]\s+)?\**(Tests|AC\d+)\**\s*:\s*\**\s*(.*)")


def tracked(root: Path) -> bool:
    """Whether this project was set up with story tracking; older projects carry on without it."""
    return (root / MARKER).is_file()


def _read(path: Path) -> str:
    """The file's text, or nothing when it is missing or unreadable."""
    try:
        return control_audit.read_regular(path).decode("utf-8-sig")
    except (OSError, UnicodeError):
        return ""


def _prose(text: str) -> list[str]:
    """The lines a reader sees as text: no comments and no code blocks."""
    lines, fence = [], ""
    for line in re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.S).splitlines():
        marker = re.match(r" {0,3}(`{3,}|~{3,})(.*)", line)
        if fence:
            if marker and marker.group(1).startswith(fence) and not marker.group(2).strip():
                fence = ""
        elif marker:
            fence = marker.group(1)
        else:
            words = " ".join(line.split())  # a long run of spaces must not slow the patterns down
            lines.append(words if line[:1].strip() else "  " + words if words else "")
    return lines


def _sections(text: str, level: int) -> list[tuple[str, list[str]]]:
    """(heading, lines) of each section at this heading level, in order."""
    found: list[tuple[str, list[str]]] = []
    inside = False
    for line in _prose(text):
        heading = re.match(r"(#{1,6})\s+(.*)", line)
        if heading and len(heading.group(1)) <= level:
            inside = len(heading.group(1)) == level
            if inside:
                found.append((heading.group(2).strip(), []))
        elif inside:
            found[-1][1].append(line)
    return found


def _repeated(names: list[str]) -> list[str]:
    return sorted({n for n in names if names.count(n) > 1})


# ---- requirements -----------------------------------------------------------

def _requirements(spec: str) -> tuple[list[tuple[str, str, str]], list[str]]:
    """((ID, requirement, target milestone) of each row in the Requirements table, what could not be read)."""
    rows, problems = [], []
    columns: list[str] = []
    for title, lines in _sections(spec, 3):
        for line in map(str.strip, lines if title.lower() == "requirements" else []):
            if not line.startswith("|"):
                if REQUIREMENT_LIKE_RE.match(line):
                    problems.append(f"{line!r} is not a row of the Requirements table")
                continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", re.sub(r"^\||\|$", "", line))]
            if not "".join(cells).strip(":- "):
                continue  # the line under the header
            names = [c.strip("*` ").lower() for c in cells]
            if "id" in names or not columns:
                columns = names
                if not set(REQUIREMENT_COLUMNS) <= set(names):
                    return [], ["the Requirements table needs the columns ID, Requirement and Target Milestone"]
                continue
            row = dict(zip(columns, cells + [""] * len(columns)))
            name = row["id"].strip("*`")
            if len(cells) > len(columns):
                problems.append(f"{name} has more cells than the table has columns; write a | inside a cell as \\|")
            rows.append((name, row["requirement"], row["target milestone"]))
    return rows, problems


def requirement_problems(spec: str) -> list[str]:
    """Why the spec's requirements are not ready to plan from; empty when they are."""
    rows, problems = _requirements(spec)
    if not rows and not problems:
        problems = ["Requirements lists no requirement; add a table row such as "
                    "| REQ-001 | <requirement> | <target milestone> |"]
    for name, requirement, milestone in rows:
        if not REQUIREMENT_ID_RE.fullmatch(name):
            problems.append(f"requirement ID {name!r} must look like REQ-001")
        if not requirement:
            problems.append(f"{name} has no Requirement")
        if NO_MILESTONE_RE.fullmatch(milestone):
            problems.append(f"{name} has no Target Milestone")
    return problems + [f"{name} is listed more than once" for name in _repeated([r[0] for r in rows])]


# ---- stories ----------------------------------------------------------------

def _stories(text: str) -> dict[str, list[dict]]:
    """Every story by its ID, with each value given for its fields and its criteria."""
    found: dict[str, list[dict]] = {}
    for title, lines in _sections(text, 3):
        name = title.split(":")[0].strip()
        if not STORY_ID_RE.fullmatch(name):
            continue
        story: dict = {field: [] for field in STORY_FIELDS}
        story.update(criteria=[], unnamed=0)
        field = ""
        for line in lines:
            match = FIELD_RE.match(line)
            criterion = CRITERION_RE.match(line.strip())
            if criterion:  # wherever it stands, so another label can't hide it
                story["criteria"].append((criterion.group(1), criterion.group(2).strip()))
            elif match and not CRITERION_LIKE_RE.match(line):
                field = match.group(1).strip()
                if field in STORY_FIELDS:
                    story[field].append(match.group(2).strip())
            elif CRITERION_LIKE_RE.match(line) or field == "Acceptance Criteria" and LIST_ITEM_RE.match(line):
                story["unnamed"] += 1
        found.setdefault(name, []).append(story)
    return found


def _unread_stories(text: str) -> list[str]:
    """Headings and bold lines that were meant as a story but are not one."""
    readable = _stories(text)
    unread, title, is_story = [], "", False
    for line in _prose(text):
        heading = re.match(r"(#{1,6})\s+(.*)|\*\*([^*]+)\*\*$", line)
        field = FIELD_RE.match(line)
        if heading:
            name = (heading.group(2) or heading.group(3)).strip()
            read = heading.group(1) == "###" and bool(STORY_ID_RE.fullmatch(name.split(":")[0].strip()))
            if len(heading.group(1) or "") in (1, 2, 3):
                title, is_story = name, read
            about = re.match(r"US-\d+\b", name)
            note = heading.group(1) != "###" and about and about.group() in readable  # about a story, not one itself
            if not read and not note and STORY_LIKE_RE.match(name):
                unread.append(name)
        elif field and not is_story and field.group(1).strip() in ("Story Points", "Acceptance Criteria"):
            unread.append(title)
    return [f"{name!r} is not read as a story; write its heading as '### US-001: <title>'" for name in dict.fromkeys(unread)]


def _problems_of(name: str, stories: dict[str, list[dict]], spec: str) -> list[str]:
    if name not in stories:
        return [f"{name} is not in {STORIES}; it needs a heading such as '### {name}: <title>'"]
    if len(stories[name]) > 1:
        return [f"{name} is in {STORIES} more than once"]
    story = stories[name][0]
    problems = []
    for field in STORY_FIELDS:
        if len(story[field]) > 1:
            problems.append(f"{field} is given more than once")
        elif field != "Acceptance Criteria" and not "".join(story[field]):
            problems.append(f"has no {field}")
    points, requirement = ("".join(story[f]) for f in ("Story Points", "Requirement"))
    if len(story["Story Points"]) == 1 and points and points not in POINTS:
        problems.append(f"Story Points {points!r} must be one of {', '.join(POINTS)}")
    if story["unnamed"]:
        problems.append("an acceptance criterion needs an ID such as AC1, written as '- AC1: Given ...'")
    elif not story["criteria"]:
        problems.append("has no Acceptance Criteria such as '- AC1: Given ..., when ..., then ...'")
    problems += [f"{ac} is empty" for ac, text in story["criteria"] if not text]
    problems += [f"{ac} is listed more than once" for ac in _repeated([ac for ac, _ in story["criteria"]])]
    problems = [f"{name}: {p}" if p[0].isupper() or p.startswith("an ") else f"{name} {p}" for p in problems]
    if len(story["Requirement"]) == 1 and requirement:
        if requirement not in [r[0] for r in _requirements(spec)[0]]:
            problems.append(f"{name}: requirement {requirement} is not in the spec's Requirements table")
        else:
            problems += [f"{name}: {p}" for p in requirement_problems(spec) if p.startswith(requirement + " ")]
    return problems


def story_problems(root: Path, name: str | None = None) -> list[str]:
    """Why a story, or without a name every story, is not ready to work on."""
    text, spec = _read(root / STORIES), _read(root / SPEC)
    stories = _stories(text)
    if name:
        return _problems_of(name, stories, spec)
    problems = [p for each in stories for p in _problems_of(each, stories, spec)] + _unread_stories(text)
    return problems if stories or problems else [f"{STORIES} has no story; each one needs a heading such as '### US-001: <title>'"]


# ---- tasks ------------------------------------------------------------------

def story_id(task: dict) -> str:
    """The story a task belongs to, or empty when it names none."""
    value = str(task.get("Story ID", "")).strip()
    return value if STORY_ID_RE.fullmatch(value) else ""


def checks_story(task: dict) -> bool:
    """Whether finishing this task accepts its story."""
    return bool(story_id(task)) and owner(task) == CHECKER


def board_problems(tasks: list[dict]) -> list[str]:
    """Story IDs that can't be read, and build work that names no story.

    A finished task may predate story tracking. A proposed one can wait for its story until it is released.
    """
    problems = []
    for task in tasks:
        value, kind = str(task.get("Story ID", "")).strip(), status_kind(task.get("Status", ""))
        if kind == "complete":
            continue
        given = [line for line in str(task.get("raw", "")).splitlines() if re.match(r"[\W_]*Story ID[\s*_]*:", line, re.I)]
        if len(given) > 1:
            problems.append(f"{task['Task ID']}: Story ID is given more than once")
            continue
        if given and "Story ID" not in task:
            problems.append(f"{task['Task ID']}: Story ID must be written as **Story ID**: value")
            continue
        if story_id(task) or NO_STORY_RE.fullmatch(value):
            continue
        if value:
            problems.append(f"{task['Task ID']}: Story ID {value!r} must be US-001 or None: <reason>")
        elif kind != "backlog" and "implementation" in (required_authorities(task) or []):
            problems.append(f"{task['Task ID']} is build work but has no Story ID; name its story, or write None: <reason>")
    return problems


def checking_instructions(root: Path, task: dict) -> list[str]:
    """What the QA Engineer must record for the story to be accepted."""
    if not checks_story(task):
        return []
    name = story_id(task)
    story = _stories(_read(root / STORIES)).get(name, [{"criteria": []}])[0]
    lines = "\n".join([f"## Story acceptance: {name}", "- Tests: Passed",
                       *(f"- {ac}: Confirmed" for ac, _ in story["criteria"])])
    return [f"Run the tests of {name} and check every acceptance criterion in {STORIES}. Record what you found in this "
            "task's evidence file as its own section, in exactly this form and with no other lines. Put the proof in "
            "parentheses after a result; after Tests, only counts and test files, such as (18 passed, 0 failed). Where a test "
            "fails or a criterion isn't met, write Failed and set this task's Status to "
            f"'Blocked: <reason>'. Only a section added in this run counts: leave earlier ones as they are "
            f"and add yours after them.\n{lines}"]


# ---- acceptance -------------------------------------------------------------

def _confirmations(text: str, name: str) -> list[str]:
    """Every acceptance section for this story in an evidence file, in order."""
    return ["\n".join(line.strip() for line in body if line.strip())
            for title, body in _sections(text.lstrip("\ufeff"), 2) if title == f"Story acceptance: {name}"]


def confirmations(texts: dict[str, str], name: str) -> dict[str, list[str]]:
    """The acceptance sections in each of a task's evidence files, noted before it runs."""
    return {path: _confirmations(text, name) for path, text in texts.items()}


def confirmation(texts: dict[str, str], name: str, before: dict[str, list[str]]) -> list[str]:
    """The last acceptance section in each evidence file, as plain lines, if this run added it.

    ``before`` is what the files held when the task was handed out. A section that
    was already there may come from an earlier check or from a developer, so it
    must stay as it was and a new one must follow it.
    """
    lines: list[str] = []
    for path, sections in confirmations(texts, name).items():
        old = before.get(path)
        if old is not None and len(sections) > len(old) and sections[:len(old)] == old:
            lines += sections[-1].splitlines()
    return lines


def digest(lines: list[str]) -> str | None:
    return hashlib.sha256("\n".join(lines).encode()).hexdigest() if lines else None


def _work(name: str, tasks: list[dict], records: list[dict]) -> list[dict]:
    """The runs that built this story. Writing the story or checking it is not building it."""
    owners = {t["Task ID"]: owner(t) for t in tasks}
    ids = {t["Task ID"] for t in tasks if story_id(t) == name}
    found = []
    for record in records:
        story, task = record.get("story"), record.get("task_id")
        ours = story.get("id") == name if isinstance(story, dict) else task in ids
        if ours and (record.get("owner") or owners.get(task)) not in (WRITER, CHECKER):
            found.append(record)
    return found


def acceptance(root: Path, task: dict, tasks: list[dict], records: list[dict], lines: list[str],
               accepted_at: str) -> tuple[list[str], dict]:
    """(why the story is not accepted, its record when it is).

    ``records`` are the results of earlier runs that reached an agent, and
    ``lines`` the QA Engineer's confirmation from this run.
    """
    name = story_id(task)
    problems = story_problems(root, name)
    story = _stories(_read(root / STORIES)).get(name, [{"criteria": []}])[0]
    problems += [f"{t['Task ID']} is {t.get('Status')}" for t in tasks if story_id(t) == name
                 and t["Task ID"] != task["Task ID"] and status_kind(t.get("Status", "")) != "complete"]
    if not lines:
        problems.append(f"the evidence has no new '## Story acceptance: {name}' section; check the story, leave "
                        "earlier sections as they are and add a new one after them")
    else:
        results: dict[str, list[str]] = {}
        for line in lines:
            match = RESULT_RE.fullmatch(line)
            if match:
                results.setdefault(match.group(1), []).append(match.group(2))
            else:
                problems.append(f"{line!r} is not a result; keep notes out of the '## Story acceptance' section")

        def all_say(key: str, word: str) -> bool:
            return bool(results.get(key)) and all(re.fullmatch(word + r"\.?(?:\s*\(.*\))?\.?", r) for r in results[key])

        if not all_say("Tests", "Passed"):
            problems.append("its tests are not recorded as Passed")
        elif not all(map(TESTS_PASSED_RE.fullmatch, results["Tests"])):
            problems.append("its Tests line may hold only counts and test files after Passed, such as "
                            "(18 passed, 0 failed, tests/test_notes.py)")
        named = [ac for ac, _ in story["criteria"]]
        for ac in dict.fromkeys([*named, *(k for k in results if k != "Tests")]):
            if not all_say(ac, "Confirmed"):
                problems.append(f"{ac} is not Confirmed")
    work = _work(name, tasks, records)
    started = min(filter(None, (r.get("dispatched_at_utc") or r.get("checked_at_utc") for r in work)), default=None)
    if not started or not any(r.get("outcome") == "pass" and r.get("dispatch_phase") != "plan" for r in work):
        problems.append("no finished run built it")
    if problems:
        return problems, {}
    elapsed = datetime.strptime(accepted_at, TIME_FORMAT) - datetime.strptime(started, TIME_FORMAT)
    return [], {"id": name, "requirement": story["Requirement"][0], "points": int(story["Story Points"][0]),
                "started_at_utc": started, "accepted_at_utc": accepted_at,
                "elapsed_seconds": max(0, int(elapsed.total_seconds()))}


def summary(records: list[dict]) -> dict:
    """Accepted stories and the time they took per point, from run results in order.

    Only a story's latest run counts, so rework after acceptance reopens it.
    """
    latest: dict[str, dict | None] = {}
    for record in records:
        story = record.get("story")
        if isinstance(story, dict) and isinstance(story.get("id"), str):
            accepted = record.get("outcome") == "pass" and "accepted_at_utc" in story
            latest[story["id"]] = story if accepted else None
    done = [s for s in latest.values() if s]
    points = sum(s["points"] for s in done)
    return {
        "accepted": done,
        "not_accepted": [name for name, story in latest.items() if not story],
        "points_accepted": points,
        "hours_per_point": round(sum(s["elapsed_seconds"] for s in done) / 3600 / points, 2) if points else None,
    }

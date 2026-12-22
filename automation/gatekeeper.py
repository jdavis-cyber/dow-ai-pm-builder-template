#!/usr/bin/env python3
"""Provider-neutral gate and authority checks for governed factory runs.

Authority decisions are independent of model runtimes. Provider-specific
configuration lives in separate modules; sign refreshes existing configuration.
This module answers one question for the factory dispatcher:
"Is this action legal under the current project governance state?"
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import re
import secrets
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

if __name__ == "__main__":
    # Neither read nor write cached bytecode: git ignores __pycache__, so a planted
    # .pyc would otherwise run in place of the reviewed source.
    sys.dont_write_bytecode, sys.pycache_prefix = True, os.devnull

import control_audit
import task_board

ROOT = Path.cwd()
GATE_STATE = ROOT / ".governance" / "gate_state.json"
PROTECTED_SOURCE_PREFIXES = (
    "src/",
    "services/",
    "packages/",
    "database/",
    "infrastructure/",
    "execution/",
)
# Authority records are written by the human operator only. No agent action may
# write them, whatever the current authorization state, and the post-dispatch
# audit flags any adapter change here.
AUTHORITY_PREFIXES = (
    ".governance/",
)
# What governs the factory itself: its code, roles, provider settings and git
# internals. No task may change these, whatever has been authorized.
CONTROL_PREFIXES = (
    *AUTHORITY_PREFIXES,
    "automation/",
    "subagents/",
    ".agent/",
    ".codex/",
    ".claude/",
    ".gemini/",
    ".git/",
    "AGENTS.md",
    "CLAUDE.md",
    "CODEX.md",
    "GEMINI.md",
    "TEMPLATE_PROVENANCE.md",
    "factory.config.json",
    "factory.config.example.json",
)
# Files that grant an agent permissions, steer it, or make an editor, shell or git
# run something on its own. Tools read them in any folder, so any folder counts.
TOOL_SETTINGS = (
    ".claude", ".codex", ".gemini", ".cursor", ".opencode", ".agents", ".vscode", ".idea", ".mcp.json",
    ".envrc", ".devcontainer", ".zed", ".windsurf", ".windsurfrules", ".cursorrules", ".aider.conf.yml",
    "copilot-instructions.md", ".gitconfig", "opencode.json", "opencode.jsonc", "CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "AGENTS.override.md",
    "CODEX.md", "GEMINI.md", ".git", ".gitmodules", ".gitattributes",
)
PLANNING_PREFIXES = (
    "docs/",
    "orchestration/",
    "directives/",
    "requirements/",
    "memory/",
    "PROJECT.md",
    "README.md",
    "KICKOFF.md",
)
AUTHORITY_FLAGS = (
    "implementation_authorized",
    "source_admission_authorized",
    "external_tracker_writes_authorized",
    "deployment_authorized",
    "real_data_or_api_authorized",
    "cdrl_submission_authorized",
    "risk_acceptance_authorized",
    "control_closure_authorized",
)
# The Requires Authority name of each flag, as task boards and approve-gate use it.
AUTHORITY_NAMES = {
    "implementation": "implementation_authorized",
    "source-admission": "source_admission_authorized",
    "tracker-write": "external_tracker_writes_authorized",
    "deploy": "deployment_authorized",
    "real-data": "real_data_or_api_authorized",
    "cdrl-submit": "cdrl_submission_authorized",
    "risk-accept": "risk_acceptance_authorized",
    "control-close": "control_closure_authorized",
}
SIGNATURE_FIELD = "operator_signature"
OPERATOR_KEY_ENV = "FACTORY_OPERATOR_KEY_FILE"
OVERRIDE_REGISTER = Path(".governance/security-compliance/override-register.md")


def parse_iso8601(value: str) -> datetime:
    """Parse an ISO-8601 timestamp, accepting the UTC Z suffix."""
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def implementation_override(state: dict) -> bool:
    """Recognize an operator-signed, unexpired Human Director row."""
    if not state.get("override_register_sha256") or not state.get(SIGNATURE_FIELD) or signature_error(state):
        return False
    try:
        content_bytes = control_audit.read_regular(ROOT / OVERRIDE_REGISTER)
        if hashlib.sha256(content_bytes).hexdigest() != state["override_register_sha256"]:
            return False
        content = content_bytes.decode("utf-8")
    except (OSError, UnicodeError):
        return False
    now = datetime.now(timezone.utc)
    content = re.sub(r"<!--.*?(?:-->|$)", "", content, flags=re.DOTALL)
    fence = ""
    for row in content.splitlines():
        stripped = row.lstrip()
        if stripped.startswith(("```", "~~~")):
            marker = stripped[:3]
            if not fence:
                fence = marker
            elif marker == fence:
                fence = ""
            continue
        if fence:
            continue
        if not row.strip().startswith("|") or not row.strip().endswith("|"):
            continue
        cells = [cell.strip().strip("`") for cell in row.strip().strip("|").split("|")]
        if len(cells) != 7:
            continue
        date, event, authority, requester, approver, evidence, expiry = cells
        if event != "implementation-override" or authority != "implementation_authorized=true":
            continue
        if not requester or not approver.startswith("Human Director: "):
            continue
        name = approver.removeprefix("Human Director: ").strip()
        if any(not value or value.lower() in {"tbd", "todo", "pending", "n/a"}
               or "[" in value or "<" in value for value in (requester, name, evidence)):
            continue
        try:
            created = parse_iso8601(date)
            expires = parse_iso8601(expiry)
            if created.tzinfo is None or expires.tzinfo is None or not created <= now < expires:
                continue
            evidence_path = (ROOT / evidence).resolve()
            evidence_path.relative_to(ROOT.resolve())
            if not evidence_path.is_file() or not evidence_path.stat().st_size:
                continue
        except (ValueError, OSError):
            continue
        return True
    return False


def implementation_permission(state: dict) -> bool:
    """Verified sign-off or a Human Director override grants source access."""
    if authority_error(state):
        return False
    signed_off = (
        state.get("implementation_authorized") is True
        and state.get("approval_state") == "approved"
        and bool(state.get("decision") or state.get("decision_record"))
    )
    return signed_off or implementation_override(state)


def operator_key_path() -> Path:
    """Where the operator's signing key lives. It must be outside the project."""
    override = os.environ.get(OPERATOR_KEY_ENV, "").strip()
    if override:
        return Path(override).expanduser()
    return Path.home() / ".config" / "dow-factory" / "operator.key"


def _inside_project(path: Path) -> bool:
    try:
        path.resolve().relative_to(ROOT.resolve())
        return True
    except ValueError:
        return False


def _read_operator_key() -> tuple[bytes | None, str]:
    path = operator_key_path()
    if _inside_project(path):
        return None, f"operator key {path} is inside the project; it must live outside the agent's write set"
    try:
        key = path.read_bytes().strip()
    except OSError:
        return None, f"operator key {path} is unavailable"
    if len(key) < 32:
        return None, f"operator key {path} is too short"
    return key, ""


def _signed_payload(state: dict) -> bytes:
    body = {k: v for k, v in state.items() if k != SIGNATURE_FIELD}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def project_id() -> str:
    """Identifies this project wherever it is checked out.

    A generated project's provenance file names it and the moment it was
    created, so an approval follows the project to another machine but does not
    fit a different project. The template itself has no such file and is known
    by its location.
    """
    try:
        identity = (ROOT / "TEMPLATE_PROVENANCE.md").read_bytes().replace(b"\r\n", b"\n")
    except OSError:
        identity = str(ROOT.resolve()).encode()
    return hashlib.sha256(identity).hexdigest()[:24]


def _newest_signatures_path() -> Path:
    """Operator-side note of when each record was last signed, so an older one can't return."""
    return operator_key_path().parent / "signed-states" / f"{project_id()}.json"


def _record_key(record: dict) -> str:
    """Which record this is: the gate state, or one task's plan approval or gate decision."""
    kind = "plan" if "plan" in record else "gate" if "decision_record_sha256" in record else ""
    return f"{kind}:{record.get('task_id')}" if kind else "gate state"


def _newest_signature(record: dict) -> str:
    """When this computer last saw the record signed; empty when it hasn't."""
    return str((_load_record(_newest_signatures_path()) or {}).get(_record_key(record), ""))


def note_signature(record: dict) -> None:
    """Remember a valid signature unless a newer one is already known."""
    path = _newest_signatures_path()
    known = _load_record(path) or {}
    known[_record_key(record)] = max(str(record.get("signed_at_utc", "")), _newest_signature(record))
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    path.write_text(json.dumps(known, indent=2) + "\n", encoding="utf-8")


def sign_state(state: dict, key: bytes) -> dict:
    """The state with a signature that is valid for this project only."""
    signed = {k: v for k, v in state.items() if k != SIGNATURE_FIELD}
    signed["project_id"] = project_id()
    signed.pop("signed_at_utc", None)
    moment = datetime.now(timezone.utc)
    newest = _newest_signature(signed)
    if newest:
        # Always newer than the last one, even if that was signed by a computer whose clock is ahead.
        moment = max(moment, parse_iso8601(newest) + timedelta(microseconds=1))
    signed["signed_at_utc"] = moment.strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    signed[SIGNATURE_FIELD] = {
        "alg": "hmac-sha256",
        "value": hmac.new(key, _signed_payload(signed), hashlib.sha256).hexdigest(),
    }
    return signed


def grants_authority(state: dict) -> bool:
    return str(state.get("approval_state", "")).lower() == "approved" or any(
        bool(state.get(flag)) for flag in AUTHORITY_FLAGS)


def signature_error(state: dict) -> str:
    """Verify signed drafts too: they can carry an implementation override."""
    if not grants_authority(state) and SIGNATURE_FIELD not in state and "override_register_sha256" not in state:
        return ""
    sig = state.get(SIGNATURE_FIELD)
    if not isinstance(sig, dict) or sig.get("alg") != "hmac-sha256" or not sig.get("value"):
        return "gate state grants authority without an operator signature; run `gatekeeper.py sign` as the operator"
    key, problem = _read_operator_key()
    if key is None:
        return "cannot verify operator signature: " + problem
    expected = hmac.new(key, _signed_payload(state), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, str(sig.get("value"))):
        return ("operator signature does not match the gate state; the state was changed after signing, or was "
                "signed with a different operator key")
    if "project_id" not in state:
        return ("gate state was signed by an earlier version of the factory; review it, then run "
                "`gatekeeper.py sign` as the operator")
    if state["project_id"] != project_id():
        return ("gate state was signed for another project; review it, then run "
                "`gatekeeper.py sign` here as the operator")
    if str(state.get("signed_at_utc", "")) < _newest_signature(state):
        return ("gate state is not the one the operator signed most recently; review it, then run "
                "`gatekeeper.py sign` as the operator")
    return ""


def _signed_record_error(record: dict, what: str) -> str:
    """Empty when the operator signed this record for this project."""
    key, problem = _read_operator_key()
    if key is None:
        return f"cannot verify {what}: {problem}"
    sig = record.get(SIGNATURE_FIELD)
    expected = hmac.new(key, _signed_payload(record), hashlib.sha256).hexdigest()
    if not isinstance(sig, dict) or not hmac.compare_digest(expected, str(sig.get("value", ""))):
        return f"{what} is not signed by the operator"
    if record.get("project_id") != project_id():
        return f"{what} was signed for another project"
    if str(record.get("signed_at_utc", "")) < _newest_signature(record):
        return f"{what} was replaced by a newer one; approve it again if it should count"
    return ""


def _load_record(path: Path) -> dict | None:
    """A signed record as a dict, or None when missing or malformed."""
    try:
        record = json.loads(control_audit.read_regular(path))
    except (OSError, ValueError, RecursionError):
        return None
    return record if isinstance(record, dict) else None


def _project_file_digest(path: str) -> str | None:
    """SHA-256 of a non-empty project file; None when missing, empty or outside the project."""
    file = ROOT / path
    try:
        raw = control_audit.read_regular(file)
    except (OSError, ValueError):
        return None
    return hashlib.sha256(raw).hexdigest() if raw.strip() and _inside_project(file) else None


def plan_approval_path(task_id: str) -> Path:
    return ROOT / ".governance" / "plan-approvals" / f"{task_id}.json"


def plan_approval_error(task_id: str, plan_path: str) -> str:
    """Empty when the operator signed an approval of this exact plan."""
    record = _load_record(plan_approval_path(task_id))
    if record is None:
        return f"no operator plan approval for {task_id}; run `python3 automation/gatekeeper.py approve-plan {task_id} <plan>`"
    digest = _project_file_digest(plan_path)
    if digest is None:
        return f"plan {plan_path} for {task_id} is missing"
    if record.get("task_id") != task_id or record.get("plan") != plan_path or record.get("plan_sha256") != digest:
        return f"plan {plan_path} changed after it was approved, or the approval is for another task"
    return _signed_record_error(record, f"plan approval for {task_id}")


def gate_decision_path(task_id: str) -> Path:
    """Where the operator's signed decision for a gate task is kept."""
    return ROOT / ".governance" / "gate-decisions" / f"{task_id}.json"


def gate_decision_error(task_id: str) -> str:
    """Empty when the operator signed the decision record of this gate task."""
    record = _load_record(gate_decision_path(task_id))
    if record is None:
        return (f"no operator gate decision for {task_id}; run "
                f"`python3 automation/gatekeeper.py approve-gate {task_id} <decision record>`")
    digest = _project_file_digest(str(record.get("decision_record", "")))
    if record.get("task_id") != task_id or digest is None or record.get("decision_record_sha256") != digest:
        return f"the decision record for {task_id} changed after it was signed, is missing, or is for another task"
    return _signed_record_error(record, f"gate decision for {task_id}")


def authority_error(state: dict) -> str:
    """Why this gate state grants nothing: its own signature, or a gate decision behind it, no longer stands.

    ``granted_by`` names the gate task whose signed decision granted each authority.
    One the operator signed directly with ``sign`` has no entry.
    """
    problem = signature_error(state)
    if problem:
        return problem
    granted_by = state.get("granted_by") or {}
    for name, flag in AUTHORITY_NAMES.items():
        task_id = granted_by.get(flag)
        if not state.get(flag) or not task_id:
            continue
        problem = gate_decision_error(task_id)
        if not problem and name not in (_load_record(gate_decision_path(task_id)) or {}).get("authorized", []):
            problem = f"the signed decision for {task_id} does not grant it"
        if problem:
            return (f"{flag} rests on a gate decision that no longer stands: {problem}. Restore the record, or run "
                    f"`python3 automation/gatekeeper.py approve-gate {task_id} <decision record> --authorize {name}`")
    return ""


def completion_error(task: dict) -> str:
    """Why a task marked complete doesn't count: the operator approval it needs is missing."""
    if task_board.is_gate_decision(task):
        problem = gate_decision_error(task["Task ID"])
        if problem:
            return problem
    return plan_approval_error(task["Task ID"], task_board.plan_path(task)) if task_board.human_gate(task) else ""


def operator_records(since: str = "") -> set[str]:
    """Governance files the operator validly signed at or after ``since`` (UTC, ISO 8601)."""
    signed = set()

    def fresh(record: dict) -> bool:
        return str(record.get("signed_at_utc", ""))[:19] >= since[:19]

    for folder in ("plan-approvals", "gate-decisions"):
        for path in (ROOT / ".governance" / folder).glob("*.json"):
            record = _load_record(path)
            if (record is not None and fresh(record) and not path.is_symlink()
                    and not _signed_record_error(record, path.name)):
                signed.add(path.relative_to(ROOT).as_posix())
                decision = str(record.get("decision_record", ""))
                if decision and _project_file_digest(decision) == record.get("decision_record_sha256"):
                    signed.add(decision)
    state = _load_record(GATE_STATE)
    if (state and SIGNATURE_FIELD in state and fresh(state) and not signature_error(state)
            and not GATE_STATE.is_symlink()):
        signed.add(GATE_STATE.relative_to(ROOT).as_posix())
        if _project_file_digest(OVERRIDE_REGISTER.as_posix()) == state.get("override_register_sha256"):
            signed.add(OVERRIDE_REGISTER.as_posix())
        # Signing refreshes the generated Codex settings.
        import codex_config
        if codex_config.is_current(implementation_permission(state)):
            signed.add(codex_config.CODEX_CONFIG_PATH.as_posix())
    return signed


def note_current_signatures() -> None:
    """Learn the newest valid signatures from records that arrived from another computer."""
    folders = [ROOT / ".governance" / name for name in ("plan-approvals", "gate-decisions")]
    for path in (p for folder in folders for p in folder.glob("*.json")):
        record = _load_record(path)
        if record is not None and not _signed_record_error(record, path.name):
            note_signature(record)
    state = _load_record(GATE_STATE)
    if state and SIGNATURE_FIELD in state and not signature_error(state):
        note_signature(state)


def _register_problem(state: dict) -> str:
    """Why the override register may hold rows the operator hasn't signed; empty when it can't."""
    try:
        now = hashlib.sha256((ROOT / OVERRIDE_REGISTER).read_bytes()).hexdigest()
    except OSError:
        now = None
    known = {state.get("override_register_sha256")} if SIGNATURE_FIELD in state else {None}
    if SIGNATURE_FIELD not in state:
        try:
            blank = ROOT / "automation/templates/override-register.md"
            known.add(hashlib.sha256(blank.read_bytes()).hexdigest())
        except OSError:
            pass
    return "" if now in known else (f"{OVERRIDE_REGISTER.as_posix()} changed since you last signed it; review it, run "
                                    "`python3 automation/gatekeeper.py sign`, then approve the gate")


def _write_signed(path: Path, record: dict, key: bytes) -> None:
    """Sign a record with the operator's key and save it."""
    signed = sign_state(record, key)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(signed, indent=2) + "\n", encoding="utf-8")
    note_signature(signed)


def approve_plan(task_id: str, plan_path: str) -> int:
    """Operator command: approve the plan a Human Gate task wrote."""
    key, problem = _read_operator_key()
    if key is None:
        print("REFUSAL: " + problem + "; run `gatekeeper.py init-operator-key` first")
        return 2
    digest = _project_file_digest(plan_path)
    if not task_board.TASK_ID_RE.fullmatch(task_id) or digest is None:
        print(f"REFUSAL: plan {plan_path} is missing or empty, or {task_id} is not a task ID")
        return 2
    _write_signed(plan_approval_path(task_id), {"task_id": task_id, "plan": plan_path, "plan_sha256": digest}, key)
    print(f"plan approved for {task_id}: {plan_path}; set the task status to Plan Approved and commit the change")
    return 0


def approve_gate(task_id: str, record_path: str, authorize: str) -> int:
    """Operator command: sign a gate decision and, if asked, the authority it grants."""
    key, problem = _read_operator_key()
    if key is None:
        print("REFUSAL: " + problem + "; run `gatekeeper.py init-operator-key` first")
        return 2
    board = ROOT / "orchestration" / "tasks.md"
    tasks = {t["Task ID"]: t for t in task_board.parse_tasks(task_board.read_board(board))} if board.is_file() else {}
    task = tasks.get(task_id)
    if task is None or not task_board.is_gate_decision(task):
        print(f"REFUSAL: {task_id} is not a gate decision on the task board")
        return 2
    digest = _project_file_digest(record_path)
    if digest is None:
        print(f"REFUSAL: decision record {record_path} is missing, empty or outside the project")
        return 2
    granted = [a.strip() for a in authorize.split(",") if a.strip()]
    unknown = [a for a in granted if a not in AUTHORITY_NAMES]
    if unknown:
        print(f"REFUSAL: unknown authority {', '.join(unknown)}; use {', '.join(AUTHORITY_NAMES)}")
        return 2
    state = load_state()
    granted_by = dict(state.get("granted_by") or {})
    # What this gate granted before and the new decision doesn't.
    withdrawn = [flag for name, flag in AUTHORITY_NAMES.items()
                 if granted_by.get(flag) == task_id and state.get(flag) and name not in granted]
    if granted or withdrawn:
        problem = signature_error(state) or _register_problem(state)
        if problem:
            print("REFUSAL: " + problem)
            return 2
        granted_by.update({AUTHORITY_NAMES[a]: task_id for a in granted})
        state.update(granted_by={flag: t for flag, t in granted_by.items() if flag not in withdrawn},
                     **dict.fromkeys(withdrawn, False))
        state.update(approval_state="approved", decision=f"{task_id}: {task['Title']}", decision_record=record_path,
                     current_phase=f"Approved through {task_id}: {task['Title']}",
                     **{AUTHORITY_NAMES[a]: True for a in granted})
        problems = state_problems(state)
        if problems:
            print("REFUSAL: " + "; ".join(problems))
            return 2
    # The decision is saved first, so authority never exists without the decision behind it.
    try:
        _write_signed(gate_decision_path(task_id), {
            "task_id": task_id, "decision_record": record_path, "decision_record_sha256": digest,
            "authorized": granted}, key)
    except OSError as exc:
        print(f"REFUSAL: the gate decision can't be saved, so no authority was granted: {exc}; fix that and run this again")
        return 2
    if granted or withdrawn:
        try:
            code = sign(state)
        except OSError as exc:
            # It may have failed after the state was written, so don't claim nothing was granted.
            print(f"STOP: the decision for {task_id} is signed, but granting its authority did not finish: {exc}; "
                  "fix that and run this again")
            return 2
        if code != 0:
            print(f"The decision for {task_id} is signed, but granting its authority did not finish; fix the problem "
                  "above and run this again")
            return code
    if withdrawn:
        print(f"this decision withdraws {', '.join(withdrawn)}, which the earlier one for {task_id} granted")
    print(f"gate decision signed for {task_id}: {record_path}; set the task status to Done and commit the change")
    return 0


def initial_state() -> dict:
    return {
        "approval_state": "draft",
        "current_phase": "Sprint Zero / Phase 0",
        **dict.fromkeys(AUTHORITY_FLAGS, False),
    }


def load_state() -> dict:
    if not GATE_STATE.exists():
        return initial_state()
    try:
        return json.loads(control_audit.read_regular(GATE_STATE))
    except (OSError, RecursionError) as exc:
        raise ValueError(f"gate state is unreadable: {exc}") from exc


def rel(path: str) -> str:
    p = Path(path)
    try:
        return str(p.resolve().relative_to(ROOT.resolve())).replace("\\", "/")
    except Exception:
        return path.replace("\\", "/")


def project_paths(path: str) -> set[str] | None:
    """The path as written and with symlinks followed, relative to the project.

    Both count: a link in src/ is a source write wherever it points, and a link
    into .governance/ is an authority write wherever it sits. None when either
    lies outside the project.
    """
    written = Path(os.path.normpath(ROOT / path.replace("\\", "/")))
    names = set()
    for spelling, root in ((written, ROOT), (written.resolve(), ROOT.resolve())):
        try:
            names.add(spelling.relative_to(root).as_posix())
        except ValueError:
            return None
    return names


def _under(name: str, prefixes: tuple[str, ...]) -> bool:
    """Whether a path is one of the prefixes or inside one, ignoring case as macOS and Windows disks do."""
    name = name.casefold()
    return any(name == prefix.rstrip("/").casefold() or (prefix.endswith("/") and name.startswith(prefix.casefold()))
               for prefix in prefixes)


def is_planning_path(path: str) -> bool:
    return all(_under(name, PLANNING_PREFIXES) for name in project_paths(path) or [""])


def is_authority_path(path: str) -> bool:
    return any(_under(name, AUTHORITY_PREFIXES) for name in project_paths(path) or [])


def is_control_path(path: str) -> bool:
    """Whether the path is one of the factory's own files, which no authority opens."""
    settings = {name.casefold() for name in TOOL_SETTINGS}
    return any(name == "." or _under(name, CONTROL_PREFIXES) or not settings.isdisjoint(name.casefold().split("/"))
               for name in project_paths(path) or [])


def is_protected_source_path(path: str) -> bool:
    return any(_under(name, PROTECTED_SOURCE_PREFIXES) for name in project_paths(path) or [])


def paths_in_text(text: str) -> list[str]:
    """Extract path-shaped references without inferring intent from keywords."""
    paths = set()
    tokens = re.finditer(r'''`([^`\n]+)`|"([^"\n]+)"|'([^'\n]+)'|([^\s`"'<>()[\]{},;:=]+)''', text)
    for match in tokens:
        token = next(value for value in match.groups() if value is not None)
        quoted = match.group(4) is None
        # Keep quoted paths with spaces whole, but still inspect quoted prose
        # or commands such as "write src/app.py" for embedded paths.
        if quoted and len(token.split()) > 1:
            embedded = paths_in_text(token)
            if "/" not in token.split()[0].replace("\\", "/"):
                paths.update(embedded)
                continue
            paths.update(path for path in embedded if is_protected_source_path(path))
        path = token.replace("\\", "/").rstrip(".!?")
        while len(path) > 2 and path[0] in "*_" and path[-1] == path[0]:
            path = path[1:-1]
            quoted = True
        if quoted or "/" in path or re.fullmatch(r"(?:[\w.-]+\.[\w-]+|\.[\w-]+)", path):
            paths.add(path)
    return sorted(paths)


def effective_state(state: dict) -> dict:
    """Gate state with implementation_authorized set to the effective authority.

    A signed Human Director override grants source access while the stored
    flag stays false; every caller (selection, packets, write audit) must see
    the same answer. A bad signature, or a gate decision that no longer stands,
    yields an empty, unauthorized state.
    """
    implementation_allowed = implementation_permission(state)
    if authority_error(state):
        state = {}
    return {**state, "implementation_authorized": implementation_allowed}


def check_action(action: str, path: str | None = None, state: dict | None = None) -> tuple[bool, str]:
    if state is None:
        state = effective_state(load_state())
    action = action.lower().strip()
    path = path or ""

    if action in {"read", "inspect", "validate", "plan"}:
        return True, "read/inspect/validate/plan actions are allowed"

    if action in {"write", "edit", "create"}:
        if path and project_paths(path) is None:
            return False, f"write target {path} is outside the project; fail closed"
        if path and is_authority_path(path):
            return False, f"write to governance authority record {rel(path)} blocked; only the operator changes authority"
        if path and is_control_path(path):
            return False, f"write to factory control file {rel(path)} blocked; no task may change the factory itself"
        if path and is_protected_source_path(path):
            if state.get("implementation_authorized", False):
                return True, f"implementation/source write allowed for {rel(path)}; implementation_authorized is true"
            return False, f"implementation/source write blocked for {rel(path)}; implementation_authorized is false"
        if path and is_planning_path(path):
            return True, f"planning/governance write allowed for {rel(path)}"
        if path and state.get("implementation_authorized", False):
            # Tests, CI, build files and the rest of the software live outside src/.
            return True, f"project write allowed for {rel(path)}; implementation_authorized is true"
        return False, f"write target {rel(path) if path else '<unspecified>'} is not clearly planning/governance scope; fail closed"

    if action in {"admit-source", "source-admission"}:
        return (bool(state.get("source_admission_authorized", False)), "source admission authority required")

    if action in {"external-write", "tracker-write", "issue-import"}:
        return (bool(state.get("external_tracker_writes_authorized", False)), "external tracker write/import authority required")

    if action == "deploy":
        return (bool(state.get("deployment_authorized", False)), "deployment authority required")

    if action in {"real-data", "api-operation", "real-api"}:
        return (bool(state.get("real_data_or_api_authorized", False)), "real data/API operation authority required")

    if action in {"cdrl-submit", "cdrl-complete"}:
        return (bool(state.get("cdrl_submission_authorized", False)), "CDRL completion/submission authority required")

    if action == "risk-accept":
        return (bool(state.get("risk_acceptance_authorized", False)), "risk acceptance authority required")

    if action == "control-close":
        return (bool(state.get("control_closure_authorized", False)), "control closure authority required")

    return False, f"unknown action {action}; fail closed"


def status() -> int:
    state = load_state()
    print(json.dumps(state, indent=2, ensure_ascii=False))
    return 0


def state_problems(state: dict) -> list[str]:
    """Contradictions in a gate state, apart from its signature."""
    errors: list[str] = []
    approval = str(state.get("approval_state", "")).lower()
    if approval == "approved" and not (state.get("decision") or state.get("decision_record")):
        errors.append("approved gate state requires decision and/or decision_record")
    if state.get("implementation_authorized") and approval != "approved":
        errors.append("implementation_authorized cannot be true unless approval_state is approved")
    for key in AUTHORITY_FLAGS:
        if not isinstance(state.get(key, False), bool):
            errors.append(f"{key} must be true or false")
        elif state.get(key) and not state.get("implementation_authorized", False) and key != "external_tracker_writes_authorized":
            errors.append(f"{key} is true while implementation_authorized is false; confirm this is intentional")
    return errors


def verify_consistency() -> int:
    try:
        state = load_state()
        if not isinstance(state, dict):
            raise ValueError("gate state must be a JSON object")
    except ValueError as exc:
        print(f"CONSISTENCY ERROR: {exc}; restore {GATE_STATE.relative_to(ROOT).as_posix()} from git")
        return 2
    errors = state_problems(state)
    problem = authority_error(state)
    if problem:
        errors.append(problem)
    if errors:
        for e in errors:
            print("CONSISTENCY ERROR: " + e)
        return 2
    print("gatekeeper consistency check passed")
    return 0


def init_operator_key() -> int:
    path = operator_key_path()
    if _inside_project(path):
        print(f"REFUSAL: operator key {path} must live outside the project")
        return 2
    if path.exists():
        print(f"operator key already exists: {path}")
        return 0
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as fh:
        fh.write(secrets.token_hex(32) + "\n")
    print(f"operator key created: {path}")
    return 0


def sign(state: dict | None = None) -> int:
    """Operator command: sign the reviewed gate state and override register."""
    key, problem = _read_operator_key()
    if key is None:
        print("REFUSAL: " + problem + "; run `gatekeeper.py init-operator-key` first")
        return 2
    state = load_state() if state is None else state
    problems = state_problems(state) if isinstance(state, dict) else ["gate state must be a JSON object"]
    if problems:
        for problem in problems:
            print("REFUSAL: nothing signed: " + problem)
        return 2
    import codex_config
    problem = codex_config.ownership_problem() if (ROOT / codex_config.CODEX_CONFIG_PATH).exists() else ""
    if problem:
        print("REFUSAL: nothing signed: " + problem)
        return 2
    try:
        digest = hashlib.sha256((ROOT / OVERRIDE_REGISTER).read_bytes()).hexdigest()
    except FileNotFoundError:
        digest = None
    except OSError as exc:
        print(f"REFUSAL: cannot read override register: {exc}")
        return 2
    state["override_register_sha256"] = digest
    signed = sign_state(state, key)
    GATE_STATE.parent.mkdir(parents=True, exist_ok=True)
    GATE_STATE.write_text(json.dumps(signed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    note_signature(signed)
    granted = [flag for flag in AUTHORITY_FLAGS if signed.get(flag)]
    if implementation_override(signed):
        granted.append(f"implementation through an override row in {OVERRIDE_REGISTER.as_posix()}")
    print(f"gate state signed: {GATE_STATE.relative_to(ROOT)}; approval_state {signed.get('approval_state')}; "
          f"grants {', '.join(granted) or 'nothing'}")
    return codex_config.refresh_if_present()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Provider-neutral governance gatekeeper")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    sub.add_parser("verify-consistency")
    sub.add_parser("init-operator-key", help="operator: create the signing key outside the project")
    sub.add_parser("sign", help="operator: sign the reviewed gate state and override register")
    ap = sub.add_parser("approve-plan", help="operator: approve a Human Gate task's written plan")
    ap.add_argument("task_id")
    ap.add_argument("plan")
    ag = sub.add_parser("approve-gate", help="operator: sign a gate decision, and the authority it grants")
    ag.add_argument("task_id")
    ag.add_argument("decision_record")
    ag.add_argument("--authorize", default="", help="comma-separated authorities to grant, e.g. implementation")
    chk = sub.add_parser("check-action")
    chk.add_argument("--action", required=True)
    chk.add_argument("--path", default="")
    args = parser.parse_args(argv)

    if args.cmd == "status":
        return status()
    if args.cmd == "verify-consistency":
        return verify_consistency()
    if args.cmd == "init-operator-key":
        return init_operator_key()
    if args.cmd == "sign":
        return sign()
    if args.cmd == "approve-plan":
        return approve_plan(args.task_id, args.plan)
    if args.cmd == "approve-gate":
        return approve_gate(args.task_id, args.decision_record, args.authorize)
    if args.cmd == "check-action":
        ok, msg = check_action(args.action, args.path)
        print(("ALLOW: " if ok else "DENY: ") + msg)
        return 0 if ok else 2
    return 2


if __name__ == "__main__":
    # Survive a console that is not UTF-8, e.g. cp1252 on Windows (AI-1151).
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import safe_console
    safe_console.make_console_safe()
    sys.exit(main())

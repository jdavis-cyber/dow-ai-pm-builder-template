#!/usr/bin/env python3
"""Instantiate a new governed project workspace from this template.

Cross-platform (macOS / Linux / Windows), stdlib only.

Usage:
    python3 automation/init_project.py <project-name> [target-parent-dir]

Creates <target-parent-dir>/<project-name> (default parent: the template's
parent directory) as a SELF-CONTAINED project: fresh git repo, factory
scaffolding copied in, blank spec/task board instantiated from their
templates, agent runtime bundle materialized, and template provenance
recorded. The template repo itself is never modified.

The resulting folder is the deliverable: application source (typically src/,
services/, packages/, database/, and infrastructure/), compliance evidence
(.governance/), decisions, verification evidence, and engineering artifacts
(docs/) are captured there as the factory runs, and the whole repo can be
handed to the customer for accreditation review and deployment.
"""

import argparse
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

TEMPLATE_ROOT = Path(__file__).resolve().parent.parent

SCAFFOLD_DIRS = ["directives", "subagents", "automation", ".agent", "memory", ".governance"]
SCAFFOLD_FILES = ["CLAUDE.md", "CODEX.md", "GEMINI.md", "PROJECT.md", "KICKOFF.md", "SECURITY.md", "factory.config.example.json", "LICENSE",
                  "THIRD_PARTY_LICENSES.md", ".gitignore"]
ORCHESTRATION_FILES = [
    "system-spec-template.md",
    "task-board-template.md",
    "task-schema.md",
    "sprint-zero-playbook.md",
    "OPERATING.md",
    "escalation-template.md",
    "circuit-breaker-alert.md",
]
WORK_SCAFFOLD = [
    "src",
    "services",
    "packages",
    "database",
    "infrastructure",
    "execution",
    "docs/product",
    "docs/architecture",
    "docs/decisions",
    "docs/handoff",
    "docs/verification",
    ".governance/security-compliance",
    ".governance/Phase_Gates",
    ".governance/Cross_Cutting/Evidence_Index",
    "requirements",
]


def git(args: list[str], cwd: Path) -> str:
    result = subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed in {cwd}:\n{result.stderr.strip()}")
    return result.stdout.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Instantiate a fresh governed project")
    parser.add_argument("project_name")
    parser.add_argument("parent", nargs="?", type=Path, default=TEMPLATE_ROOT.parent)
    parser.add_argument("--smoke-fixture", action="store_true",
                        help="initialize a disposable validation project without operator records")
    parser.add_argument("--allow-untracked", action="store_true",
                        help="copy every file when the template is not its own git checkout, private ones included")
    args = parser.parse_args()
    project_name = args.project_name
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", project_name):
        raise SystemExit(f"ERROR: project name must be lowercase kebab-case (got: {project_name})")

    parent_dir = args.parent.resolve()
    target = parent_dir / project_name
    if target.exists():
        raise SystemExit(f"ERROR: {target} already exists — refusing to overwrite.")

    # Only what the template tracks is copied: a checkout can also hold keys, notes and filled forms.
    listed = subprocess.run(["git", "ls-files", "-z"], cwd=TEMPLATE_ROOT, capture_output=True, text=True, check=False)
    tracked = {TEMPLATE_ROOT / f for f in listed.stdout.split("\0") if f}
    if not tracked and not args.allow_untracked:
        raise SystemExit("ERROR: the template is not a git checkout, so private files in it can't be told apart. "
                         "Clone it with git, or check the folder and add --allow-untracked.")

    print(f"▶ Instantiating project '{project_name}' from template...")
    target.mkdir(parents=True)

    # ── Factory scaffolding (copied verbatim) ──────────────────────────────
    def skip(folder: str, names: list[str]) -> set[str]:
        """Names not to copy: caches, approvals and anything git doesn't track."""
        dropped = {"__pycache__", "plan-approvals", "gate-decisions"}.intersection(names)
        return dropped | {n for n in names if tracked and (Path(folder) / n).is_file()
                          and Path(folder) / n not in tracked}

    for d in SCAFFOLD_DIRS:
        if args.smoke_fixture and d in {".governance", "memory"}:
            continue
        # Approvals belong to the project they were given in, never to a copy of it.
        shutil.copytree(TEMPLATE_ROOT / d, target / d, ignore=skip)
    for f in SCAFFOLD_FILES:
        shutil.copyfile(TEMPLATE_ROOT / f, target / f)

    # Recorded digests cover exact bytes, so git must never convert line endings.
    (target / ".gitattributes").write_text("* -text\n", encoding="utf-8")

    # Preserve provider parity in generated projects as well as the template.
    # All providers need to know how the operator starts a governed Codex session.
    codex_guidance = (TEMPLATE_ROOT / "automation/templates/codex-project.md").read_text(encoding="utf-8")
    for provider in ("CLAUDE.md", "CODEX.md", "GEMINI.md"):
        context = target / provider
        context.write_text(context.read_text(encoding="utf-8") + "\n" + codex_guidance, encoding="utf-8")
    (target / "AGENTS.md").write_text((target / "CODEX.md").read_text(encoding="utf-8"), encoding="utf-8")

    # ── Orchestration: blank spec + task board from their templates ────────
    orch = target / "orchestration"
    orch.mkdir()
    shutil.copyfile(TEMPLATE_ROOT / "orchestration" / "system-spec-template.md", orch / "system_spec.md")
    shutil.copyfile(TEMPLATE_ROOT / "orchestration" / "task-board-template.md", orch / "tasks.md")
    for f in ORCHESTRATION_FILES:
        shutil.copyfile(TEMPLATE_ROOT / "orchestration" / f, orch / f)

    # ── Empty work-product scaffold (filled by the factory as it runs) ─────
    for d in WORK_SCAFFOLD:
        (target / d).mkdir(parents=True, exist_ok=True)
        (target / d / ".gitkeep").touch()

    # ── Authority store + override register start fail-closed ──────────────
    # Never from this checkout's own records: a copy would arrive already approved.
    import gatekeeper
    (target / ".governance/story-tracking.md").write_text(
        "# Story tracking\n\nWhile this file exists, the factory checks target milestones, story points and story\n"
        "acceptance. See `orchestration/OPERATING.md`.\n", encoding="utf-8")
    (target / ".governance/gate_state.json").write_text(
        json.dumps(gatekeeper.initial_state(), indent=2) + "\n", encoding="utf-8")
    shutil.copyfile(TEMPLATE_ROOT / "automation/templates/override-register.md",
                    target / gatekeeper.OVERRIDE_REGISTER)
    shutil.copyfile(
        TEMPLATE_ROOT / "docs" / "architecture" / "adr-template.md",
        target / "docs" / "architecture" / "adr-template.md",
    )
    for rel in [
        "docs/decisions/ADR-000-template.md",
        "docs/handoff/documentation-map.md",
        "docs/handoff/project-continuation-guide.md",
        "docs/handoff/project-instantiation-checklist.md",
        "docs/handoff/repo-controls-checklist.md",
        "docs/product/project-classification-inputs.md",
        "docs/templates/artifact-status-block.md",
        "docs/verification/evidence-index.md",
    ]:
        src = TEMPLATE_ROOT / rel
        if args.smoke_fixture and rel == "docs/verification/evidence-index.md":
            src = TEMPLATE_ROOT / "directives/templates/evidence-index.md"
        dst = target / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)

    project_md = target / "PROJECT.md"
    project_md.write_text(project_md.read_text(encoding="utf-8").replace(
        "# DoW AI PM Builder Template\n\n**Status**: Template / Scaffold",
        f"# {project_name}\n\n**Status**: Draft / Not Approved\n"
        "**Built with**: DoW AI PM Builder Template (see `TEMPLATE_PROVENANCE.md`)", 1).replace(
        "This repo is the authoritative template package. Each generated project contains",
        "This repo is one generated project. It contains", 1), encoding="utf-8")

    # ── Project memory starts blank ─────────────────────────────────────────
    (target / "memory").mkdir(exist_ok=True)
    (target / "memory" / "MEMORY.md").write_text(
        f"# Project Memory — {project_name}\n\n"
        "Daily logs and agent continuity notes accumulate here.\n", encoding="utf-8"
    )

    # ── Provenance: which factory version built this project ───────────────
    try:
        template_version = git(["describe", "--tags", "--always"], TEMPLATE_ROOT)
        template_commit = git(["rev-parse", "HEAD"], TEMPLATE_ROOT)
    except SystemExit:
        template_version = template_commit = "unknown"
    instantiated = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (target / "TEMPLATE_PROVENANCE.md").write_text(
        "# Template Provenance\n\n"
        "This project workspace was instantiated from the DoW AI PM Builder Template.\n\n"
        "| Field | Value |\n|---|---|\n"
        f"| Template version | {template_version} |\n"
        f"| Template commit | {template_commit} |\n"
        f"| Instantiated | {instantiated} |\n"
        f"| Project name | {project_name} |\n"
        f"| Project ID | {secrets.token_hex(16)} |\n"  # approvals are signed for this project only
        "| Validation status | Draft / Not Approved |\n\n"
        "The factory process that governs this project (agent roster, directives,\n"
        "phase gates) is pinned to the version above. For accreditation review of the\n"
        "development process itself, refer to that template version.\n", encoding="utf-8"
    )

    # ── Fresh project README ────────────────────────────────────────────────
    (target / "README.md").write_text(
        f"# {project_name}\n\n"
        "A governed software project instantiated from the DoW AI PM Builder Template\n"
        "(see `TEMPLATE_PROVENANCE.md`).\n\n"
        "## Layout\n\n"
        "| Path | Contents |\n|---|---|\n"
        "| `src/`, `services/`, `packages/` | Conventional application source locations; use the structure your stack needs |\n"
        "| `database/`, `infrastructure/` | Data and deployment/runtime infrastructure artifacts |\n"
        "| `execution/` | Optional/legacy implementation workspace; still gate-protected |\n"
        "| `.governance/` | Compliance evidence: phase gates, risk registers, override register |\n"
        "| `docs/decisions/` | ADRs and governance decision records |\n"
        "| `docs/handoff/` | Continuation and reviewer navigation package |\n"
        "| `docs/verification/` | Append-only verification and evidence records |\n"
        "| `docs/product/`, `docs/architecture/` | PRD, user stories, architecture, schemas, and related artifacts |\n"
        "| `requirements/` | Customer-furnished requirements inputs |\n"
        "| `orchestration/` | System spec (single source of truth) and task board |\n"
        "| `directives/`, `.agent/`, `subagents/` | The pinned factory process governing this build |\n\n"
        "## Getting started\n\n"
        "The workspace already exists, so skip the instantiation steps in `KICKOFF.md`.\n\n"
        "1. Once, create your signing key: `python3 automation/gatekeeper.py init-operator-key`. On a second\n"
        "   computer, copy it instead (see `orchestration/OPERATING.md`).\n"
        "2. Open this directory in your AI coding agent — **Claude Code, Codex, or\n"
        "   Gemini CLI all work**; the matching coordination file (`CLAUDE.md`,\n"
        "   `CODEX.md`, `GEMINI.md`) carries the same governance protocol, so you can\n"
        "   switch providers mid-project without losing process state.\n"
        '3. Instruct: **"This project is already instantiated. Begin Sprint Zero."** The interviews collect\n'
        "   the mission, objectives, inputs, constraints and authority boundaries.\n\n"
        "## Working day to day\n\n"
        "`orchestration/OPERATING.md` has the full loop. In short:\n\n"
        "1. `python3 automation/run_factory.py` prints the next task. Your agent does it.\n"
        "2. Review the work and commit it.\n"
        "3. Run it again. It checks the finished task, records the result and prints the next one.\n"
        "4. At a gate it stops for you. `python3 automation/gatekeeper.py approve-gate` signs your decision\n"
        "   and the authority it grants. Source writes stay blocked until Gate 1 grants `implementation`.\n\n"
        "## Delivery\n\n"
        "This entire repository is the deliverable: deployable source plus the\n"
        "complete evidence package needed for security accreditation review.\n", encoding="utf-8"
    )

    # Native Codex permission boundaries exist before the first agent session.
    result = subprocess.run(
        [sys.executable, str(target / "automation/codex_config.py"), "codex-config"],
        cwd=target, capture_output=True, text=True,
    )
    if result.returncode:
        raise SystemExit((result.stdout + result.stderr).strip())

    # ── Fresh git history ───────────────────────────────────────────────────
    git(["init", "-q"], target)
    git(["add", "-A"], target)
    git(["commit", "-q", "-m",
         f"chore: instantiate {project_name} from DoW AI PM Builder Template {template_version}"], target)

    # ── Materialize the runtime agent bundle ───────────────────────────────
    subprocess.run(
        [sys.executable, str(target / "automation" / "install_subagents.py"),
         str(target / "subagents" / "install-config.json"),
         str(target / ".codex" / "agents")],
        check=True, capture_output=True,
    )

    print(f"✔ Project created: {target}")
    print(f"✔ Template provenance: {template_version} ({template_commit})")
    print("✔ Fresh git repo with initial commit; agent bundle materialized")
    print()
    print(f"Next: open {target} in your AI coding agent (Claude Code, Codex, or Gemini)")
    print('  and instruct: "This project is already instantiated. Begin Sprint Zero."')
    print("  Codex: review CODEX.md and trust .codex/config.toml; source starts read-only.")


if __name__ == "__main__":
    # Survive a console that is not UTF-8, e.g. cp1252 on Windows (AI-1151).
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.dont_write_bytecode = True  # leave no __pycache__ behind in the project
    sys.pycache_prefix = os.devnull  # never run cached bytecode; see gatekeeper.py
    import safe_console
    safe_console.make_console_safe()
    main()

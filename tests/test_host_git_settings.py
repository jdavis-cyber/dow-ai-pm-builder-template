"""KGS-1409: the suite gives the same result whatever git settings the computer has."""
import os
from pathlib import Path
import site
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
COMMITS = "tests/test_commit_audit.py::AdapterCommitAuditTests::test_committed_protected_source_is_flagged"


@pytest.mark.parametrize("source", ["HOME", "XDG_CONFIG_HOME", "GIT_CONFIG_GLOBAL"])
def test_a_computer_that_cannot_sign_commits_still_passes(tmp_path, source):
    settings = tmp_path / {"HOME": ".gitconfig", "XDG_CONFIG_HOME": "git/config", "GIT_CONFIG_GLOBAL": "any"}[source]
    settings.parent.mkdir(exist_ok=True)
    settings.write_text("[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = no-such-signing-program\n", encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "XDG_CONFIG_HOME"}
    env["HOME"] = str(tmp_path)
    env["PYTHONUSERBASE"] = site.getuserbase()  # pytest may be installed under the real home
    env[source] = str(settings if source == "GIT_CONFIG_GLOBAL" else tmp_path)
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", COMMITS],
                         cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    assert run.returncode == 0, run.stdout + run.stderr

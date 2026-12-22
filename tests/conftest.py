"""Run every test with a throwaway home folder, not the user's own git settings.

HOME is what matters: adapters get a minimal environment that drops GIT_*
variables but keeps HOME, so git inside them reads the .gitconfig found there. Machine-wide git
settings still apply unless that file overrides them, as it does for signing.
"""
import os
from pathlib import Path
import tempfile

_home = tempfile.TemporaryDirectory(prefix="dow-test-home-")  # removed when the test run exits
(Path(_home.name) / ".gitconfig").write_text(
    "[user]\n\tname = Test fixture\n\temail = fixture@example.invalid\n"
    "[commit]\n\tgpgsign = false\n"
    "[core]\n\tautocrlf = false\n",  # recorded digests need byte-identical files on Windows
    encoding="utf-8")
for _name in [n for n in os.environ if n.upper().startswith("GIT_") or n.upper() == "XDG_CONFIG_HOME"]:
    del os.environ[_name]
os.environ["HOME"] = _home.name

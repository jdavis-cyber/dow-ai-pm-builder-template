"""Read control files directly, so nothing git can be told to ignore is missed.

``git status`` skips ignored files, honours .git/info/exclude and trusts index
flags such as skip-worktree. An agent can set all three. These snapshots hash
the files themselves before and after a run.
"""

from __future__ import annotations

import hashlib
import os
import subprocess
from pathlib import Path

GIT_CONTROLS = ("config", "config.worktree", "info", "hooks")
# What git needs from the operator's environment. Credentials stay out of it.
GIT_ENV = ("PATH", "HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "TMPDIR", "SYSTEMROOT", "SYSTEMDRIVE",
           "COMSPEC", "PATHEXT", "WINDIR", "TEMP", "TMP", "USERPROFILE", "APPDATA", "LOCALAPPDATA",
           "GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM")


def git(root: Path, *args: str, stdin: bytes | None = None) -> subprocess.CompletedProcess:
    """Run git without the hooks, file-system monitor or environment a run could abuse."""
    env = {k: v for k, v in os.environ.items() if k.upper() in GIT_ENV}
    return subprocess.run(["git", "-c", "core.fsmonitor=false", "-c", f"core.hooksPath={os.devnull}", *args],
                          capture_output=True, cwd=root, env=env, input=stdin)


def _digest(path: Path) -> str | None:
    """A file's content hash, a symlink's target, or None when unreadable."""
    try:
        if path.is_symlink():
            return "link:" + os.readlink(path)
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def _files(path: Path):
    """Every file at or under the path, without following symlinks."""
    if path.is_symlink() or path.is_file():
        yield path
    elif path.is_dir():
        for folder, folders, names in os.walk(path):
            # Factory entry points never read __pycache__, and an agent that only
            # runs a validator can create one.
            folders[:] = [f for f in folders if f != "__pycache__"]
            yield from (Path(folder) / n for n in names)
            yield from (Path(folder) / f for f in folders if (Path(folder) / f).is_symlink())


def snapshot(root: Path, prefixes) -> dict[str, str | None]:
    """Digest of every file under the given project paths, ignored or not."""
    return {f.relative_to(root).as_posix(): _digest(f) for p in prefixes for f in _files(root / p.rstrip("/"))}


def git_controls(root: Path) -> dict[str, str | None] | None:
    """Git settings, hooks and excludes, plus tracked files git was told to stop watching."""
    found: dict[str, str | None] = {}
    for name in GIT_CONTROLS:
        shown = git(root, "rev-parse", "--git-path", name)
        if shown.returncode != 0:
            return None
        path = root / shown.stdout.decode("utf-8", "surrogateescape").strip()
        found.update({f"git:{name}:{f.relative_to(path).as_posix()}": _digest(f) for f in _files(path)})
    listed = git(root, "ls-files", "-v", "-z")
    if listed.returncode != 0:
        return None
    for entry in listed.stdout.decode("utf-8", "surrogateescape").split("\0"):
        if entry[:1] == "S" or entry[:1].islower():
            found[f"hidden from git status: {entry[2:]}"] = entry[0]
    return found


def changed(before: dict, after: dict) -> set[str]:
    """Names added, removed or changed between two snapshots."""
    return {name for name in set(before) | set(after) if before.get(name, "absent") != after.get(name, "absent")}

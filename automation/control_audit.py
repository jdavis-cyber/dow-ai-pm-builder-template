"""Read control files directly, so nothing git can be told to ignore is missed.

``git status`` skips ignored files, honours .git/info/exclude and trusts index
flags such as skip-worktree. An agent can set all three. These snapshots hash
the files themselves before and after a run.
"""

from __future__ import annotations

import hashlib
import itertools
import os
import re
import secrets
import stat
import subprocess
from pathlib import Path

GIT_CONTROLS = ("config.worktree", "info", "hooks")
# What git needs from the operator's environment. Credentials stay out of it.
GIT_ENV = ("PATH", "HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "TMPDIR", "SYSTEMROOT", "SYSTEMDRIVE",
           "COMSPEC", "PATHEXT", "WINDIR", "TEMP", "TMP", "USERPROFILE", "APPDATA", "LOCALAPPDATA",
           "GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM")


# Factory entry points never read __pycache__, and an agent that only runs a
# validator can create one. Finder writes .DS_Store into any folder it shows.
HARMLESS = {"__pycache__", ".DS_Store"}
# Where package managers unpack what they install.
INSTALLED = {"node_modules", "site-packages"}
# Settings that make reading the repository run a command, or read a different one.
RUNS_OR_HIDES = tuple("git:config " + name for name in (
    "is a link", "filter.", "include", "core.attributesfile", "core.excludesfile", "core.worktree", "trace2."))
GIT_TIMEOUT = 60  # seconds; a planted pipe in place of a file git reads would otherwise hang it
_unusable: set[Path] = set()  # projects where git hung or its own files can't be read; not tried again


def git(root: Path, *args: str, stdin: bytes | None = None) -> subprocess.CompletedProcess:
    """Run git without the hooks, file-system monitor, network or environment a run could abuse."""
    return _run(root, ["-c", "core.fsmonitor=false", "-c", f"core.hooksPath={os.devnull}",
                      "-c", "log.showSignature=false", *args], stdin)


def _run(root: Path, args: list[str], stdin: bytes | None = None) -> subprocess.CompletedProcess:
    """Run git with a small environment and no way to fetch; a hang is a failure."""
    if root in _unusable:
        return subprocess.CompletedProcess(args, 124, b"", b"git is not usable here")
    env = {k: v for k, v in os.environ.items() if k.upper() in GIT_ENV}
    # A repository can name a command as the remote that supplies missing objects.
    env.update(GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="none")
    try:
        return subprocess.run(["git", *args], capture_output=True, cwd=root, env=env, input=stdin, timeout=GIT_TIMEOUT)
    except subprocess.TimeoutExpired:
        _unusable.add(root)
        return subprocess.CompletedProcess(args, 124, b"", b"git timed out")


def displace(path: Path) -> None:
    """Move aside whatever sits where a record belongs, keeping it for review."""
    for n in itertools.count(1):
        aside = path.with_name(f"{path.name}.displaced-{n}")
        if not os.path.lexists(aside):
            os.rename(path, aside)
            return


def put(root: Path, path: Path, raw: bytes) -> None:
    """Write a file inside the project without following a link or touching what one points to."""
    folder = root
    for part in path.parent.relative_to(root).parts:
        folder = folder / part
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
            displace(folder)
        folder.mkdir(exist_ok=True)
    if path.is_symlink() or (path.exists() and not path.is_file()):
        displace(path)
    temporary = path.with_name(f".{path.name}.{secrets.token_hex(8)}.tmp")
    with open(temporary, "xb") as handle:
        handle.write(raw)
    os.replace(temporary, path)


def read_regular(path: Path) -> bytes:
    """A regular file's bytes. Anything else, such as a pipe that would never end, is an OSError."""
    if not stat.S_ISREG(os.stat(path).st_mode):
        raise OSError(f"{path} is not a regular file")
    return path.read_bytes()


def _digest(path: Path) -> str | None:
    """A file's content hash, a symlink's target, or None when unreadable."""
    try:
        if path.is_symlink():
            return "link:" + os.readlink(path)
        return hashlib.sha256(read_regular(path)).hexdigest()
    except OSError:
        return None


def _files(path: Path):
    """Every file at or under the path, without following symlinks."""
    if path.name in HARMLESS and not path.is_symlink():
        return
    if path.is_symlink() or not path.is_dir():
        if path.is_symlink() or path.exists():
            yield path
    else:
        for folder, folders, names in os.walk(path):
            folders[:] = [f for f in folders if f not in HARMLESS]
            yield from (Path(folder) / n for n in names if n not in HARMLESS)
            yield from (Path(folder) / f for f in folders if (Path(folder) / f).is_symlink())


def current(root: Path, path: str) -> str | None:
    """One file as ``snapshot`` would list it, or "absent"."""
    return _digest(root / path) if os.path.lexists(root / path) else "absent"


def snapshot(root: Path, prefixes) -> dict[str, str | None]:
    """Digest of every file under the given project paths, ignored or not."""
    return {f.relative_to(root).as_posix(): _digest(f) for p in prefixes for f in _files(root / p.rstrip("/"))}


def ignored(root: Path) -> list[str]:
    """Untracked paths git ignores; a wholly ignored folder is one entry."""
    listed = git(root, "ls-files", "-o", "-i", "--exclude-standard", "--directory", "-z")
    return [p for p in listed.stdout.decode("utf-8", "surrogateescape").split("\0") if p]


def named(root: Path, folder: str, names: set[str]) -> list[str]:
    """Files and folders with one of these names anywhere under a folder, apart from installed packages.

    Packages bring their own copies, which no agent working on the project is steered by.
    """
    found = []
    for at, folders, files in os.walk(root / folder):
        found += [(Path(at) / n).relative_to(root).as_posix() for n in (*folders, *files) if n.casefold() in names]
        folders[:] = [f for f in folders if f not in INSTALLED and f.casefold() not in names]
    return found


def _settings(root: Path) -> dict[str, str] | None:
    """Every git setting in effect: this repository's one by one, the rest as one entry.

    One by one, a push that records an upstream branch can't be mistaken for
    undoing another change. The operator's own settings stay out of the record,
    except the names of those that could run a command.
    """
    located = _run(root, ["rev-parse", "--git-path", "config"])
    path = root / located.stdout.decode("utf-8", "surrogateescape").strip()
    if located.returncode != 0 or _digest(path) is None:
        _unusable.add(root)
        return None
    listed = _run(root, ["config", "--list", "--show-origin", "--includes", "-z"])
    if listed.returncode != 0:
        return None
    fields = listed.stdout.decode("utf-8", "surrogateescape").split("\0")
    values: dict[str, list[str]] = {}
    if path.is_symlink():
        values["git:config is a link"] = [os.readlink(path)]
    for origin, setting in zip(fields[::2], fields[1::2]):
        key, _, value = setting.partition("\n")
        ours = origin.startswith("file:") and (root / origin[5:]).resolve() == path.resolve()
        # A setting's name can hold an address with a password in it.
        name = "git:config " + re.sub(r"//[^/@]*@", "//***@", key)
        if not ours and not name.startswith(RUNS_OR_HIDES):
            name = "git:config outside this repository"
        values.setdefault(name, []).append(value if ours else origin + "\0" + setting)
    return {name: hashlib.sha256("\0".join(v).encode("utf-8", "surrogateescape")).hexdigest() for name, v in values.items()}


def git_controls(root: Path) -> dict[str, str | None] | None:
    """What decides how git behaves here, read without running anything it configures.

    Settings, hooks and excludes, tracked files git was told to stop watching,
    and repositories nested in this one, which bring settings of their own.
    """
    found: dict[str, str | None] = {}
    for name in GIT_CONTROLS:
        # Not through git(): its hooksPath override would hide the real hooks folder.
        shown = _run(root, ["rev-parse", "--git-path", name])
        if shown.returncode != 0:
            return None
        path = root / shown.stdout.decode("utf-8", "surrogateescape").strip()
        found.update({f"git:{name}:{f.relative_to(path).as_posix()}": _digest(f) for f in _files(path)})
    found.pop("git:info:refs", None)  # a list git gc writes for old web servers
    if None in found.values():
        _unusable.add(root)  # git would wait on the same file
        return None
    settings = _settings(root)
    if settings is None:
        return None
    found.update(settings)
    listed = git(root, "ls-files", "-v", "-z")
    if listed.returncode != 0:
        return None
    for entry in listed.stdout.decode("utf-8", "surrogateescape").split("\0"):
        if entry[:1] == "S" or entry[:1].islower():
            found[f"hidden from git status: {entry[2:]}"] = entry[0]
    staged, untracked = git(root, "ls-files", "-s", "-z"), git(root, "ls-files", "-o", "--exclude-standard", "-z")
    if staged.returncode != 0 or untracked.returncode != 0:
        return None
    nested = [e.split("\t", 1)[1] for e in staged.stdout.decode("utf-8", "surrogateescape").split("\0")
              if e.startswith("160000 ")]
    nested += [e.rstrip("/") for e in untracked.stdout.decode("utf-8", "surrogateescape").split("\0") if e.endswith("/")]
    found.update({f"nested repository: {name}": "" for name in nested})
    return found


def changed(before: dict, after: dict) -> set[str]:
    """Names added, removed or changed between two snapshots."""
    return {name for name in set(before) | set(after) if before.get(name, "absent") != after.get(name, "absent")}

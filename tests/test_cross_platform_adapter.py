"""AI-1151: adapter process handling and environment work on Windows too (NSR-01).

The Windows branches are exercised here by patching the platform check and the
process calls; the Windows and macOS CI jobs run the real thing.
"""
import hashlib
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "automation"))

import governed_factory as gf  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portable import portable_command  # noqa: E402

WINDOWS_NAMES = ("SYSTEMROOT", "COMSPEC", "PATHEXT", "WINDIR", "TEMP", "TMP",
                 "USERPROFILE", "APPDATA", "LOCALAPPDATA")


class ProcessGroupTests(unittest.TestCase):
    def test_windows_returns_to_python_during_a_long_adapter_wait(self):
        # On Windows the pipe-reader thread join can block signal handling
        # for the entire adapter timeout. A short join gives control back.
        proc = mock.Mock(returncode=0)
        read_fd, write_fd = os.pipe()
        self.addCleanup(os.close, read_fd)
        proc.stdin = os.fdopen(write_fd, "wb")
        self.addCleanup(proc.stdin.close)
        proc.communicate.side_effect = [subprocess.TimeoutExpired("adapter", 0.25), ("done", "")]
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.object(gf, "_start_adapter", return_value=(proc, None)), \
                mock.patch.object(gf, "kill_adapter_tree") as kill:
            self.assertEqual(gf._run_adapter("cmd", "prompt", {}, 30), (0, "done", "", False))
        first, second = proc.communicate.call_args_list
        self.assertIsNone(proc.stdin)
        self.assertEqual(os.read(read_fd, 100), b"prompt")
        self.assertEqual(first.args, ())
        self.assertLessEqual(first.kwargs["timeout"], 1)
        self.assertEqual(second.args, ())
        kill.assert_not_called()

    def test_large_prompt_and_adapter_output_can_cross_at_the_same_time(self):
        # The peer fills stdout before it reads stdin. Neither full pipe
        # should prevent the other one from making progress.
        prompt = "synthetic input\n" * 12000
        script = ("import hashlib, sys; print('X' * 200000, flush=True); "
                  "print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest())")
        code, out, err, timed_out = gf._run_adapter(
            portable_command(sys.executable, "-c", script), prompt, gf.adapter_environment(), 15)
        self.assertFalse(timed_out)
        self.assertEqual(code, 0, err)
        data = prompt.replace("\n", os.linesep).encode("utf-8")
        self.assertEqual(out.splitlines(), ["X" * 200000, hashlib.sha256(data).hexdigest()])

    def test_windows_starts_the_adapter_in_a_new_process_group(self):
        with mock.patch.object(gf, "_on_windows", return_value=True):
            kwargs = gf.adapter_popen_options()
        self.assertEqual(kwargs, {"creationflags": gf.CREATE_NEW_PROCESS_GROUP})
        self.assertEqual(gf.CREATE_NEW_PROCESS_GROUP, 0x00000200)

    def test_posix_starts_the_adapter_in_a_new_session(self):
        with mock.patch.object(gf, "_on_windows", return_value=False):
            self.assertEqual(gf.adapter_popen_options(), {"start_new_session": True})

    def test_windows_kills_the_whole_tree_with_taskkill(self):
        proc = mock.Mock(pid=4242)
        proc.poll.return_value = None
        done = subprocess.CompletedProcess([], 0)
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.object(gf.subprocess, "run", return_value=done) as run, \
                mock.patch.object(gf.os, "killpg", create=True) as killpg:
            gf.kill_adapter_tree(proc)
        run.assert_called_once_with(["taskkill", "/T", "/F", "/PID", "4242"], capture_output=True)
        killpg.assert_not_called()
        proc.kill.assert_not_called()

    def test_windows_falls_back_to_kill_when_taskkill_fails(self):
        proc = mock.Mock(pid=4242)
        proc.poll.return_value = None
        failed = subprocess.CompletedProcess([], 128)
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.object(gf.subprocess, "run", return_value=failed):
            gf.kill_adapter_tree(proc)
        proc.kill.assert_called_once_with()

    def test_windows_taskkill_missing_falls_back_to_kill(self):
        proc = mock.Mock(pid=4242)
        proc.poll.return_value = None
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.object(gf.subprocess, "run", side_effect=OSError("no taskkill")):
            gf.kill_adapter_tree(proc)
        proc.kill.assert_called_once_with()

    def test_posix_kills_the_process_group(self):
        proc = mock.Mock(pid=4242)
        # Windows has no SIGKILL; supply it so the POSIX branch runs on every CI platform.
        with mock.patch.object(gf, "_on_windows", return_value=False), \
                mock.patch.object(gf.signal, "SIGKILL", getattr(signal, "SIGKILL", 9), create=True), \
                mock.patch.object(gf.os, "killpg", create=True) as killpg:
            gf.kill_adapter_tree(proc)
        killpg.assert_called_once_with(4242, getattr(signal, "SIGKILL", 9))
        proc.kill.assert_not_called()

    def test_exit_status_is_not_read_as_a_signal_on_windows(self):
        with mock.patch.object(gf, "_on_windows", return_value=True):
            self.assertEqual(gf.adapter_signal(137), 0)
            self.assertEqual(gf.adapter_signal(1), 0)
        with mock.patch.object(gf, "_on_windows", return_value=False):
            self.assertEqual(gf.adapter_signal(137), 9)
            self.assertEqual(gf.adapter_signal(-15), 15)

    def test_real_timeout_kills_the_adapter_tree(self):
        # Runs on every CI platform: the adapter starts a child and both are stopped.
        # One line: cmd.exe ends a command line at a newline.
        script = ("import subprocess, sys, time; "
                  "subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']); "
                  "time.sleep(60)")
        code, _out, _err, timed_out = gf._run_adapter(portable_command(sys.executable, "-c", script),
                                                      "", gf.adapter_environment(), 2)
        self.assertTrue(timed_out)
        self.assertEqual(code, gf.ADAPTER_TIMEOUT_EXIT)


def _process_alive(pid: int) -> bool:
    if os.name == "nt":
        return gf._windows_process(pid)[0]
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


class DescendantOutlivesShellTests(unittest.TestCase):
    """The adapter's shell exits first and leaves a child holding stdout/stderr.

    A timeout must still end promptly and be recorded on every OS (review 4410498454).
    """

    CHILD_SECONDS = 20

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ai1151-drain-"))
        self.pid_file = self.tmp / "child.pid"
        launcher = self.tmp / "launcher.py"
        launcher.write_text(
            "import subprocess, sys\n"
            f"child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep({self.CHILD_SECONDS})'],\n"
            "                         stdout=sys.stdout, stderr=sys.stderr)\n"
            f"open({str(self.pid_file)!r}, 'w', encoding='utf-8').write(str(child.pid))\n"
            "print('adapter started', flush=True)\n",
            encoding="utf-8")
        self.command = portable_command(sys.executable, str(launcher))

    def tearDown(self):
        try:
            pid = int(self.pid_file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pid = None
        if pid and _process_alive(pid):
            try:
                os.kill(pid, signal.SIGTERM)
            except OSError:
                pass
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _child_pid(self) -> int:
        return int(self.pid_file.read_text(encoding="utf-8"))

    def test_timeout_stops_a_child_that_outlives_the_shell(self):
        started = time.monotonic()
        code, out, _err, timed_out = gf._run_adapter(self.command, "", gf.adapter_environment(), 1)
        elapsed = time.monotonic() - started
        self.assertTrue(timed_out)
        self.assertEqual(code, gf.ADAPTER_TIMEOUT_EXIT)
        self.assertLess(elapsed, self.CHILD_SECONDS / 2)
        self.assertIn("adapter started", out)
        # POSIX: the process-group kill; Windows: the job object, since taskkill
        # can't walk the tree from a shell that has already exited.
        pid = self._child_pid()
        deadline = time.monotonic() + 5
        while _process_alive(pid) and time.monotonic() < deadline:
            time.sleep(0.1)
        self.assertFalse(_process_alive(pid), "the adapter's child survived the timeout")

    def test_drain_is_bounded_when_the_child_survives_the_kill(self):
        # Models taskkill failing and no job object (or a child that left the
        # process group): nothing stops the child, so only the bounded drain helps.
        with mock.patch.object(gf, "kill_adapter_tree"), \
                mock.patch.object(gf, "ADAPTER_DRAIN_TIMEOUT", 1.0):
            started = time.monotonic()
            code, out, err, timed_out = gf._run_adapter(self.command, "", gf.adapter_environment(), 1)
            elapsed = time.monotonic() - started
        self.assertTrue(timed_out)
        self.assertEqual(code, gf.ADAPTER_TIMEOUT_EXIT)
        self.assertLess(elapsed, self.CHILD_SECONDS / 2)
        self.assertIn("stopped waiting for adapter output", err)
        if os.name != "nt":
            # POSIX communicate() returns what it read before the drain ran out.
            self.assertIn("adapter started", out)


class WindowsJobTests(unittest.TestCase):
    def test_taskkill_also_runs_after_the_job_terminates(self):
        # Review 4411207906: the job and taskkill don't depend on each other.
        proc = mock.Mock(pid=4242)
        proc.poll.return_value = None
        job = mock.Mock()
        job.terminate.return_value = True
        gone = subprocess.CompletedProcess([], 128)  # the job already ended the shell
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.object(gf.subprocess, "run", return_value=gone) as run:
            gf.kill_adapter_tree(proc, job)
        job.terminate.assert_called_once_with()
        run.assert_called_once_with(["taskkill", "/T", "/F", "/PID", "4242"], capture_output=True)
        proc.kill.assert_not_called()

    def test_taskkill_still_runs_when_the_job_cannot_terminate(self):
        proc = mock.Mock(pid=4242)
        proc.poll.return_value = None
        job = mock.Mock()
        job.terminate.return_value = False
        done = subprocess.CompletedProcess([], 0)
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.object(gf.subprocess, "run", return_value=done) as run:
            gf.kill_adapter_tree(proc, job)
        run.assert_called_once_with(["taskkill", "/T", "/F", "/PID", "4242"], capture_output=True)

    def _fake_kernel32(self):
        kernel32 = mock.Mock()
        kernel32.CreateJobObjectW.return_value = 11
        kernel32.OpenProcess.return_value = 22
        kernel32.AssignProcessToJobObject.return_value = 1
        kernel32.SetInformationJobObject.return_value = 1
        return kernel32

    def test_job_kills_its_processes_when_its_handle_closes(self):
        # Review 4410861980: if the factory is force-killed, Windows closes the
        # job handle; kill-on-close then ends every adapter descendant, so the
        # recorded shell pid is a sufficient liveness check for recovery.
        import ctypes
        kernel32 = self._fake_kernel32()
        with mock.patch.object(gf, "_kernel32", return_value=kernel32):
            job = gf.WindowsJob.for_process(4242)
        self.assertIsNotNone(job)
        handle, info_class, info, size = kernel32.SetInformationJobObject.call_args.args
        self.assertEqual(handle, 11)
        self.assertEqual(info_class, gf.JOB_OBJECT_EXTENDED_LIMIT_INFORMATION_CLASS)
        limits = info._obj
        self.assertEqual(size, ctypes.sizeof(limits))
        self.assertTrue(limits.BasicLimitInformation.LimitFlags & gf.JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE)
        self.assertEqual(gf.JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE, 0x2000)
        self.assertEqual(gf.JOB_OBJECT_EXTENDED_LIMIT_INFORMATION_CLASS, 9)
        # The limit is in place before the adapter joins the job.
        names = [name for name, _args, _kw in kernel32.mock_calls]
        self.assertLess(names.index("SetInformationJobObject"), names.index("AssignProcessToJobObject"))

    def test_no_job_when_kill_on_close_cannot_be_set(self):
        kernel32 = self._fake_kernel32()
        kernel32.SetInformationJobObject.return_value = 0
        with mock.patch.object(gf, "_kernel32", return_value=kernel32):
            self.assertIsNone(gf.WindowsJob.for_process(4242))
        kernel32.AssignProcessToJobObject.assert_not_called()
        kernel32.CloseHandle.assert_any_call(11)

    @unittest.skipUnless(os.name == "nt", "Windows job objects")
    def test_real_job_is_kill_on_close(self):
        import ctypes
        from ctypes import wintypes
        proc = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"],
                                creationflags=gf.CREATE_NEW_PROCESS_GROUP)
        job = gf.WindowsJob.for_process(proc.pid)
        try:
            self.assertIsNotNone(job, "could not put the adapter in a job object")
            kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
            kernel32.QueryInformationJobObject.argtypes = (
                wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD, ctypes.c_void_p)
            limits = gf._job_extended_limit_type()()
            self.assertTrue(kernel32.QueryInformationJobObject(
                job._handle, gf.JOB_OBJECT_EXTENDED_LIMIT_INFORMATION_CLASS,
                ctypes.byref(limits), ctypes.sizeof(limits), None), ctypes.get_last_error())
            self.assertTrue(limits.BasicLimitInformation.LimitFlags & gf.JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE)
            # Closing the last handle, as Windows does when the factory dies, ends the process.
            job.close()
            proc.wait(timeout=10)
        finally:
            if job is not None:
                job.close()
            if proc.poll() is None:
                proc.kill()

    @unittest.skipUnless(os.name == "nt", "Windows job objects")
    def test_real_job_holds_and_terminates_the_process(self):
        proc = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"],
                                creationflags=gf.CREATE_NEW_PROCESS_GROUP)
        job = gf.WindowsJob.for_process(proc.pid)
        try:
            self.assertIsNotNone(job, "could not put the adapter in a job object")
            self.assertTrue(job.terminate())
            self.assertEqual(proc.wait(timeout=10), gf.ADAPTER_TIMEOUT_EXIT)
        finally:
            if job is not None:
                job.close()
            if proc.poll() is None:
                proc.kill()

    @unittest.skipIf(os.name == "nt", "the POSIX fallback")
    def test_no_job_off_windows(self):
        self.assertIsNone(gf.WindowsJob.for_process(os.getpid()))


class SuspendedWindowsStartTests(unittest.TestCase):
    """Review 4411207906: the shell joins the job before it runs any code."""

    def _fakes(self, *, assign=1, resume=0):
        events = mock.Mock()
        procs = []

        def popen(command, **kwargs):
            proc = mock.Mock(pid=4242 + len(procs), _handle=77 + len(procs), returncode=0)
            proc.communicate.return_value = ("out", "err")
            procs.append(proc)
            events.popen(kwargs.get("creationflags"))
            return proc

        kernel32 = mock.Mock()
        kernel32.CreateJobObjectW.return_value = 11
        kernel32.SetInformationJobObject.return_value = 1
        kernel32.AssignProcessToJobObject.return_value = assign
        ntdll = mock.Mock()
        ntdll.NtResumeProcess.return_value = resume
        events.attach_mock(kernel32, "kernel32")
        events.attach_mock(ntdll, "ntdll")
        patches = [mock.patch.object(gf, "_on_windows", return_value=True),
                   mock.patch.object(gf, "_communicate_adapter",
                                     side_effect=lambda proc, prompt, timeout: proc.communicate(prompt, timeout=timeout)),
                   mock.patch.object(gf.subprocess, "Popen", side_effect=popen),
                   mock.patch.object(gf, "_kernel32", return_value=kernel32),
                   mock.patch.object(gf, "_ntdll", return_value=ntdll)]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)
        return events, procs, kernel32, ntdll

    def _order(self, events):
        return [name for name, _args, _kw in events.mock_calls
                if name in ("popen", "kernel32.CreateJobObjectW", "kernel32.SetInformationJobObject",
                            "kernel32.AssignProcessToJobObject", "ntdll.NtResumeProcess")]

    def test_starts_suspended_then_joins_the_job_then_resumes(self):
        events, procs, kernel32, ntdll = self._fakes()
        result = gf._run_adapter("adapter", "prompt", {}, 30)
        self.assertEqual(result, (0, "out", "err", False))
        self.assertEqual(len(procs), 1)
        self.assertEqual(self._order(events), [
            "popen", "kernel32.CreateJobObjectW", "kernel32.SetInformationJobObject",
            "kernel32.AssignProcessToJobObject", "ntdll.NtResumeProcess"])
        flags = events.popen.call_args.args[0]
        self.assertEqual(flags, gf.CREATE_NEW_PROCESS_GROUP | gf.CREATE_SUSPENDED)
        self.assertEqual(gf.CREATE_SUSPENDED, 0x4)
        kernel32.AssignProcessToJobObject.assert_called_once_with(11, 77)
        ntdll.NtResumeProcess.assert_called_once_with(77)
        kernel32.CloseHandle.assert_any_call(11)  # kill-on-close at the end of the dispatch
        procs[0].kill.assert_not_called()

    def _assert_fell_back(self, events, procs):
        self.assertEqual(len(procs), 2)
        procs[0].kill.assert_called_once_with()  # the suspended shell, which ran no code
        procs[1].kill.assert_not_called()
        first, second = [call.args[0] for call in events.popen.call_args_list]
        self.assertEqual(first, gf.CREATE_NEW_PROCESS_GROUP | gf.CREATE_SUSPENDED)
        self.assertEqual(second, gf.CREATE_NEW_PROCESS_GROUP)  # the no-job path
        procs[1].communicate.assert_called_once()

    def test_assign_failure_kills_the_suspended_shell_and_falls_back(self):
        events, procs, kernel32, ntdll = self._fakes(assign=0)
        result = gf._run_adapter("adapter", "prompt", {}, 30)
        self.assertEqual(result, (0, "out", "err", False))
        ntdll.NtResumeProcess.assert_not_called()
        kernel32.CloseHandle.assert_any_call(11)
        self._assert_fell_back(events, procs)

    def test_resume_failure_kills_the_suspended_shell_and_falls_back(self):
        events, procs, kernel32, ntdll = self._fakes(resume=0xC0000022)  # STATUS_ACCESS_DENIED
        result = gf._run_adapter("adapter", "prompt", {}, 30)
        self.assertEqual(result, (0, "out", "err", False))
        kernel32.CloseHandle.assert_any_call(11)
        self._assert_fell_back(events, procs)

    def test_posix_does_not_start_suspended(self):
        # Windows has no killpg or SIGKILL. Elsewhere the fake pid must never reach the real one.
        with mock.patch.object(gf, "_on_windows", return_value=False), \
                mock.patch.object(gf.os, "killpg", create=True) as killpg, \
                mock.patch.object(gf.signal, "SIGKILL", 9, create=True), \
                mock.patch.object(gf.subprocess, "Popen") as popen:
            popen.return_value.pid = 4242
            popen.return_value.communicate.return_value = ("", "")
            popen.return_value.returncode = 0
            gf._run_adapter("adapter", "", {}, 30)
        killpg.assert_called_once_with(4242, 9)
        self.assertEqual(popen.call_count, 1)
        self.assertNotIn("creationflags", popen.call_args.kwargs)
        self.assertTrue(popen.call_args.kwargs["start_new_session"])

    @unittest.skipUnless(os.name == "nt", "Windows job objects")
    def test_real_child_spawned_at_once_dies_with_the_job(self):
        # The adapter starts a child as its first act. With taskkill made to
        # fail, only the job can end that child, so it must have been in the job.
        tmp = Path(tempfile.mkdtemp(prefix="ai1151-suspended-"))
        pid_file = tmp / "child.pid"
        launcher = tmp / "launcher.py"
        launcher.write_text(
            "import subprocess, sys, time\n"
            "child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
            f"open({str(pid_file)!r}, 'w', encoding='utf-8').write(str(child.pid))\n"
            "time.sleep(60)\n", encoding="utf-8")
        failed = subprocess.CompletedProcess([], 128)
        real_run = subprocess.run
        def run(args, *a, **kw):
            return failed if args and args[0] == "taskkill" else real_run(args, *a, **kw)
        try:
            with mock.patch.object(gf.subprocess, "run", side_effect=run):
                code, _out, _err, timed_out = gf._run_adapter(
                    portable_command(sys.executable, str(launcher)), "", gf.adapter_environment(), 5)
            self.assertTrue(timed_out)
            self.assertEqual(code, gf.ADAPTER_TIMEOUT_EXIT)
            pid = int(pid_file.read_text(encoding="utf-8"))
            deadline = time.monotonic() + 10
            while _process_alive(pid) and time.monotonic() < deadline:
                time.sleep(0.1)
            self.assertFalse(_process_alive(pid), "a child the adapter started at once escaped the job")
        finally:
            try:
                pid = int(pid_file.read_text(encoding="utf-8"))
                if _process_alive(pid):
                    os.kill(pid, signal.SIGTERM)
            except (OSError, ValueError):
                pass
            import shutil
            shutil.rmtree(tmp, ignore_errors=True)


class AdapterEnvironmentTests(unittest.TestCase):
    ENV = {**{name: f"value-{name}" for name in WINDOWS_NAMES},
           "PATH": "p", "HOME": "h", "SECRET_TOKEN": "s", "AWS_SECRET_ACCESS_KEY": "s"}

    def test_windows_keeps_what_cmd_exe_needs_and_nothing_secret(self):
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.dict(gf.os.environ, self.ENV, clear=True):
            env = gf.adapter_environment()
        for name in WINDOWS_NAMES + ("PATH",):
            self.assertEqual(env.get(name), f"value-{name}" if name != "PATH" else "p", name)
        self.assertNotIn("SECRET_TOKEN", env)
        self.assertNotIn("AWS_SECRET_ACCESS_KEY", env)

    def test_windows_matches_names_without_regard_to_case(self):
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.dict(gf.os.environ, {"SystemRoot": "C:\\Windows", "Path": "p"}, clear=True):
            env = gf.adapter_environment()
        # Real Windows upper-cases os.environ keys; compare without case.
        self.assertEqual({k.upper(): v for k, v in env.items()}, {"SYSTEMROOT": "C:\\Windows", "PATH": "p"})

    def test_posix_does_not_add_windows_names(self):
        with mock.patch.object(gf, "_on_windows", return_value=False), \
                mock.patch.dict(gf.os.environ, self.ENV, clear=True):
            env = gf.adapter_environment()
        self.assertEqual(set(env), {"PATH", "HOME"})

    def test_passthrough_still_works_on_both(self):
        for windows in (True, False):
            with self.subTest(windows=windows), mock.patch.object(gf, "_on_windows", return_value=windows), \
                    mock.patch.dict(gf.os.environ, {**self.ENV, gf.ADAPTER_ENV_PASSTHROUGH: "SECRET_TOKEN"},
                                    clear=True):
                self.assertEqual(gf.adapter_environment()["SECRET_TOKEN"], "s")


class StopHandlerTests(unittest.TestCase):
    def test_posix_stops_on_sigterm(self):
        with mock.patch.object(gf, "_on_windows", return_value=False), \
                mock.patch.object(gf.signal, "signal") as install:
            self.assertEqual(gf.install_stop_handlers(), [signal.SIGTERM])
        install.assert_called_once_with(signal.SIGTERM, gf._raise_interrupted)

    def test_windows_also_stops_on_ctrl_break(self):
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.object(gf.signal, "SIGBREAK", 21, create=True), \
                mock.patch.object(gf, "_kernel32") as kernel, \
                mock.patch.object(gf.signal, "signal") as install:
            self.assertEqual(gf.install_stop_handlers(), [signal.SIGTERM, 21])
        kernel.return_value.SetConsoleCtrlHandler.assert_called_once_with(None, False)
        install.assert_any_call(signal.SIGINT, signal.default_int_handler)
        install.assert_any_call(21, gf._raise_interrupted)

    def test_windows_adapter_identity_has_no_process_group(self):
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.object(gf, "_windows_process", return_value=(True, 77)):
            self.assertEqual(gf.adapter_identity(mock.Mock(pid=4242)),
                             {"pid": 4242, "pgid": None, "start_time": 77})


class DispatchLockTests(unittest.TestCase):
    def lock(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return Path(tmp.name) / "anchor" / "dispatch.lock"

    def test_the_lock_is_exclusive_on_this_platform(self):
        # Real fcntl on POSIX, real msvcrt on the Windows CI job.
        path = self.lock()
        first, second = gf.DispatchLock(path), gf.DispatchLock(path)
        self.assertTrue(first.acquire())
        try:
            self.assertFalse(second.acquire())
        finally:
            first.release()
        self.assertTrue(second.acquire())
        second.release()

    def test_windows_locks_with_msvcrt(self):
        fake = mock.Mock(LK_NBLCK=2, LK_UNLCK=0)
        path = self.lock()
        with mock.patch.object(gf, "_on_windows", return_value=True), \
                mock.patch.dict(sys.modules, {"msvcrt": fake}):
            lock = gf.DispatchLock(path)
            self.assertTrue(lock.acquire())
            lock.release()
            fake.locking.side_effect = OSError("locked")
            self.assertFalse(gf.DispatchLock(path).acquire())
        self.assertEqual([c.args[1:] for c in fake.locking.call_args_list], [(2, 1), (0, 1), (2, 1)])


if __name__ == "__main__":
    unittest.main()

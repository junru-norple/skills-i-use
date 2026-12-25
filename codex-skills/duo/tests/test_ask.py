"""Integration tests using a temporary profile, a local Git repo and a fake CLI."""
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch
from uuid import uuid4

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "skill" / "scripts" / "duo.py"
FAKE = HERE / "fake_claude.py"
TOKEN = "ghp_" + "f" * 36


class AskTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.home = root / "test user"
        self.project = self.home / "專案 A"
        self.project.mkdir(parents=True)
        self.capture = root / "request.json"
        self.thread = str(uuid4())
        self.folder = self.home / ".duo" / self.thread
        self.work = self.folder / "work"
        env = dict(USERPROFILE=str(self.home), HOME=str(self.home), CODEX_THREAD_ID=self.thread,
                   LOCALAPPDATA=str(root / "local"), CODEX_HOME=str(self.home / ".codex"),
                   DUO_TEST_CAPTURE=str(self.capture), DUO_TEST_ANSWER="第一次回覆 " + TOKEN,
                   ANTHROPIC_API_KEY="unused", GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_CONFIG_COUNT="0")
        self.enterContext(patch.dict(os.environ, env))
        spec = importlib.util.spec_from_file_location("duo", SCRIPT)
        self.duo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.duo)
        self.assertEqual(self.duo.STATE, self.folder.parent)
        self.duo.CLAUDE = FAKE
        real_run, real_popen = subprocess.run, subprocess.Popen
        self.winget = lambda: 0x8A15002B
        self.updates = 0
        self.on_auth = lambda: None
        self.requests = []

        def launch(argv, **kwargs):
            if argv[0] == "winget":
                self.assertEqual(argv[1:], ["upgrade", "--id", "Anthropic.ClaudeCode", "--exact",
                                            "--source", "winget", "--silent",
                                            "--disable-interactivity"])
                self.assertEqual(kwargs["timeout"], 600)
                self.updates += 1
                return subprocess.CompletedProcess(argv, self.winget())
            if argv[0] == FAKE:
                self.on_auth()
            else:
                self.assertEqual(argv[0], "git")
            return real_run(argv, **kwargs)

        def start(argv, **kwargs):
            if argv[0] != FAKE:
                return real_popen(argv, **kwargs)
            process = real_popen([sys.executable, "-I", "-X", "utf8", "-B", *argv], **kwargs)
            if "-p" in argv:
                self.requests.append(process)
            return process

        self.enterContext(patch.object(subprocess, "run", launch))
        self.enterContext(patch.object(subprocess, "Popen", start))
        self.submit("$duo 暗號青梅 " + TOKEN)

    def call(self, action, data, *options):
        with patch.object(sys, "argv", ["duo.py", action, *options]), patch.object(
                sys, "stdin", io.StringIO(data)):
            return self.duo.main()

    def submit(self, prompt, cwd=None):
        self.call("hook", json.dumps({"hook_event_name": "UserPromptSubmit", "prompt": prompt,
                                      "session_id": self.thread, "cwd": str(cwd or self.project)}))

    def ask(self, brief="獨立提案", *options):
        result = self.call("ask", brief, *options)
        self.assertEqual(result["mode"], "claude", result)
        self.assertEqual(result["models"], ["fake-opus"])
        self.assertNotIn(TOKEN, result["answer"])
        return json.loads(self.capture.read_text(encoding="utf-8"))

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.project, check=True, capture_output=True)

    def init_repo(self):
        self.git("init", "-q")
        path = self.project / "tracked.txt"
        path.write_text("original\n", encoding="utf-8")
        self.git("add", "tracked.txt")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", "base")
        return path

    def test_read_only_model_and_subscription(self):
        request = self.ask()
        args = request["args"]
        self.assertEqual(json.loads(self.capture.with_suffix(".auth").read_text()), ["auth", "status"])
        self.assertFalse(request["key_present"])
        self.assertTrue(request["settings"]["disableAllHooks"])
        self.assertEqual(request["effort"], "xhigh")
        self.assertEqual(Path(request["cwd"]), self.project)
        for flag in ("--restricted", "--safe-mode", "--no-session-persistence", "--no-chrome",
                     "--strict-mcp-config"):
            self.assertIn(flag, args)
        for flag, value in (("--model", "opus"), ("--effort", "xhigh"),
                            ("--permission-mode", "dontAsk"), ("--permission-prompts", "none"),
                            ("--tools", "WebSearch,WebFetch,Read,Glob,Grep")):
            self.assertEqual(args[args.index(flag) + 1], value)
        self.assertEqual(args.count("--add-dir"), 1)
        self.assertEqual(Path(args[args.index("--add-dir") + 1]), self.work)
        self.assertNotIn(str(self.folder), args)
        self.assertFalse(Path(args[args.index("--settings") + 1]).exists())
        deny = request["settings"]["permissions"]["deny"]
        for name in (".env", ".env.*", "*.env", "*.pem", "*.key", "*.pfx", ".npmrc", ".netrc",
                     ".ssh/**", ".aws/**", ".git/**", "*credentials*.json", "secrets/**",
                     "auth.json", ".codex/**", ".claude/**", ".duo/*/rounds.jsonl",
                     ".duo/*/messages.jsonl", ".duo/*/cwd.txt", ".duo/*/session_id.txt",
                     ".duo/*/update.txt"):
            self.assertIn(f"Read(//**/{name})", deny)
        self.assertEqual(self.duo.REPLY_SECONDS, 360)

    def test_claude_code_update_is_checked_once_per_activation(self):
        first = self.call("ask", "第一輪")
        self.assertEqual(first["claude_code_update"], "已是最新版")
        self.assertNotIn("claude_code_update", self.call("ask", "第二輪"))
        self.assertEqual(self.updates, 1)
        self.submit("$duo off")
        self.submit("$duo 重新開啟")
        self.winget = lambda: 0
        self.assertEqual(self.call("ask", "第一輪")["claude_code_update"], "已更新到最新版")
        self.assertEqual(self.updates, 2)

    def test_failed_update_still_consults_with_the_installed_version(self):
        def missing():
            raise FileNotFoundError("winget")

        def slow():
            raise subprocess.TimeoutExpired("winget", 600)

        for outcome in (missing, slow, lambda: -1978335212):
            self.submit("$duo off")
            self.submit("$duo 重新開啟")
            self.winget = outcome
            result = self.call("ask", "第一輪")
            self.assertEqual(result["mode"], "claude")
            self.assertEqual(result["claude_code_update"], "無法檢查或更新，沿用現有版本")

    def test_failed_first_ask_keeps_the_update_result_and_never_checks_again(self):
        def no_reply(*args):
            raise subprocess.TimeoutExpired("claude", 360)

        def broken(*args):
            raise ValueError("bad JSON")

        failures = (
            ("not signed in", patch.dict(os.environ, DUO_TEST_AUTH="api_key"), "任務"),
            ("blank brief", patch.dict(os.environ), " "),
            ("timeout", patch.object(self.duo, "consult", no_reply), "任務"),
            ("broken reply", patch.object(self.duo, "consult", broken), "任務"),
        )
        for count, (name, failure, brief) in enumerate(failures, 1):
            with self.subTest(name):
                self.submit("$duo off")
                self.submit("$duo 重新開啟")
                with failure:
                    result = self.call("ask", brief)
                self.assertEqual(result["mode"], "codex-only")
                self.assertEqual(result["claude_code_update"], "已是最新版")
                result = self.call("ask", "下一項任務")
                self.assertEqual((result["mode"], result["used_latest_opus"]), ("claude", True))
                self.assertEqual(self.updates, count)

    def test_interrupted_update_is_not_repeated_or_reported_as_latest(self):
        def killed():
            raise SystemExit

        self.winget = killed
        with self.assertRaises(SystemExit):
            self.call("ask", "第一輪")
        result = self.call("ask", "第二輪")
        self.assertEqual((result["mode"], result["used_latest_opus"]), ("claude", None))
        self.assertEqual(self.updates, 1)

    def test_reports_whether_the_latest_opus_took_part(self):
        for alias, models, expected in (
                ("fake-opus", "fake-opus", True),
                ("fake-opus", "helper-haiku fake-opus", True),
                ("newer-opus", "fake-opus", False),
                ("fake-sonnet", "fake-sonnet", False),
                ("", "fake-opus", None),
                ("fake-opus", "", None)):
            with self.subTest(alias=alias, models=models), patch.dict(
                    os.environ, DUO_TEST_ALIAS=alias, DUO_TEST_MODELS=models):
                result = self.call("ask", "任務")
                self.assertEqual(result["opus_alias"], alias or None)
                self.assertEqual(result["models"], models.split())
                self.assertIs(result["used_latest_opus"], expected)

    def test_failed_update_cannot_confirm_the_latest_opus_in_any_round(self):
        self.winget = lambda: 1
        for brief in ("第一輪", "第二輪"):
            self.assertIsNone(self.call("ask", brief)["used_latest_opus"])
        with patch.dict(os.environ, DUO_TEST_ALIAS="newer-opus"):
            self.assertIsNone(self.call("ask", "第三輪")["used_latest_opus"])

    def test_second_call_during_the_update_does_not_update_again(self):
        def meanwhile():
            self.winget = lambda: self.fail("updated twice")
            other = self.call("ask", "同時送出")
            self.assertEqual((other["mode"], other["claude_code_update"], other["used_latest_opus"]),
                             ("claude", "更新檢查未完成", None))
            return 0

        self.winget = meanwhile
        self.assertEqual(self.call("ask", "第一輪")["claude_code_update"], "已更新到最新版")
        self.assertIs(self.call("ask", "第二輪")["used_latest_opus"], True)
        self.assertEqual(self.updates, 1)

    def test_closing_or_restarting_during_the_update_never_sends(self):
        def close():
            self.submit("$duo off")
            return 0

        def restart():
            self.submit("$duo off")
            self.submit("$duo 新任務")
            return 0

        for outcome in (close, restart):
            self.submit("$duo 任務")
            self.winget = outcome
            with patch.object(self.duo, "consult") as consult:
                self.assertEqual(self.call("ask", "不要送出")["mode"], "codex-only")
            consult.assert_not_called()
        # The new activation still runs its own check.
        self.winget = lambda: 0x8A15002B
        self.assertEqual(self.call("ask", "新簡報")["claude_code_update"], "已是最新版")

    def test_restarting_before_the_request_never_mixes_two_sessions(self):
        def restart(*args):
            self.submit("$duo off")
            self.submit("$duo 新原話")

        self.on_auth = restart
        self.assertEqual(self.call("ask", "舊簡報")["mode"], "codex-only")
        self.on_auth = lambda: None
        real = self.duo.project_path

        def restart_after_reading_cwd(value):
            restart()
            return real(value)

        with patch.object(self.duo, "project_path", restart_after_reading_cwd):
            self.assertEqual(self.call("ask", "舊簡報")["mode"], "codex-only")
        self.assertFalse(self.capture.exists())
        self.assertEqual((self.folder / "rounds.jsonl").read_bytes(), b"")

    def test_restarting_while_the_brief_is_read_leaves_the_new_session_unchecked(self):
        test = self

        class Slow(io.StringIO):
            def read(self, *args):
                test.submit("$duo off")
                test.submit("$duo 新原話")
                return super().read(*args)

        with patch.object(sys, "argv", ["duo.py", "ask"]), patch.object(sys, "stdin", Slow("舊簡報")):
            self.assertEqual(self.duo.main()["mode"], "codex-only")
        self.assertEqual(self.updates, 0)
        result = self.call("ask", "新簡報")
        self.assertEqual((result["claude_code_update"], result["used_latest_opus"]), ("已是最新版", True))

    def test_turning_off_works_while_files_are_in_use(self):
        self.ask("舊簡報")
        with (self.folder / "rounds.jsonl").open() as busy:
            self.submit("$duo off")
            if os.name == "nt":  # other systems delete open files
                self.assertTrue(self.folder.exists())
            self.submit("關閉後的訊息")
            self.capture.unlink()
            self.assertEqual(self.call("ask", "不要送出")["mode"], "codex-only")
            self.assertFalse(self.call("status", "")["active"])
            self.assertFalse((self.folder / "messages.jsonl").exists() or self.capture.exists())
            busy.close()
        self.assertFalse(self.call("status", "")["active"])
        self.assertFalse(self.folder.exists())

    def test_reopening_waits_until_the_previous_files_are_gone(self):
        self.ask("舊簡報")
        (self.work / "draft.txt").write_text("舊稿", encoding="utf-8")
        # Any other program that runs inside work, which Windows then cannot delete.
        claude = subprocess.Popen([sys.executable, "-c", "print(flush=True); input()"], cwd=self.work,
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        claude.stdout.readline()
        try:
            self.submit("$duo off")
            self.assertFalse(self.call("status", "")["active"])
            if os.name == "nt":
                with self.assertRaises(OSError):
                    self.submit("$duo 太早重開")
                self.assertFalse(self.call("status", "")["active"])
        finally:
            claude.communicate(b"\n")
        self.submit("$duo 新原話")
        request = self.ask("新簡報")["input"]
        for old in ("舊簡報", "暗號青梅", "太早重開"):
            self.assertNotIn(old, request)
        self.assertEqual(list(self.work.iterdir()), [])

    def test_turning_off_or_reopening_at_any_point_never_mixes_activations(self):
        def off():
            self.submit("$duo off")

        def reopen():
            off()
            self.submit("$duo 新原話")

        real, launched = self.duo.locked, []
        for change, earlier in ((off, False), (off, True), (reopen, False), (reopen, True)):
            for turn in range(1, 8):
                self.submit("$duo 任務")
                if earlier:
                    self.ask("上一輪")
                self.capture.unlink(missing_ok=True)
                count = [0]

                def locked():
                    count[0] += 1
                    if count[0] == turn:
                        change()
                    return real()

                with self.subTest(change=change.__name__, turn=turn), patch.object(self.duo, "locked", locked):
                    result = self.call("ask", "舊簡報")
                    if count[0] < turn:
                        break
                    self.assertEqual(result["mode"], "codex-only", result)
                    launched.append((change, earlier, self.capture.exists()))
                    self.capture.unlink(missing_ok=True)
                    self.assertEqual(self.folder.exists(), change is reopen)
                    if change is reopen:
                        self.assertEqual((self.folder / "rounds.jsonl").read_bytes(), b"")
                        self.assertFalse((self.folder / "update.txt").exists())
                        self.assertNotIn("上一輪", self.ask("新簡報")["input"])
                off()
        # Only a change after Claude started comes too late to stop the request. The reply is dropped.
        # The first call of an activation also stores the update result.
        for change in (off, reopen):
            for earlier, steps in ((False, 5), (True, 4)):
                self.assertEqual([sent for *case, sent in launched if case == [change, earlier]],
                                 [False] * steps + [True])

    def late(self, command, *changes):
        """Run a command that is held up, before it gets the lock, while other commands finish."""
        real, held = self.duo.locked, [changes]

        def locked():
            for change in held.pop() if held else ():
                change()
            return real()

        with patch.object(self.duo, "locked", locked):
            command()

    def commands(self):
        def hook(prompt):
            return lambda: self.submit(prompt, self.home)

        return {"message": hook("舊原話"), "start": hook("$duo 舊原話"), "off hook": hook("$duo off"),
                "on": lambda: self.call("on", "舊原話"), "off": lambda: self.call("off", ""),
                "ask": lambda: self.call("ask", "舊簡報")}

    def off(self):
        self.submit("$duo off")

    def reopen(self):
        self.submit("$duo 新原話")
        (self.work / "draft.txt").write_text("新稿", encoding="utf-8")

    def wait_eight_days(self):
        """Another conversation then runs, which cleans up expired data."""
        for path in self.folder.parent.rglob("*"):
            os.utime(path, (time.time() - 8 * 86400,) * 2)
        with patch.dict(os.environ, CODEX_THREAD_ID=str(uuid4())):
            self.call("status", "")

    def old_marker(self):
        """Replace the current state with what older versions left for an active conversation."""
        self.off()
        for path in self.folder.parent.glob("*.off"):
            path.unlink()
        marker = self.home / ".codex" / "duo" / "active" / self.thread
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.touch()
        return marker

    def test_late_commands_never_touch_a_newer_activation(self):
        for name, command in self.commands().items():
            for before in ("on", "off", "old marker"):
                self.off()
                if before != "off":
                    self.submit("$duo 任務")
                if before == "old marker":
                    self.old_marker()
                with self.subTest(command=name, before=before):
                    self.late(command, self.off, self.reopen)
                    self.assertEqual([json.loads(line)["prompt"] for line in (self.folder / "messages.jsonl")
                                      .read_text(encoding="utf-8").splitlines()], ["$duo 新原話"])
                    self.assertEqual((self.folder / "cwd.txt").read_text(encoding="utf-8"), str(self.project))
                    self.assertEqual((self.work / "draft.txt").read_text(encoding="utf-8"), "新稿")
                    self.assertFalse(self.capture.exists())

    def test_commands_stop_when_duo_is_reopened_while_they_read_the_state(self):
        for name, command in self.commands().items():
            for before in ("on", "off", "old marker"):
                self.off()
                if before != "off":
                    self.submit("$duo 任務")
                if before == "old marker":
                    self.old_marker()
                real, held = self.duo.activation, [self.off, self.wait_eight_days, self.reopen]

                def activation(folder):
                    changes = held[:]
                    held.clear()
                    for change in changes:
                        change()
                    return real(folder)

                with self.subTest(command=name, before=before), patch.object(self.duo, "activation", activation):
                    command()
                    self.assertEqual([json.loads(line)["prompt"] for line in (self.folder / "messages.jsonl")
                                      .read_text(encoding="utf-8").splitlines()], ["$duo 新原話"])
                    self.assertEqual((self.work / "draft.txt").read_text(encoding="utf-8"), "新稿")
                    self.assertFalse(self.capture.exists())

    def test_late_commands_never_turn_duo_on_again(self):
        for name, command in self.commands().items():
            for before, changes in (("on", [self.off]), ("off", [self.off]), ("off", [self.reopen, self.off])):
                self.off()
                if before == "on":
                    self.submit("$duo 任務")
                with self.subTest(command=name, before=before, changes=len(changes)):
                    self.late(command, *changes)
                    self.assertFalse(self.folder.exists() or self.capture.exists())

    def test_turning_off_just_after_a_command_gets_the_lock(self):
        real = self.duo.migrate
        for name, command in self.commands().items():
            self.submit("$duo 任務")
            marker = self.duo.off_marker(self.folder, self.folder.stat().st_ino)
            with self.subTest(command=name), patch.object(
                    self.duo, "tidy", side_effect=lambda folder, tries=1: (real(), marker.touch())):
                command()
                self.assertFalse(self.duo.activation(self.folder)[0])
            self.assertFalse(self.capture.exists())
            for log in self.folder.glob("messages.jsonl"):
                self.assertNotIn("舊原話", log.read_text(encoding="utf-8"))
            self.off()

    def test_turning_off_stops_claude_and_allows_reopening_at_once(self):
        for cwd in (self.project, self.home):  # with a project, and inside work
            self.submit("$duo 任務", cwd)
            self.capture.unlink(missing_ok=True)
            results = []
            with patch.dict(os.environ, DUO_TEST_WAIT="60"):
                thread = threading.Thread(target=lambda: results.append(self.call("ask", "舊簡報")))
                thread.start()
                deadline = time.monotonic() + 20
                while not self.capture.exists() and time.monotonic() < deadline:
                    time.sleep(.02)
                self.off()
                self.assertFalse(self.folder.exists())
                self.assertIsNotNone(self.requests[-1].poll())
                self.reopen()
                thread.join(20)
            self.assertEqual(results[0]["mode"], "codex-only")
            self.assertIn("已中止", results[0]["reason"])
            self.assertEqual((self.folder / "rounds.jsonl").read_bytes(), b"")
            self.assertTrue((self.work / "draft.txt").exists())
            self.off()

    def test_a_reply_that_takes_too_long_is_stopped(self):
        with patch.dict(os.environ, DUO_TEST_WAIT="60"), patch.object(self.duo, "REPLY_SECONDS", .5):
            self.assertEqual(self.call("ask", "任務")["reason"], "Claude 回應逾時")
        self.assertIsNotNone(self.requests[-1].poll())

    def test_turning_off_waits_for_the_lock_and_works_even_if_it_is_stuck(self):
        self.assertLess(self.duo.LOCK_SECONDS, 5)  # the hook timeout in setup.md
        with self.duo.locked():
            thread = threading.Thread(target=self.off)
            thread.start()
            time.sleep(.2)
            self.assertTrue(thread.is_alive())
            self.assertFalse(self.duo.activation(self.folder)[0])  # at once
        thread.join()
        self.assertFalse(self.folder.exists())
        self.submit("$duo 任務")
        with patch.object(self.duo, "LOCK_SECONDS", .1), self.duo.locked():
            self.assertIsNone(self.call("off", "")["active"])  # reported as unconfirmed
        self.submit("關閉後的訊息")
        self.assertEqual(self.call("ask", "不要送出")["mode"], "codex-only")
        self.assertFalse(self.folder.exists() or self.capture.exists())

    def test_a_marker_from_an_old_version_works_at_once_and_can_be_turned_off(self):
        self.old_marker()
        self.ask("第一次就能用")
        marker = self.old_marker()
        with marker.open("w") as busy:  # Windows cannot delete it now
            self.ask("刪不掉也能用")
            self.off()
            self.submit("關閉後的訊息")
            self.assertFalse(self.call("status", "")["active"])
            self.assertFalse(self.folder.exists())
            self.reopen()
            self.assertTrue(self.call("status", "")["active"])
            self.off()
            busy.close()
        self.assertFalse(self.call("status", "")["active"])
        self.assertFalse(marker.exists() or self.folder.exists())

    def test_an_old_marker_that_cannot_be_deleted_never_turns_duo_on_again(self):
        real, marker = self.duo.initialize, self.old_marker()
        with marker.open("w"):
            self.off()
            self.reopen()
            number = self.duo.activation(self.folder)[1]

            def initialize(folder, *, create):  # turned off after the checks, just before this
                self.duo.off_marker(folder, number).touch()
                real(folder, create=create)

            with patch.object(self.duo, "initialize", initialize):
                self.assertEqual(self.call("ask", "不要送出")["mode"], "codex-only")
            self.assertFalse(self.capture.exists())
            self.assertFalse(self.call("status", "")["active"])
            self.assertFalse(self.folder.exists())

    def test_waiting_commands_still_work_after_an_old_marker_is_converted(self):
        self.old_marker()
        self.late(self.commands()["message"], lambda: self.call("status", ""))
        self.assertIn("舊原話", (self.folder / "messages.jsonl").read_text(encoding="utf-8"))
        self.old_marker()
        self.late(self.commands()["ask"], lambda: self.call("status", ""))
        self.assertTrue(self.capture.exists())

    def test_commands_stop_when_the_state_cannot_be_read(self):
        def unreadable(path="."):
            raise PermissionError("in use by another program")

        for name, command in self.commands().items():
            self.off()
            self.reopen()
            with self.subTest(command=name), patch.object(self.duo.os, "listdir", unreadable):
                try:
                    result = command()
                except OSError:
                    result = None
                if name == "off":
                    self.assertIsNone(result["active"])
            self.assertNotIn("舊原話", (self.folder / "messages.jsonl").read_text(encoding="utf-8"))
            self.assertFalse(self.capture.exists())

    def test_two_simultaneous_offs_both_stop_a_waiting_on(self):
        self.submit("$duo 任務")
        bound = self.duo.activation(self.folder)
        self.off()
        self.late(self.commands()["on"], lambda: self.duo.turn_off(self.folder, bound))
        self.assertFalse(self.folder.exists())

    def test_a_reply_that_arrives_after_turning_off_is_dropped(self):
        def busy():
            raise OSError("another duo process is still busy")

        for stuck in (False, True):
            self.submit("$duo 任務")
            lock = patch.object(self.duo, "locked", busy)

            def consult(*args):
                self.off()
                if stuck:
                    lock.start()
                    self.addCleanup(patch.stopall)
                return {"mode": "claude", "answer": "晚到的回覆"}

            with self.subTest(stuck=stuck), patch.object(self.duo, "consult", consult):
                result = self.call("ask", "舊簡報")
                self.assertEqual((result["mode"], result["reason"]), ("codex-only", self.duo.STOPPED))
            patch.stopall()

    def test_a_converted_folder_only_appears_once_it_has_the_old_number(self):
        real, seen = Path.touch, []
        number = self.old_marker().stat().st_ino
        other = self.folder.with_name(f"{self.thread}.new") / "draft.txt"
        other.parent.mkdir()
        other.touch()

        def touch(path, *args, **kwargs):
            real(path, *args, **kwargs)
            if path.suffix == ".old":
                seen.append((path.stem, self.folder.exists()))

        with patch.object(Path, "touch", touch):
            self.assertTrue(self.call("status", "")["active"])
        self.assertEqual(seen, [(str(number), False)])
        self.assertTrue(other.exists())
        self.assertEqual(self.duo.activation(self.folder), (True, str(number)))

    def test_turning_off_while_an_old_marker_is_converted(self):
        real = self.duo.initialize
        for early in (True, False):
            marker = self.old_marker()
            off = self.duo.off_marker(self.folder, marker.stat().st_ino)

            def initialize(folder, *, create):
                if early:
                    off.touch()
                real(folder, create=create)
                off.touch()

            with self.subTest(early=early):
                with patch.object(self.duo, "initialize", initialize):
                    self.assertEqual(self.call("ask", "不要送出")["mode"], "codex-only")
                self.assertFalse(self.call("status", "")["active"])
                self.assertFalse(self.folder.exists() or self.capture.exists())

    def test_simultaneous_records_are_all_kept(self):
        log = self.folder / "rounds.jsonl"

        def write(name):
            for number in range(20):
                with self.duo.locked():
                    self.duo.append_record(log, brief=f"{name}-{number}", answer="字" * 5000)

        threads = [threading.Thread(target=write, args=(name,)) for name in "abcd"]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        rows = [json.loads(line)["brief"] for line in log.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(set(rows)), 80)

    def test_other_auth_or_inactive_never_sends(self):
        with patch.dict(os.environ, DUO_TEST_AUTH="api_key"):
            self.assertEqual(self.call("ask", "不要送出")["mode"], "codex-only")
        self.submit("$duo off")
        self.assertEqual(self.call("ask", "不要送出")["mode"], "codex-only")
        self.assertFalse(self.folder.exists())
        self.assertFalse(self.capture.exists())

    def test_no_project_and_override(self):
        self.submit("請寫一首詩", self.home)
        self.assertEqual(Path(self.ask()["cwd"]), self.work)
        other = self.home / "other"
        other.mkdir()
        self.assertEqual(Path(self.ask("檢查", "--project", str(other))["cwd"]), other)
        self.assertEqual(Path(self.ask("檢查", "--project", str(self.folder))["cwd"]), self.work)
        self.assertEqual(Path(self.ask()["cwd"]), self.work)

    def test_all_messages_and_rounds_are_automatic_and_redacted(self):
        self.submit("原話第二則")
        one = self.ask("首輪簡報 " + TOKEN)["input"]
        self.assertIn("暗號青梅", one)
        self.assertIn("原話第二則", one)
        self.assertIn("首輪簡報 [已遮蔽]", one)
        self.assertNotIn(TOKEN, one)
        two = self.ask("請複核")["input"]
        self.assertIn("首輪簡報", two)
        self.assertIn("第一次回覆 [已遮蔽]", two)
        self.assertIn("暗號青梅", two)
        self.assertNotIn(TOKEN, two)
        logs = (self.folder / "rounds.jsonl").read_text(encoding="utf-8")
        self.assertNotIn(TOKEN, logs)
        rows = [json.loads(line) for line in logs.splitlines()]
        self.assertEqual([row["brief"] for row in rows], ["首輪簡報 [已遮蔽]", "請複核"])
        self.assertNotIn("暗號青梅", logs)

    def test_quoted_user_text_remains_an_answer_when_attached_next_round(self):
        marker = "春日紙船-" + uuid4().hex[:10]
        self.submit(f"公開測試字串「{marker}」。請 Claude 逐字引用，Codex 不要寫在簡報中。")
        brief = "請在首輪回覆逐字引用使用者原話中的公開測試字串。"
        with patch.dict(os.environ, DUO_TEST_ANSWER="收到「" + marker + "」"):
            first = self.ask(brief)["input"]
        second = self.ask("請複核成品。")["input"]
        for prompt in (first, second):
            authored, attachments = prompt.split("以下為腳本自動附件", 1)
            messages, previous = attachments.split("自動附件｜先前回合", 1)
            self.assertNotIn(marker, authored)
            self.assertIn(marker, messages)
            if prompt == first:
                self.assertNotIn(marker, previous)
            else:
                prior_brief, prior_answer = previous.split("Claude 回覆（answer）", 1)
                self.assertNotIn(marker, prior_brief)
                self.assertIn(marker, prior_answer)
        log = self.folder / "rounds.jsonl"
        rows = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
        self.assertEqual([row["brief"] for row in rows], [brief, "請複核成品。"])
        self.assertEqual(rows[0]["answer"], "收到「" + marker + "」")
        self.assertNotIn(marker, rows[1]["answer"])

    def test_redaction_patterns(self):
        for key in ("sk-proj-" + "a" * 40, "sk-ant-api03-" + "b" * 38, "github_pat_" + "c" * 30,
                    "AKIA" + "A" * 16, "ASIA" + "B" * 16, "AIza" + "z" * 35,
                    "xoxb-" + "1" * 16, "glpat-" + "X" * 24, "hf_" + "f" * 35,
                    "eyJ" + "x" * 12 + ".payload.signature",
                    "jwt_eyJ" + "x" * 12 + ".payload.signature",
                    "-----BEGIN OPENSSH " "PRIVATE KEY-----\nprivate\n-----END OPENSSH PRIVATE KEY-----"):
            self.assertTrue(self.duo.contains_secret(key))
            self.assertEqual(self.duo.redact("前" + key + "後"), "前[已遮蔽]後")
        for text in ('API_KEY="{}"'.format("abc123!tail@value"), 'password="{}"'.format("abc!def ghi"),
                     json.dumps({"access_token": "secret!rest"}), "Authorization: Bearer abcdef==",
                     "AWS_SECRET_ACCESS_KEY=abcdef/zzzz+"):
            masked = self.duo.redact(text)
            self.assertIn("[已遮蔽]", masked)
            self.assertEqual(self.duo.redact(masked), masked)
            self.assertNotRegex(masked, "abc|tail|def|rest|zzzz")

    def test_long_text_does_not_exhaust_the_scan(self):
        for text in ("eyJ" * 100_000, "eyJ" * 100_000 + ".x",
                     '# token = "xxxxxxxx"\n' * 40_000, 'token = "your' + "-key" * 75_000 + '1"',
                     ('token = "xxxxxxxx"' + "\n" * 20) * 30_000, '# token="xxxxxxxx" ' * 50_000,
                     ('# token="xxxxxxxx" ' * 10 + "\n") * 5_000,
                     "eyJ" * 100_000 + ".x.[", "eyJ" * 100_000 + ".x.[已遮蔽",
                     ("[" + ",".join(['{"token":"xxxxxxxx"}'] * 95) + "]\n") * 500,
                     "[\n" + "".join('{"token":"xxxxxxxx"}\n,' + "".join(
                         " " * n + '{"token":"xxxxxxxx"},\n' for n in range(7)) for _ in range(5_000)) + "0]",
                     'token="xxxxxxxx",' * 60_000, 'token = "xxxxxxxx"\n' + " " * 1_000_000):
            started = time.perf_counter()
            self.duo.contains_secret(text)
            self.duo.redact(text)
            self.assertLess(time.perf_counter() - started, 2)

    def test_keys_joined_together_are_all_masked(self):
        pem = "-----BEGIN " "PRIVATE KEY-----\nabc\n-----END " "PRIVATE KEY-----"
        jwt = "eyJ" + "x" * 12 + ".payload.signature"
        for text in (pem + jwt, pem + "eyJ12345678.a." + TOKEN, pem + TOKEN):
            self.assertEqual(self.duo.redact(text), "[已遮蔽][已遮蔽]")
        self.assertNotIn("abc", self.duo.redact(jwt + pem))
        self.assertEqual(self.duo.redact("AKIA" + "A" * 16 + TOKEN), "[已遮蔽][已遮蔽]")
        self.assertEqual(self.duo.redact(TOKEN + "eyJ12345678.a.eyJ12345678.p.s"), "[已遮蔽]")
        self.assertEqual(self.duo.redact("eyJ12345678.payload." + pem), "[已遮蔽][已遮蔽]")

    def test_wire_placeholders_are_masked_without_blocking_the_file(self):
        for text in ("AWS_SECRET_ACCESS_KEY=xxxxxxxx'TeaF0rest!85'", 'AWS_SECRET_ACCESS_KEY=xxxxxxxx",x"',
                     '"Authorization: Bearer xxxxxxxx" "TeaF0rest!85"'):
            self.assertEqual(self.duo.redact(text), text.replace("xxxxxxxx", "[已遮蔽]"))
            self.assertFalse(self.duo.contains_secret(text))

    def test_code_and_placeholders_are_neither_blocked_nor_masked(self):
        examples = (
            'def login(user: str, password: str) -> bool:',
            'token = os.environ["GITHUB_TOKEN"]',
            'const config = { apiKey: process.env.API_KEY };',
            'secret: ${SECRET_FROM_VAULT}',
            'password=至少12碼',
            'token = "<insert-token-here>"',
            'secret: "${SECRET_FROM_VAULT}"',
            'password: "Optional[str]"',
            'def login(password: "SecretStr"):',
            'token = "Bearer ${API_TOKEN}"',
            '{"Authorization": "Bearer ${API_TOKEN}"}',
            '{"Authorization": "process.env.AUTHORIZATION"}',
            'task-abcdefghijklmnopqrstuv',
            'apiKey: "process.env.API_KEY"',
            """token = 'os.environ["GITHUB_TOKEN"]'""",
            'password = "vault.read(\'db_password\')"',
            'secret = "short"',
            'password = "[已遮蔽]"',
        )
        for i, example in enumerate(examples):
            with self.subTest(example=example):
                self.assertEqual(self.duo.redact(example), example)
                (self.project / f"code{i}.txt").write_bytes(example.encode("utf-8"))
        self.assertEqual(self.duo.scan([self.project]), ([], []))
        self.submit("\n```\n".join(examples))
        sent = self.ask()["input"].replace("\r\n", "\n")
        for example in examples:
            self.assertIn(example.replace("\r\n", "\n"), sent)

    def test_placeholders_do_not_block_a_file_but_are_masked_in_text(self):
        examples = (
            'api_key = "YOUR_API_KEY"',
            "token: 'your-token-here'",
            'client_secret = "xxxxxxxx"\r\n',
            'password = "********";\n',
            'token = "Bearer YOUR_API_KEY"',
            '{"Authorization": "Bearer YOUR_API_TOKEN"}',
            '{"api_key": "YOUR_API_KEY", "region": "tw"}',
            '{"token":"xxxxxxxx","user":"web"}',
            '[{"token":"xxxxxxxx"},{"token":"xxxxxxxx"}]',
            '{"token":"xxxxxxxx"}\n{"token":"xxxxxxxx"}\n',
            '{\n  "api_key": "YOUR_API_KEY",\n  "region": "tw"\n}',
            '```json\n{\n  "region": "tw",\n  "api_key": "YOUR_API_KEY"\n}\n```',
            'api_key: "YOUR_API_KEY",\nregion: "tw",',
            "{\n    'api_key': 'YOUR_API_KEY',\n    'region': 'tw',\n}",
            'client = Client(\n    api_key="YOUR_API_KEY",\n    region="tw",\n)',
            'client = Client(\n    api_key="YOUR_API_KEY"\n)',
            'DB_PASSWORD="xxxxxxxx"\nDB_HOST=db',
            'export API_KEY="YOUR_API_KEY"\nexport HOST=db',
            '$env:API_KEY = "YOUR_API_KEY"\n$env:HOST = "db"',
            'const apiKey = "YOUR_API_KEY";\nconst region = "tw";',
            'password = "xxxxxxxx"\r\nhost = "db"\r\n',
            'password = "xxxxxxxx"\n\n\nhost = "db"',
            'users:\n  - password: "xxxxxxxx"\n  - name: web',
            '說明：\n```\napi_key = "YOUR_API_KEY"\n```\n接著執行測試',
            'api_key = "YOUR_API_KEY"\n換成自己的金鑰（不要公開）。',
        )
        for i, example in enumerate(examples):
            with self.subTest(example=example):
                self.assertFalse(self.duo.contains_secret(example))
                self.assertRegex(self.duo.redact(example), "已遮蔽")
                self.assertNotRegex(self.duo.redact(example), "(?i)your[-_]|xxxx|[*]{8}")
                (self.project / f"sample{i}.md").write_bytes(example.encode("utf-8"))
        self.assertEqual(self.duo.scan([self.project]), ([], []))
        (self.project / "config.yml").write_text('- run:\n  password="xxxxxxxx"\n  TeaF0rest85=1')
        (self.project / "text.yaml").write_text('- run:\n  password="xxxxxxxx"\n  密TeaF0rest85', encoding="utf-8")
        (self.project / "many.txt").write_text('token = "xxxxxxxx"\n' * 501)
        self.assertEqual(sorted(path.name for path in self.duo.scan([self.project])[0]), ["config.yml", "many.txt", "text.yaml"])

    def test_json_bearer_credential_is_detected_without_masking_references(self):
        header = json.dumps({"Authorization": "Bearer abcdefgh1234"})
        self.assertTrue(self.duo.contains_secret(header))
        masked = self.duo.redact(header)
        self.assertEqual(json.loads(masked), {"Authorization": "[已遮蔽]"})
        self.assertFalse(self.duo.contains_secret(masked))
        reference = "Authorization: Bearer process.env.API_TOKEN"
        self.assertEqual(self.duo.redact(reference), reference)
        self.assertFalse(self.duo.contains_secret(reference))

    def test_hardcoded_credentials_are_both_blocked_and_masked(self):
        examples = (
            ("API_KEY", "sk-ant-api03-" + "abcdefghijklmnopqrstuv"),
            ("password", "Hunter2!Hunter2"),
            ("client_secret", "ab12345!"),
            # Close to a placeholder, but still possibly real.
            ("password", "yourHunter2!"),
            ("password", "your-dog-1998"),
            ("token", "xxxxxxxx7Qm2"),
            ("password", "********a"),
            ("password", "your-horse-river-piano"),
            ("password", "Your summer in Lisbon"),
            ("api_key", "YOUR_API_KEY_ZtPrVNoFqRlsWuid"),
            ("api_key", "YOUR_API_KEY" + TOKEN),
            ("password", "Bearer Blue6#x"),
            ("password", "Bearer YOUR_API_KEY"),
        )
        for i, (field, value) in enumerate(examples):
            with self.subTest(field=field):
                source = f'{field} = "{value}"'
                path = self.project / f"literal{i}.txt"
                path.write_text(source, encoding="utf-8")
                self.assertIn(path, self.duo.scan([self.project])[0])
                self.assertEqual(self.duo.redact(source), f'{field} = "[已遮蔽]"')

    def test_placeholder_joined_to_more_text_blocks_the_file(self):
        for i, source in enumerate((
                'api_key = "YOUR_API_KEY" "ZtPrVNoFqRlsWuid!"',
                'password = "xxxxxxxx" + "TeaF0rest!85"',
                'password = "xxxxxxxx" +\n    "TeaF0rest!85"',
                'password = "xxxxxxxx"\n    + "TeaF0rest!85"',
                'login(password="xxxxxxxx"  # note\n      "TeaF0rest!85")',
                'login(password="xxxxxxxx"\n\n      # note\n      "TeaF0rest!85")',
                'password = "xxxxxxxx" // note\n    + "TeaF0rest!85"',
                'login(password="xxxxxxxx"\r\n      "TeaF0rest!85")',
                'login(password="xxxxxxxx"\n      f"TeaF0rest!85")',
                'login(password="xxxxxxxx"\n      u8R"(TeaF0rest!85)")',
                'login(password="xxxxxxxx"\n      /* note */\n      "TeaF0rest!85")',
                'login(password="xxxxxxxx"\n      -- note\n      "TeaF0rest!85")',
                'login(password="xxxxxxxx"' + "\n" * 60 + '      "TeaF0rest!85")',
                'login(password="xxxxxxxx"\n' + "# note\n" * 60 + '      "TeaF0rest!85")',
                'login(password="xxxxxxxx"\n      or "TeaF0rest!85")',
                'password = "xxxxxxxx"\n    || "TeaF0rest!85"',
                'password = "xxxxxxxx" +\n    $"TeaF0rest!85"',
                'password = "xxxxxxxx"\n    ("TeaF0rest!85")',
                'login(password="xxxxxxxx"\n      /* note */ + "TeaF0rest!85")',
                'PASSWORD="xxxxxxxx"#TeaF0rest!85',
                'PASSWORD="xxxxxxxx"//TeaF0rest!85',
                'PASSWORD="xxxxxxxx",TeaF0rest!85',
                'PASSWORD="xxxxxxxx"}TeaF0rest!85',
                'password = "xxxxxxxx" #' + "a" * 300 + '\n    "TeaF0rest!85"',
                ' login(password="xxxxxxxx"\n-  )\n+  "TeaF0rest!85")',
                'password="xxxxxxxx",x=TeaF0rest!85',
                'password="xxxxxxxx",x:TeaF0rest!85',
                '$password="xxxxxxxx"`\n  +"TeaF0rest!85"',
                'login(password="xxxxxxxx"\n  [0:]+"TeaF0rest!85")',
                'login(password="xxxxxxxx"\n  [x]\n\n  +"TeaF0rest!85")',
                'login(password="xxxxxxxx" // x\u2028  +"TeaF0rest!85")',
                'login(password="xxxxxxxx"\n  #' + "a" * 201 + '\n  "TeaF0rest!85")',
                'login(password="xxxxxxxx"\n  if test else "TeaF0rest!85")',
                'login(password="xxxxxxxx"\n  if (test) else "TeaF0rest!85")',
                'password="xxxxxxxx",]TeaF0rest!85',
                "password=\"xxxxxxxx\"}'!TeaF0rest!85'",
                'mysql --password="xxxxxxxx">TeaF0rest!85',
                'mysql --password="xxxxxxxx"` TeaF0rest!85',
                '[db]\npassword="xxxxxxxx";TeaF0rest!85',
                '[db]\npassword="xxxxxxxx"\n  key=TeaF0rest!85',
                '[db]\npassword="xxxxxxxx",\n  TeaF0rest!85',
                '$password="xxxxxxxx",\n"TeaF0rest!85"',
                'login(\npassword="xxxxxxxx"\n[i][i]+"TeaF0rest!85")',
                'login(\npassword="xxxxxxxx"\n[i]\n[i]\n+"TeaF0rest!85")',
                'password="xxxxxxxx "TeaF0rest!85',
                '[db]\n\tpassword="xxxxxxxx" //TeaF0rest!85',
                '[db]\npassword="xxxxxxxx" # TeaF0rest!85',
                '[db]\npassword="xxxxxxxx"\n  //TeaF0rest!85',
                '[db]\npassword="xxxxxxxx";\n\u3000TeaF0rest!85',
                '[db]\n\tpassword="xxxxxxxx"\n  [0TeaF0rest!85]',
                '- password="xxxxxxxx"\n  [0TeaF0rest!85]',
                '[db]\npassword="xxxxxxxx"\n# note\n  TeaF0rest!85',
                '$password="xxxxxxxx",\n$local:p -join ""  # TeaF0rest!85',
                '[db]\npassword="xxxxxxxx";\n;\n  TeaF0rest!85',
                '[db]\npassword="xxxxxxxx"\n; note\n  TeaF0rest!85',
                'password="xxxxxxxx"\nTEXT("TeaF0rest!85");',
                'password="xxxxxxxx"\n密("TeaF0rest!85");',
                '$password="xxxxxxxx",\n密TeaF0rest!85',
                '[db]\npassword="xxxxxxxx"\n  密TeaF0rest!85',
                '-\n  password="xxxxxxxx"\n  [TeaF0rest85]\n  [P5]',
                'password="xxxxxxxx"\n' + " " * 2001 + "TeaF0rest!85",
                'password="xxxxxxxx"' + "\n" * 2001 + "TeaF0rest!85",
                'curl -H "api-key":"xxxxxxxx","TeaF0rest!85"',
                json.dumps({"code": "login(password='xxxxxxxx' 'TeaF0rest!85')"}),
                json.dumps({"code": 'login(password="xxxxxxxx" "TeaF0rest!85")'}).replace('\\"', "'"),
                "password: 'your-token-here''S3crEt99!'",
                "PASSWORD='********'Raven7!",
                'password = "********" or "TeaF0rest!85"')):
            with self.subTest(source=source):
                path = self.project / f"joined{i}.txt"
                path.write_bytes(source.encode("utf-8"))
                self.assertIn(path, self.duo.scan([self.project])[0])

    def test_git_project_only_blocks_the_hardcoded_key(self):
        self.git("init", "-q")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "--allow-empty", "-qm", "base")
        normal = self.project / "login.py"
        hardcoded = self.project / "config.py"
        key = "sk-ant-api03-" + "abcdefghijklmnopqrstuv"
        normal.write_text("def login(password: str):\n    pass\n", encoding="utf-8")
        hardcoded.write_text(f'API_KEY = "{key}"\n', encoding="utf-8")
        self.git("add", "login.py", "config.py")
        request = self.ask()
        deny = request["settings"]["permissions"]["deny"]
        dynamic = [rule for rule in deny if not rule.startswith("Read(//**/")]
        self.assertEqual(dynamic, [self.duo.read_rule(hardcoded)])
        self.assertNotIn(self.duo.read_rule(normal), deny)
        prompt = request["input"]
        self.assertIn("+def login(password: str):", prompt)
        self.assertIn('+API_KEY = "[已遮蔽]"', prompt)
        self.assertNotIn(key, prompt)
        self.assertIn(f"本輪禁止讀取 {hardcoded}", prompt)
        self.assertNotIn(f"本輪禁止讀取 {normal}", prompt)

    def test_scan_denies_only_current_hits_and_reports_limits(self):
        target = self.project / "data A.txt"
        target.write_text(TOKEN)
        for name in (".git", "node_modules", ".venv", "venv"):
            directory = self.project / name
            directory.mkdir()
            (directory / "skip.txt").write_text(TOKEN)
        (self.project / "large").write_bytes(TOKEN.encode() + b"z" * 1_048_576)
        (self.project / "binary").write_bytes(b"\0" + TOKEN.encode())
        request = self.ask()
        deny = request["settings"]["permissions"]["deny"]
        self.assertIn(self.duo.read_rule(target), deny)
        self.assertIn("data A.txt", request["input"])
        self.assertNotIn(TOKEN, request["input"])
        self.assertNotRegex(" ".join(deny), "skip.txt|/large|/binary")
        target.write_text("clean")
        self.assertNotIn(self.duo.read_rule(target), self.ask()["settings"]["permissions"]["deny"])
        with patch.object(self.duo, "MAX_FILES", 1):
            self.assertIn("掃描未完成", self.ask()["input"])
        with patch.object(self.duo, "SCAN_SECONDS", 0):
            self.assertIn("掃描未完成", self.ask()["input"])

    def test_git_diff_includes_staged_unstaged_and_untracked_names(self):
        path = self.init_repo()
        path.write_text("staged " + TOKEN + "\n", encoding="utf-8")
        self.git("add", "tracked.txt")
        with path.open("a", encoding="utf-8") as output:
            output.write("unstaged\n")
        (self.project / "新檔案.txt").write_text("private contents")
        prompt = self.ask()["input"]
        for item in ("git diff HEAD", "-original", "+staged [已遮蔽]", "+unstaged", "新檔案.txt"):
            self.assertIn(item, prompt)
        self.assertNotIn(TOKEN, prompt)
        self.assertNotIn("private contents", prompt)

    def test_git_stat_over_byte_limit_and_subdirectory_scope(self):
        path = self.init_repo()
        path.write_text("外" * 70_000, encoding="utf-8")
        sub = self.project / "sub"
        sub.mkdir()
        (sub / "new.txt").write_text("new")
        prompt = self.ask()["input"]
        self.assertIn("git diff --stat", prompt)
        self.assertIn("tracked.txt", prompt)
        self.assertIn("sub/new.txt", prompt)
        self.assertNotIn("外" * 10, prompt)
        self.submit("切換資料夾", sub)
        prompt = self.ask()["input"]
        self.assertIn("new.txt", prompt)
        self.assertNotIn("tracked.txt", prompt)

    def test_history_limits_favor_recent_and_show_old_headings(self):
        self.submit("older " + "x" * 30_000)
        self.submit("最新原話")
        log = self.folder / "rounds.jsonl"
        self.duo.append_record(log, brief="舊提案" + "x" * 30_000 + "舊尾端",
                               answer="舊回應" + "y" * 30_000)
        self.duo.append_record(log, brief="新提案", answer="z" * 1500 + "最新回應尾端")
        prompt = self.ask()["input"]
        for item in ("最新原話", "舊提案", "舊回應", "新提案", "最新回應尾端", "節錄", "省略"):
            self.assertIn(item, prompt)
        for item in ("older", "暗號青梅", "舊尾端"):
            self.assertNotIn(item, prompt)
        self.duo.append_record(log, brief="最新", answer="a" * 59_900 + "保留尾端")
        recent = self.duo.history(log, 60_000, rounds=True)
        self.assertLessEqual(len(recent), 60_000)
        self.assertIn("保留尾端", recent)
        self.assertLessEqual(len(self.duo.history(self.folder / "messages.jsonl", 30_000)), 30_000)

    def test_redirected_desktop_is_excluded(self):
        with patch.object(self.duo, "desktop_path", return_value=self.project):
            self.assertIsNone(self.duo.project_path(self.project))

    def test_no_project_can_see_only_the_work_subfolder(self):
        self.submit("無專案", self.home)
        draft = self.work / "v1.txt"
        draft.write_text(TOKEN)
        request = self.ask()
        self.assertEqual(Path(request["cwd"]), self.work)
        args = request["args"]
        self.assertEqual(Path(args[args.index("--add-dir") + 1]), self.work)
        self.assertIn(self.duo.read_rule(draft), request["settings"]["permissions"]["deny"])
        self.assertNotIn(TOKEN, request["input"])

    def test_reopening_does_not_retain_an_in_flight_reply(self):
        def close_and_reopen(*args):
            self.submit("關閉雙重 AI協作")
            self.submit("$duo 新任務")
            return {"mode": "claude", "answer": "舊回覆"}

        # A filesystem can immediately recycle the old log's file number.
        with patch.object(self.duo, "consult", close_and_reopen), patch.object(
                os.path, "samestat", return_value=True):
            self.call("ask", "舊任務")
        self.assertEqual((self.folder / "rounds.jsonl").read_bytes(), b"")
        self.assertNotIn("舊任務", self.ask()["input"])

    def test_closing_during_ask_never_recreates_the_session(self):
        def close(*args):
            self.call("off", "")
            return {"mode": "claude", "answer": "舊回覆"}

        with patch.object(self.duo, "consult", close):
            self.call("ask", "舊任務")
        self.assertFalse(self.folder.exists())

    def test_old_keys_are_redacted_again_before_attaching(self):
        log = self.folder / "rounds.jsonl"
        log.write_text(json.dumps({"brief": TOKEN, "answer": "token=Bearer " + TOKEN}) + "\n")
        text = self.ask()["input"]
        self.assertNotIn(TOKEN, text)
        self.assertIn("token=Bearer [已遮蔽]", text)

    def test_giant_round_stays_bounded_and_preserves_both_openings(self):
        log = self.folder / "rounds.jsonl"
        self.duo.append_record(log, brief="brief" + "x" * 80_000, answer="answer" + "y" * 80_000)
        result = self.duo.history(log, 60_000, rounds=True)
        self.assertLessEqual(len(result), 60_000)
        for item in ("brief", "answer", "省略"):
            self.assertIn(item, result)

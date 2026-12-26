"""Black-box tests of the per-thread switch, using only temporary profiles."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from uuid import uuid4


SKILL = Path(__file__).resolve().parents[1] / "skill"
SCRIPT = SKILL / "scripts" / "duo.py"


class ThreadStateTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name).resolve()
        self.home = root / "使用者"
        self.desktop = self.home / "Desktop"
        self.project = self.desktop / "測試 project"
        self.project.mkdir(parents=True)
        self.thread = str(uuid4())
        self.state = self.home / ".duo" / self.thread
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                        LOCALAPPDATA=str(root / "Local"), APPDATA=str(root / "Roaming"),
                        CODEX_HOME=str(self.home / ".codex"), CODEX_THREAD_ID=self.thread,
                        TEMP=str(root), TMP=str(root))

    def cli(self, action, data=""):
        proc = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-B", SCRIPT, action],
            cwd=self.home, env=self.env, input=data, encoding="utf-8",
            capture_output=True, timeout=10,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout) if proc.stdout.strip() else None

    def submit(self, prompt, cwd=None):
        event = {"hook_event_name": "UserPromptSubmit", "session_id": self.thread,
                 "prompt": prompt, "cwd": str(cwd or self.project),
                 "transcript_path": str(self.home / "transcript.jsonl")}
        return self.cli("hook", json.dumps(event, ensure_ascii=False))

    def prompts(self):
        lines = (self.state / "messages.jsonl").read_text(encoding="utf-8").splitlines()
        return [json.loads(line)["prompt"] for line in lines]

    def test_only_explicit_invocation_activates(self):
        for prompt in ("請解釋 $duo", "$duopoly", "$duo status", "$duo off"):
            self.submit(prompt)
            self.assertFalse(self.state.exists(), prompt)
        self.assertFalse(self.cli("status")["active"])
        self.assertEqual(self.cli("ask", "不可傳送")["mode"], "codex-only")
        self.assertFalse(self.state.exists())

    def test_hook_records_exact_prompts_and_latest_cwd(self):
        (self.home / "transcript.jsonl").write_text('{"text":"前次對話"}', encoding="utf-8")
        first = '$duo\n請保留 "引號"、空格與換行。  '
        context = self.submit(first)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("work", context)
        self.assertNotIn("去識別摘要", context)
        self.assertEqual(Path(self.cli("status")["project"]), self.project)
        second = "  改成三段，文中提到「關閉雙重 AI協作」。"
        self.submit(second, self.desktop)
        self.assertIsNone(self.cli("status")["project"])
        self.assertEqual(self.prompts(), [first, second])
        self.assertNotIn("前次對話", (self.state / "messages.jsonl").read_text(encoding="utf-8"))

    def test_menu_on_backfills_only_empty_log(self):
        token = "sk-ant-" + "x" * 32
        status = self.cli("on", f"第一則 {token}")
        self.assertTrue(status["active"])
        self.assertEqual(Path(status["work"]), self.state / "work")
        self.assertTrue((self.state / "work").is_dir())
        self.cli("on", "不應重複補記")
        self.assertEqual(self.prompts(), ["第一則 [已遮蔽]"])

    def test_only_reopening_creates_a_new_folder(self):
        self.submit("$duo 開始")
        first = self.state.stat().st_ino
        self.submit("繼續")
        self.cli("status")
        self.cli("on", "重複啟用")
        self.assertEqual(self.state.stat().st_ino, first)
        self.cli("off")
        self.assertFalse(self.state.exists())
        self.cli("on", "重新開啟")
        self.assertNotEqual(self.state.stat().st_ino, first)
        self.assertEqual(self.prompts(), ["重新開啟"])

    def test_state_from_an_older_version_keeps_its_history(self):
        (self.state / "work").mkdir(parents=True)
        logs = {"messages.jsonl": '{"prompt":"原話"}\n', "session_id.txt": "代號",
                "rounds.jsonl": '{"brief":"簡報","answer":"回覆"}\n'}
        for name, contents in logs.items():
            (self.state / name).write_text(contents, encoding="utf-8")
        self.assertTrue(self.cli("status")["active"])
        for name, contents in logs.items():
            self.assertEqual((self.state / name).read_text(encoding="utf-8"), contents)
        self.assertFalse(self.cli("off")["active"])
        self.assertFalse(self.state.exists())

    def test_hook_masks_keys_before_writing(self):
        prefixes = ["sk-", "sk-ant-", "ghp_", "gho_", "ghu_", "ghs_", "ghr_", "github_pat_"]
        tokens = [prefix + "A" * 36 for prefix in prefixes]
        self.submit("$duo " + " ".join(tokens))
        self.cli("on", "不應覆寫 hook 原話")
        self.assertEqual(self.prompts(), ["$duo " + " ".join(["[已遮蔽]"] * len(tokens))])
        raw = (self.state / "messages.jsonl").read_text(encoding="utf-8")
        for key in tokens:
            self.assertNotIn(key, raw)

    def test_broad_directories_are_never_projects(self):
        other = self.state.parent / str(uuid4())
        other.mkdir(parents=True)
        for cwd in (self.home, self.desktop, self.home.parent, self.home.anchor,
                    self.state.parent, self.state, other):
            with self.subTest(cwd=cwd):
                self.submit("$duo", cwd)
                status = self.cli("status")
                self.assertTrue(status["active"])
                self.assertIsNone(status["project"])
        self.submit("回到專案", self.project)
        self.assertEqual(Path(self.cli("status")["project"]), self.project)

    def test_off_removes_all_files_only_for_current_thread(self):
        other = self.state.parent / str(uuid4())
        other.mkdir(parents=True)
        (other / "messages.jsonl").touch()
        for command in ("關閉雙重 AI協作", "$duo off", "off"):
            with self.subTest(command=command):
                self.submit("$duo 開始")
                (self.state / "work" / "draft.txt").write_text("draft")
                (self.state / "rounds.jsonl").write_text("{}\n")
                if command == "off":
                    self.assertFalse(self.cli("off")["active"])
                else:
                    self.submit(command)
                self.assertFalse(self.state.exists())
                self.submit("下一個任務")
                self.assertEqual(self.cli("ask", "不可傳送")["mode"], "codex-only")
                self.assertFalse(self.state.exists())
                self.assertTrue(other.is_dir())

    def test_cleanup_preserves_current_and_recent_threads(self):
        expired = self.state.parent / str(uuid4())
        recent = self.state.parent / str(uuid4())
        edited = self.state.parent / str(uuid4())
        unrelated = self.state.parent / "other"
        for path, age in ((expired, 8), (recent, 6), (edited, 8), (self.state, 8), (unrelated, 8)):
            path.mkdir(parents=True)
            log = path / "messages.jsonl"
            log.touch()
            stamp = time.time() - age * 86400
            for item in (log, path):
                os.utime(item, (stamp, stamp))
        (edited / "messages.jsonl").touch()
        marker = self.state.parent / f"{uuid4()}.1.off"
        marker.touch()
        os.utime(marker, (time.time() - 8 * 86400,) * 2)
        self.assertTrue(self.cli("status")["active"])
        self.assertTrue(marker.exists())
        self.assertFalse(expired.exists())
        self.assertTrue(recent.is_dir())
        self.assertTrue(edited.is_dir())
        self.assertTrue(unrelated.is_dir())

    def test_legacy_markers_migrate_without_losing_first_prompt(self):
        legacy = self.home / ".codex" / "duo" / "active"
        legacy.mkdir(parents=True)
        threads = [self.thread, str(uuid4()), str(uuid4())]
        for thread in threads:
            (legacy / thread).touch()
        self.submit("舊對話的新任務")
        for thread in threads:
            self.assertTrue((self.state.parent / thread / "work").is_dir())
        self.assertFalse(legacy.exists())
        self.assertTrue(self.cli("status")["active"])
        self.assertEqual(self.prompts(), ["舊對話的新任務"])

    def test_the_first_command_of_any_kind_converts_all_old_markers(self):
        legacy = self.home / ".codex" / "duo" / "active"
        legacy.mkdir(parents=True)
        self.assertFalse(self.cli("status")["active"])
        self.assertFalse(legacy.exists())  # an empty one is only removed
        for command in ("status", "off", "message"):
            with self.subTest(command=command):
                legacy.mkdir(parents=True)
                other = str(uuid4())
                for thread in (self.thread, other):
                    (legacy / thread).touch()
                shutil.rmtree(self.state.parent, ignore_errors=True)
                if command == "message":
                    self.submit("只轉換")
                else:
                    self.assertEqual(self.cli(command)["active"], command == "status")
                self.assertTrue((self.state.parent / other / "work").is_dir())
                self.assertFalse(legacy.exists())

    def test_no_private_mode_or_transcript_reader(self):
        for path in (SCRIPT, SKILL / "SKILL.md", SKILL / "references" / "setup.md"):
            source = path.read_text(encoding="utf-8")
            self.assertNotIn("保密模式", source)
            self.assertNotIn("去識別摘要", source)
        self.assertNotIn("transcript_path", SCRIPT.read_text(encoding="utf-8"))

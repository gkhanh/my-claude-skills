"""Runs the real installer for this operating system against a temporary folder."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if os.name == "nt":
    INSTALL = [shutil.which("pwsh") or "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
               "-File", str(ROOT / "install.ps1")]
else:
    INSTALL = ["bash", str(ROOT / "install.sh")]


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "claude home"
        (self.home / "skills/git-workflow").mkdir(parents=True)
        (self.home / "CLAUDE.md").write_text("old rules", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def install(self):
        subprocess.run(INSTALL, env={**os.environ, "CLAUDE_HOME": str(self.home)},
                       check=True, capture_output=True)

    def test_installs_twice_and_keeps_a_backup(self):
        self.install()
        self.install()
        self.assertEqual((ROOT / "global/CLAUDE.md").read_bytes(),
                         (self.home / "CLAUDE.md").read_bytes())
        installed = sorted(p.name for p in (self.home / "skills").iterdir())
        self.assertEqual(sorted(p.name for p in (ROOT / "skills").iterdir()), installed)
        for name in installed:
            self.assertTrue((self.home / "skills" / name / "SKILL.md").is_file())
        backups = [p.read_text(encoding="utf-8") for p in self.home.glob("backup-*/CLAUDE.md")]
        self.assertIn("old rules", backups)


if __name__ == "__main__":
    unittest.main()

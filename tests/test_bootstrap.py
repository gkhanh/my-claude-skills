"""Run: python3 -m unittest discover -s tests"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/project-bootstrap/scripts/bootstrap.py"


class BootstrapTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, path, text=""):
        f = self.repo / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")

    def run_script(self, *extra):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), str(self.repo), "--type", "web", *extra],
            capture_output=True, encoding="utf-8", check=True,
        ).stdout

    def test_never_overwrites_existing_files(self):
        self.put("README.md", "mine\n")
        self.run_script()
        self.assertEqual("mine\n", (self.repo / "README.md").read_text(encoding="utf-8"))

    def test_dot_claude_claude_md_counts_as_the_repo_claude_md(self):
        self.put(".claude/CLAUDE.md", "rules\n")
        self.run_script()
        self.assertFalse((self.repo / "CLAUDE.md").exists())

    def test_existing_adr_folder_is_reused_and_linked(self):
        self.put("docs/adr/001-x.md", "# x\n")
        self.run_script()
        self.assertFalse((self.repo / "docs/decisions").exists())
        readme = (self.repo / "README.md").read_text(encoding="utf-8")
        self.assertIn("docs/adr/", readme)
        self.assertNotIn("docs/decisions", readme)

    def test_gradle_multi_project_is_one_ci_job(self):
        self.put("settings.gradle")
        self.put("build.gradle")
        self.put("gradlew")
        self.put("buildSrc/build.gradle")
        self.put("buildSrc/settings.gradle")
        self.put("services/api/build.gradle")
        out = self.run_script()
        self.assertIn("Detected buildable parts: java-gradle in .\n", out)

    def test_maven_multi_module_is_one_ci_job(self):
        self.put("pom.xml", "<modules><module>common</module></modules>")
        self.put("mvnw")
        self.put("common/pom.xml", "<project/>")
        out = self.run_script()
        self.assertIn("Detected buildable parts: java-maven in .\n", out)

    def test_nested_build_with_its_own_wrapper_is_kept(self):
        self.put("settings.gradle")
        self.put("build.gradle")
        self.put("tools/gen/build.gradle")
        self.put("tools/gen/gradlew")
        out = self.run_script()
        self.assertIn("java-gradle in tools/gen", out)

    def test_tests_inside_modules_are_found(self):
        self.put("settings.gradle")
        self.put("build.gradle")
        self.put("services/api/src/test/java/ApiTest.java")
        out = self.run_script()
        self.assertNotIn("no src/test", out)

    def test_requirements_txt_backend_gets_a_ci_job(self):
        self.put("app/backend/requirements.txt", "flask\n")
        self.put("app/backend/tests/test_x.py")
        self.put("app/frontend/package.json", "{}")
        out = self.run_script()
        self.assertIn("python-requirements in app/backend", out)
        ci = (self.repo / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn("working-directory: app/backend", ci)
        self.assertIn("pip install -r requirements.txt", ci)

    def test_pyproject_wins_over_requirements_txt(self):
        self.put("pyproject.toml")
        self.put("requirements.txt")
        out = self.run_script()
        self.assertIn("Detected buildable parts: python in .\n", out)

    def test_non_ascii_text_survives_on_every_os(self):
        self.run_script()
        readme = (self.repo / "README.md").read_text(encoding="utf-8")
        workflow = (self.repo / "docs/workflow.md").read_text(encoding="utf-8")
        self.assertIn("\u2014", readme + workflow)

    def test_generated_ci_limits_the_whole_header_line(self):
        out_dir = self.run_script()
        ci = (self.repo / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn("length($0) > 72", ci)


if __name__ == "__main__":
    unittest.main()

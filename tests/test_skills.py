"""Checks that every skill is well formed."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())


def read(path):
    return path.read_text(encoding="utf-8")


class SkillsTest(unittest.TestCase):
    def test_header_and_length(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                match = re.match(r"^---\n(.*?)\n---\n(.*)$", read(skill / "SKILL.md"), re.S)
                self.assertIsNotNone(match, "missing header")
                header = dict(line.split(": ", 1) for line in match.group(1).splitlines())
                self.assertEqual(skill.name, header["name"])
                self.assertNotIn(": ", header["description"], "breaks YAML")
                self.assertLess(len(match.group(2).splitlines()), 150)

    def test_referenced_files_exist(self):
        for skill in SKILLS:
            text = read(skill / "SKILL.md")
            for ref in re.findall(r"(?:references|assets|scripts)/[\w./-]*", text):
                with self.subTest(skill=skill.name, ref=ref):
                    self.assertTrue((skill / ref.rstrip(".")).exists())

    def test_references_do_not_point_to_each_other(self):
        for skill in SKILLS:
            refs = list(skill.glob("references/*.md"))
            for ref in refs:
                for other in refs:
                    if other != ref:
                        with self.subTest(ref=ref.name, other=other.name):
                            self.assertNotIn(other.name, read(ref))

    def test_global_rules_name_every_skill(self):
        rules = read(ROOT / "global/CLAUDE.md")
        for skill in SKILLS:
            self.assertIn(f"`{skill.name}`", rules)


if __name__ == "__main__":
    unittest.main()

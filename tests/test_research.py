"""Offline checks of the eight independently installable skills."""
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("research", "learn", "dev", "fix", "review", "prompt", "pm", "design")


class ResearchPolicy(unittest.TestCase):
    def test_standalone_skills(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                folder = ROOT / "skills" / name
                doc = (folder / "SKILL.md").read_text(encoding="utf-8")
                header = doc.split("\n---\n", 1)[0].splitlines()
                self.assertIn(f"name: {name}", header)
                self.assertTrue(any(line.startswith("description: ") for line in header))
                self.assertRegex(doc, r"按需(?:查证|调研|选择证据)")
                self.assertIn("脱敏", doc)
                self.assertRegex(doc, r"访问范围|访问限制|联网限制|来源限制")
                for target in re.findall(r"\]\(([^)#]+)", doc):
                    if "://" not in target:
                        ref = (folder / target).resolve()
                        self.assertIn(folder.resolve(), ref.parents)
                        self.assertTrue(ref.is_file(), target)

    def test_sources_remain_available_on_demand(self):
        for path in (ROOT / "README.md", ROOT / "skills/research/SKILL.md"):
            with self.subTest(path=path):
                doc = path.read_text(encoding="utf-8")
                self.assertEqual(set(re.findall(r"\bP[0-3]\b", doc)), {"P0", "P1", "P2", "P3"})
                self.assertIn("按需", doc)
                self.assertRegex(doc, r"证据.*(停止|无需继续)")

    def test_obsolete_requirements_do_not_return_in_references(self):
        paths = [ROOT / "README.md"]
        for name in SKILLS:
            paths.extend((ROOT / "skills" / name).rglob("*.md"))
        for path in paths:
            with self.subTest(path=path):
                doc = path.read_text(encoding="utf-8")
                self.assertNotRegex(doc, (
                    r"四层调研（必做）|必须逐层检索|不得提前停止|每层至少实际检索一次|"
                    r"每道面试题都要|四层调研始终必做|先查完 P0|逐题简列|简列四层|"
                    r"all four evidence layers|give the P0–P3 findings|"
                    r"默认按.*九分标准|以「怎么验收」结尾"
                ))


if __name__ == "__main__":
    unittest.main()

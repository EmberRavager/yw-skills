"""Run with python3 tests/test_research.py. No model or network required."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"research", "learn", "dev", "fix", "review", "prompt", "pm", "design"}
HEADING = "## 四层调研（必做）"


class ResearchPolicy(unittest.TestCase):
    def test_skill_instructions(self):
        # Also check skills added after this list was written.
        names = SKILLS | {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        for name in sorted(names):
            with self.subTest(skill=name):
                path = ROOT / "skills" / name / "SKILL.md"
                doc = path.read_text(encoding="utf-8")
                header = doc.split("\n---\n", 1)[0].splitlines()
                self.assertIn(f"name: {name}", header)
                self.assertEqual(doc.count(HEADING), 1)
                before, after = doc.split(HEADING)
                self.assertNotIn("\n## ", before, "Research must precede execution")
                policy = after.split("\n## ", 1)[0]
                layers = re.findall(r"^- (P[0-3]) +\S.+$", policy, re.MULTILINE)
                self.assertEqual(layers, ["P0", "P1", "P2", "P3"])
                statuses = re.findall(r"^- \*\*(.+?)\*\* \S.+$", policy, re.MULTILINE)
                self.assertEqual(statuses, ["已核对", "未找到", "受限"])
                for rule in ("必须逐层检索", "每层至少实际检索一次", "打开原文",
                             "不得提前停止", "未检索的先补查", "不得编造"):
                    self.assertIn(rule, policy)
                self.assertNotRegex(doc, r"按相关性选用|证据足够就停止|仅性能或算法争议补|证据够用就停")
                # A single installed directory must contain its own references.
                for target in re.findall(r"\]\(([^)#]+)", doc):
                    if "://" not in target:
                        self.assertNotIn("..", Path(target).parts)
                        ref = (path.parent / target).resolve()
                        self.assertIn(path.parent.resolve(), ref.parents)
                        self.assertTrue(ref.is_file(), target)

    def test_readme(self):
        doc = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("证据够用就停", doc)
        for status in ("已核对", "未找到", "受限"):
            self.assertIn(status, doc)


if __name__ == "__main__":
    unittest.main()

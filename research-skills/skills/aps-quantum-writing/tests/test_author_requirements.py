"""Protect author decisions independently of examples and mutable workflows.

Only change the expected digest after an explicitly approved change to the
protected text and review of the associated acceptance cases. This does not
test the scientific quality of an actual manuscript or rendering.
"""
import hashlib
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / "references/author-requirements.md"
EXPECTED = "2446ac2cdc44e3ed1ac4c6e67f0fe3b3524906d09ae7f8714f900a96c7f0181b"


def intact(document):
    normalized = " ".join(document.split()).encode("utf-8")
    return hashlib.sha256(normalized).hexdigest() == EXPECTED


class AuthorRequirementsTests(unittest.TestCase):
    def test_protected_scope_and_integrity(self):
        rules = RULES.read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^- \*\*(\d+)\*\* ", rules, re.M),
                         [f"{i:02d}" for i in range(1, 31)])
        self.assertTrue(intact(rules), "Review author approval and paired cases before revising the protected text.")
        for branch in ("SKILL.md", "references/branch-writing.md",
                       "references/branch-figures.md", "references/abstract-narrative.md"):
            with self.subTest(branch=branch):
                self.assertIn("author-requirements.md", (ROOT / branch).read_text(encoding="utf-8"))


    def test_selection_is_binding(self):
        entry = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        protected = entry.split("## Hard requirements\n", 1)[1].split("## Procedures\n", 1)[0]
        selection = protected.split("### Selecting and drawing figures\n", 1)[1]
        self.assertEqual(hashlib.sha256(" ".join(selection.split()).encode("utf-8")).hexdigest(),
                         "da2625a1786fd06b559f653603f72754e8e7d23a88aaf1d1d78c20cc9019e65c",
                         "Check the approved panel selection, author choice and print requirements.")
        for relative, anchors in (
            ("branch-figures.md", ("## Choose by the physical question", "## Does this panel need a figure?",
                                    "## Inspect a sample figure", "## Check the finished figure")),
            ("branch-planning.md", ("## Choose figures and tables by section",)),
        ):
            branch = (ROOT / "references" / relative).read_text(encoding="utf-8")
            for anchor in anchors:
                self.assertIn(anchor, branch)

    def test_reflow_is_safe_but_a_weakened_limit_is_detected(self):
        rules = RULES.read_text(encoding="utf-8")
        self.assertTrue(intact(rules.replace(" ", "\n")))
        weaker = rules.replace("at most two numerical values", "a few numerical values")
        self.assertNotEqual(weaker, rules)
        self.assertFalse(intact(weaker))
        for rule in rules.splitlines():
            if rule.startswith("- **"):
                with self.subTest(rule=rule[4:6]):
                    self.assertFalse(intact(rules.replace(rule, "")))

    def test_every_item_has_both_an_accept_and_a_reject_case(self):
        seen = set()
        for line in (ROOT / "tests/author-requirements-cases.md").read_text(encoding="utf-8").splitlines():
            if not re.match(r"^\| \d", line):
                continue
            numbers, reject, accept = (v.strip() for v in line.strip("|").split("|"))
            self.assertTrue(reject and accept and reject != accept)
            seen.update(int(n) for n in numbers.split(","))
        self.assertEqual(seen, set(range(1, 31)))


if __name__ == "__main__":
    unittest.main()

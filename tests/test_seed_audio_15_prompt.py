import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/seed-audio-15-prompt"


class SeedAudio15PromptTests(unittest.TestCase):
    def test_platform_and_reference_syntax_follow_the_selected_destination(self):
        skill = " ".join((BUNDLE / "SKILL.md").read_text().split()).lower()
        for platform in ("modelark", "lumina", "dreamina", "another destination"):
            self.assertIn(platform, skill)
        self.assertRegex(skill, r"preserve.{0,60}(?:chosen|selected) platform")
        self.assertRegex(skill, r"without selecting one|no default (?:platform|provider)")
        self.assertRegex(skill, r"only when the selected destination.{0,80}verified")
        self.assertRegex(skill, r"without verified syntax.{0,40}preserve supplied")
        for token in ("{{audio 1}}", "@audio2", "@\u97f3\u98911"):
            self.assertIn(token, skill)
        self.assertRegex(skill, r"known unnumbered.{0,100}`audio 1`")
        self.assertIn("invent no reference", skill)
        self.assertRegex(skill, r"never rewrite tags.{0,80}extraction quote anchors")
        for document in sorted(BUNDLE.rglob("*.md")):
            text = " ".join(document.read_text().split()).lower()
            with self.subTest(document=document.name):
                self.assertNotRegex(
                    text,
                    r"(?:write every audio reference as|normalize (?:optimizer output|"
                    r"audio references|controls|references) to)\s+`?@\u97f3\u9891",
                )

    def test_historical_limits_are_not_universal_prompt_constraints(self):
        rules = " ".join((BUNDLE / "references/api-rules.md").read_text().split()).lower()
        self.assertRegex(rules, r"historical (?:planning )?snapshot")
        self.assertRegex(rules, r"not universal (?:limits|constraints)")
        self.assertRegex(rules, r"only if.{0,60}explicitly selects.{0,60}profile")
        self.assertIn("verified destination limits", rules)
        for snapshot in (
            r"generation duration.{0,60}360 seconds",
            r"prompt.{0,40}10000 characters",
            r"audio references.{0,40}\b6\b",
            r"extraction outputs.{0,60}\b6\b",
        ):
            self.assertRegex(rules, snapshot)
        self.assertNotRegex(
            rules,
            r"must be within 360|provisionally organize at most 6|"
            r"this package's provisional checking ceiling|clarify more than 6",
        )

    def test_delivery_specs_are_preserved_without_invented_format_defaults(self):
        skill = " ".join((BUNDLE / "SKILL.md").read_text().split()).lower()
        self.assertRegex(skill, r"do not invent sample rate.{0,60}defaults")
        self.assertRegex(skill, r"preserve user-supplied.{0,80}delivery requirements")
        for document in sorted(BUNDLE.rglob("*.md")):
            text = " ".join(document.read_text().split()).lower()
            with self.subTest(document=document.name):
                self.assertNotRegex(
                    text,
                    r"audio specification: sample rate approximately 40|"
                    r"optional (?:approximately |generation cues.{0,30})?40[.]00"
                    r"\s*khz[/, ]+stereo",
                )

    def test_preservation_failure_cases_remain_explicit(self):
        rules = (BUNDLE / "references/api-rules.md").read_text()
        troubleshooting = (BUNDLE / "references/troubleshooting.md").read_text()
        for concept in (
            "Missing core content",
            "Hard timing conflict",
            "quote anchors",
            "do not silently drop reference seven",
            "locked punctuation",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept.lower(), troubleshooting.lower() + rules.lower())


if __name__ == "__main__":
    unittest.main()

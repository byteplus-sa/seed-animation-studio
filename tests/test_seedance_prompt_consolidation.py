import json
import unittest
from pathlib import Path

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
PROMPT = ROOT / ".agents/skills/seedance-prompt"


class SeedancePromptConsolidationTests(unittest.TestCase):
    def test_prompt_cases_distinguish_pinned_models_and_future_limits(self):
        cases = json.loads((PROMPT / "evals/evals.json").read_text())["evals"]
        for model in ("dreamina-seedance-2-6-261215", "dreamina-seedance-2-6-flash-261215",
                      "fixture-seedance-future-v1"):
            with self.subTest(model=model):
                self.assertTrue(any(model in case["prompt"] and case["expectations"] for case in cases))

    def test_general_entry_preserves_model_choice_for_edits_and_extensions(self):
        ui = YAML(typ="safe").load((PROMPT / "agents/openai.yaml").read_text())["interface"]
        for concept in ("selected", "model", "reference", "edit", "extension"):
            self.assertIn(concept, ui["default_prompt"])
        self.assertEqual((ROOT / ".claude/skills/seedance-prompt").resolve(), PROMPT)

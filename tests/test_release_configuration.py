from __future__ import annotations

import re
import unittest
from pathlib import Path

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/ci.yml"


class ReleaseConfigurationTests(unittest.TestCase):
    def workflow(self):
        self.assertTrue(WORKFLOW.is_file(), "The release needs a CI workflow")
        return YAML(typ="safe").load(WORKFLOW.read_text())

    def test_ci_is_read_only_and_runs_on_push_and_pull_request(self):
        workflow = self.workflow()
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        self.assertEqual(
            set(workflow["on"]), {"push", "pull_request", "workflow_dispatch"}
        )
        self.assertEqual(workflow["on"]["push"]["branches"], ["main"])

    def test_ci_actions_are_pinned_and_checkout_does_not_persist_credentials(self):
        workflow = self.workflow()
        for job in workflow["jobs"].values():
            self.assertGreater(job["timeout-minutes"], 0)
            for step in job["steps"]:
                action = step.get("uses")
                if action:
                    self.assertRegex(action, r"^[\w/-]+@[0-9a-f]{40}$")
                if action and action.startswith("actions/checkout@"):
                    self.assertIs(step["with"]["persist-credentials"], False)

    def test_renderer_runs_from_disposable_copy_and_audits_before_install(self):
        job = self.workflow()["jobs"]["renderer"]
        commands = [step["run"] for step in job["steps"] if "run" in step]
        self.assertTrue(any('cp -R .agents/skills/ricksclips-video/code "$RUNNER_TEMP/renderer"' in command for command in commands))
        steps = job["steps"]
        audit = next(index for index, step in enumerate(steps) if "npm audit" in step.get("run", ""))
        install = next(index for index, step in enumerate(steps) if "npm ci" in step.get("run", ""))
        self.assertLess(audit, install)
        self.assertIn("--ignore-scripts", steps[install]["run"])
        self.assertTrue(any("--frames=0-29" in command for command in commands))

    def test_ci_contains_no_generation_credentials_or_provider_jobs(self):
        self.workflow()
        text = WORKFLOW.read_text()
        self.assertNotIn("secrets.", text)
        self.assertNotIn("pull_request_target", text)
        self.assertNotRegex(text, r"(?m)^\s+continue-on-error:\s+true")
        self.assertNotIn("arkcli", text)
        self.assertNotRegex(text, r"seed3d\.sh\s+submit(?![^\n]*--dry-run)")

    def test_onboarding_and_licensing_are_discoverable(self):
        readme = (ROOT / "README.md").read_text()
        for relative in (
            "docs/GETTING_STARTED.md", "LICENSE", "THIRD_PARTY_NOTICES.md"
        ):
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())
                self.assertIn(f"]({relative})", readme)
        guide = (ROOT / "docs/GETTING_STARTED.md").read_text()
        for command in (
            "uv sync --locked", "workspace_preferences.py show",
            "story-short-voice", "ricksclips-video", "seed3d",
        ):
            self.assertIn(command, guide)
        self.assertNotRegex(guide, r"/Users/|/home/[^<]")

    def test_new_document_links_resolve_inside_checkout(self):
        for relative in ("docs/GETTING_STARTED.md", "THIRD_PARTY_NOTICES.md"):
            document = ROOT / relative
            self.assertTrue(document.is_file())
            for target in re.findall(r"\]\(([^)]+)\)", document.read_text()):
                if "://" in target or target.startswith("#"):
                    continue
                path = (document.parent / target.split("#")[0]).resolve()
                self.assertTrue(path.is_relative_to(ROOT))
                self.assertTrue(path.exists(), target)


if __name__ == "__main__":
    unittest.main()

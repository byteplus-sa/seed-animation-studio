from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / ".agents/AGENTS.md"


class ProjectInstructionTests(unittest.TestCase):
    def test_root_entrypoint_links_to_the_canonical_project_guide(self):
        text = (ROOT / "AGENTS.md").read_text()
        self.assertIn("](.agents/AGENTS.md)", text)
        for link in re.findall(r"\]\(([^)]+)\)", text):
            target, _, fragment = link.partition("#")
            path = ROOT / unquote(target)
            self.assertTrue(path.resolve().is_relative_to(ROOT))
            self.assertTrue(path.is_file(), target)
            if fragment:
                headings = {
                    heading.lower().replace(" ", "-")
                    for heading in re.findall(r"^## (.+)$", path.read_text(), re.MULTILINE)
                }
                self.assertIn(fragment, headings, link)

    def test_operational_contracts_are_directly_discoverable(self):
        links = set(re.findall(r"\]\(([^)#]+)", GUIDE.read_text()))
        for name in (
            "workspace-preferences.md",
            "generation-access.md",
            "production-brief.md",
            "production-policy.md",
            "production-versions.md",
            "production-development.md",
            "production-post.md",
            "production-deliverables.md",
            "seedance-execution-profiles.md",
            "performance-direction.md",
            "draft-promotion.md",
            "asset-naming.md",
        ):
            with self.subTest(contract=name):
                self.assertIn(f"contracts/{name}", links)

    def test_active_routing_names_only_installed_skills(self):
        text = GUIDE.read_text()
        match = re.search(
            r"## Capability Routing\n(.*?)(?=\n## |\Z)", text, re.DOTALL
        )
        if match is None:
            self.fail("The root navigation needs a routing section")
        rows = "\n".join(
            line for line in match.group(1).splitlines() if line.startswith("|")
        )
        routes = set(re.findall(r"`([a-z][a-z0-9-]*)`", rows))
        installed = set(
            json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"]
        )
        self.assertTrue({"film-production", "hyperframes", "setup", "update"} <= routes)
        self.assertFalse(routes - installed, sorted(routes - installed))

    def test_documented_local_script_paths_exist(self):
        paths = set(
            re.findall(
                r"\.agents/(?:scripts|skills|support)/[a-zA-Z0-9_./-]+\.(?:py|mjs)",
                GUIDE.read_text(),
            )
        )
        self.assertIn(".agents/scripts/studio_project.py", paths)
        self.assertIn(".agents/scripts/prepare_request.py", paths)
        for path in paths:
            with self.subTest(script=path):
                self.assertTrue((ROOT / path).is_file())


if __name__ == "__main__":
    unittest.main()

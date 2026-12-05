from __future__ import annotations

import hashlib
import importlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVISION = "439b98af08b04400f8fd8a8dd19cd773c0c96532"
BUNDLE = ".agents/skills/lemo-opuscar"
HASHES = {
    f"{BUNDLE}/SKILL.md":
        "17c2f1c2a337becf28ec1e23eec46b42a6f0ffa2691b40d8b97b35d043b79f65",
    f"{BUNDLE}/scripts/setup.sh":
        "6b5e39efe99e42d671edb365e11b89d065ccda7188a45e81fe5757f5f46661be",
    ".agents/support/lemo-opuscar/LICENSE":
        "07768caf240de25886f48e8053e384f2a7db40f331138671883d7b65f6758da7",
    ".agents/support/lemo-opuscar/LICENSES/MIT.txt":
        "b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5",
    ".agents/support/lemo-opuscar/LICENSES/CC-BY-NC-4.0.txt":
        "41003d4a74749c0220e33dd415042164b5a1093ed401f36277234f772d22d3d0",
}


class LemoOpuscarImportTests(unittest.TestCase):
    def test_complete_upstream_skill_is_installed_without_runtime_downloads(self):
        files = {
            str(path.relative_to(ROOT))
            for path in (ROOT / BUNDLE).rglob("*") if path.is_file()
        }
        self.assertEqual(files, {path for path in HASHES if path.startswith(BUNDLE)})
        alias = ROOT / ".claude/skills/lemo-opuscar"
        self.assertTrue(alias.is_symlink())
        self.assertEqual(alias.readlink(), Path("../../.agents/skills/lemo-opuscar"))
        self.assertEqual(alias.resolve(), ROOT / BUNDLE)

    def test_source_and_license_bytes_match_pinned_provenance_and_integrity(self):
        manifest = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        integrity = json.loads((ROOT / ".agents/catalog/integrity.json").read_text())
        for relative, digest in HASHES.items():
            with self.subTest(path=relative):
                path = ROOT / relative
                self.assertTrue(path.is_file())
                self.assertFalse(path.is_symlink())
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest)
                imported = manifest["imported_files"][relative]
                self.assertEqual(imported["source_repository"], "lemomo-ai/lemo-opuscar")
                self.assertEqual(imported["source_revision"], REVISION)
                self.assertEqual(imported["source_sha256"], digest)
                self.assertEqual(integrity["files"][relative], digest)

    def test_catalog_lock_and_frontmatter_are_consistent(self):
        scripts = str(ROOT / ".agents/scripts")
        sys.path.insert(0, scripts)
        self.addCleanup(sys.path.remove, scripts)
        validation = importlib.import_module("validate_workspace")
        metadata, errors = validation.validate_skill(ROOT / BUNDLE / "SKILL.md")
        self.assertEqual(errors, [])
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())
        entry = catalog["skills"]["lemo-opuscar"]
        self.assertEqual(entry["kind"], "vendored")
        self.assertEqual(entry["description"], metadata["description"])
        self.assertEqual(entry["source_revision"], REVISION)
        self.assertEqual(entry["upstream_hash"], HASHES[f"{BUNDLE}/SKILL.md"])
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]["lemo-opuscar"]
        self.assertEqual(lock["source"], "lemomo-ai/lemo-opuscar")
        self.assertEqual(lock["sourceType"], "github")
        self.assertEqual(lock["skillPath"], "plugin/skills/lemo-opuscar/SKILL.md")
        self.assertEqual(lock["computedHash"], entry["upstream_hash"])

    def test_bootstrap_script_parses_without_running_downloads_or_installs(self):
        result = subprocess.run(
            ["sh", "-n", str(ROOT / BUNDLE / "scripts/setup.sh")],
            capture_output=True, text=True, timeout=10, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_opt_in_contract_is_discoverable_and_does_not_add_a_runtime_profile(self):
        for relative in (
            ".agents/AGENTS.md", ".agents/contracts/routing.md",
            ".agents/contracts/workspace-scope.md", "README.md",
        ):
            with self.subTest(path=relative):
                self.assertIn("lemo-opuscar.md)", (ROOT / relative).read_text())
        contract = (ROOT / ".agents/contracts/lemo-opuscar.md").read_text()
        for phrase in (
            "explicit", "film-production", "LEMO_OPUSCAR_HOME",
            "projects/<production>/", "reset --hard", "prompt-only",
            "CC-BY-NC-4.0", "dependency", "audio", "not pinned",
        ):
            self.assertIn(phrase, contract)
        profiles = (ROOT / ".agents/catalog/production-profiles.json").read_text()
        self.assertNotIn("lemo-opuscar", profiles)


if __name__ == "__main__":
    unittest.main()

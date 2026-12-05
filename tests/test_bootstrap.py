from __future__ import annotations

import importlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "acting-direction",
    "blocking-map",
    "brief-intake",
    "editorial-review",
    "ffmpeg",
    "html-graphic-render",
    "hyperframes-animation",
    "hyperframes-audio",
    "hyperframes-core",
    "hyperframes-creative",
    "hyperframes-keyframes",
    "hyperframes-registry",
    "prompt-review",
    "scene-board-sheet",
    "scene-craft",
    "seed-tts-3",
    "seedance-camera-presets",
    "seedance-pacing-presets",
    "seedance-prompt",
    "seedance-prompt-25-dialogue",
    "seedance-shot-design",
    "seedream-edit",
    "seedream-prompt",
    "seedream-prop-asset",
    "seedream-storyboard",
    "series-continuity",
    "sound-post",
    "story-development",
    "subtitle-sidecars",
)


class AnimationBootstrapTests(unittest.TestCase):
    def test_only_the_selected_skills_are_discoverable(self):
        installed = {
            path.parent.name for path in (ROOT / ".agents/skills").glob("*/SKILL.md")
        }
        self.assertEqual(installed, set(SKILLS))

    def test_catalog_and_lock_match_the_selected_skills(self):
        for relative in (".agents/catalog/skills.json", "skills-lock.json"):
            with self.subTest(path=relative):
                document = json.loads((ROOT / relative).read_text())
                self.assertEqual(set(document["skills"]), set(SKILLS))

    def test_host_aliases_resolve_to_project_local_skills(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                alias = ROOT / ".claude/skills" / name
                self.assertTrue(alias.is_symlink())
                self.assertEqual(
                    alias.resolve(), (ROOT / ".agents/skills" / name).resolve()
                )

    def test_scope_does_not_claim_an_installed_production_orchestrator(self):
        scope = (ROOT / ".agents/contracts/workspace-scope.md").read_text()
        self.assertIn("No production orchestrator is installed", scope)
        self.assertIn("not installed", scope)
        self.assertNotIn("film-production", SKILLS)
        self.assertNotIn("general-video", SKILLS)
        self.assertNotIn("motion-graphics", SKILLS)

    def test_update_source_targets_animation_studio(self):
        source = json.loads(
            (ROOT / ".agents/contracts/update-source.json").read_text()
        )
        self.assertEqual(source["repository"], "byteplus-sa/seed-animation-studio")

    def test_migration_records_the_committed_source_and_allowlist(self):
        source = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        self.assertEqual(source["source_repository"], "byteplus-sa/seed-cinema-studio")
        self.assertEqual(
            source["source_revision"], "6c1e782a9f30855a8279a12b140237babb6d36b6"
        )
        self.assertEqual(set(source["skills"]), set(SKILLS))

    def test_shared_helpers_do_not_install_legacy_skills(self):
        self.assertTrue(
            (ROOT / ".agents/support/showcase-html/scripts/selection_service.py").is_file()
        )
        self.assertTrue(
            (ROOT / ".agents/support/subtitles/scripts/make_subtitles.py").is_file()
        )
        for name in ("showcase-html", "microdrama-subtitles"):
            self.assertFalse((ROOT / ".agents/skills" / name).exists())

    def test_subtitle_wrapper_works_outside_the_repository(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(ROOT / ".agents/skills/subtitle-sidecars/scripts/make_subtitles.py"),
                    "--help",
                ],
                cwd=directory,
                capture_output=True,
                text=True,
                timeout=20,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--language", result.stdout)

    def test_studio_selection_service_uses_the_support_directory(self):
        scripts = str(ROOT / ".agents/scripts")
        sys.path.insert(0, scripts)
        self.addCleanup(sys.path.remove, scripts)
        studio = importlib.import_module("studio_project")
        service = studio.selection_service()
        self.assertEqual(
            Path(service.__file__).resolve(),
            ROOT / ".agents/support/showcase-html/scripts/selection_service.py",
        )

    def test_support_hashes_detect_changed_shared_implementation(self):
        scripts = str(ROOT / ".agents/scripts")
        sys.path.insert(0, scripts)
        self.addCleanup(sys.path.remove, scripts)
        validation = importlib.import_module("validate_workspace")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            relative = ".agents/support/example/helper.py"
            helper = root / relative
            helper.parent.mkdir(parents=True)
            helper.write_text("VALUE = 1\n")
            before = validation.bundle_hashes(root)
            self.assertIn(relative, before)
            helper.write_text("VALUE = 2\n")
            self.assertNotEqual(before[relative], validation.bundle_hashes(root)[relative])


if __name__ == "__main__":
    unittest.main()

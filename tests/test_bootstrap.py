from __future__ import annotations

import hashlib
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
    "film-production",
    "html-graphic-render",
    "hyperframes",
    "hyperframes-cli",
    "hyperframes-registry",
    "illustrated-story-short",
    "lemo-opuscar",
    "narrated-animated-short",
    "production-localize",
    "prompt-review",
    "ricksclips-video",
    "scene-board-sheet",
    "scene-craft",
    "seed-audio-15-prompt",
    "seed-tts-3",
    "seed3d",
    "seedance-acting-console",
    "seedance-camera-presets",
    "seedance-character-sheet",
    "seedance-fight-choreography",
    "seedance-lens-presets",
    "seedance-lighting-presets",
    "seedance-pacing-presets",
    "seedance-prompt",
    "seedance-prompt-25-dialogue",
    "seedance-shot-design",
    "seedream-character-outfit",
    "seedream-character-sheet",
    "seedream-edit",
    "seedream-location-asset",
    "seedream-prompt",
    "seedream-prop-asset",
    "seedream-storyboard",
    "series-continuity",
    "setup",
    "showcase-html",
    "sound-post",
    "story-development",
    "story-short-voice",
    "subtitle-sidecars",
    "template-factory",
    "update",
)


class AnimationBootstrapTests(unittest.TestCase):
    def test_only_the_selected_skills_are_discoverable(self):
        installed = {
            path.parent.name for path in (ROOT / ".agents/skills").glob("*/SKILL.md")
        }
        self.assertEqual(len(SKILLS), 47)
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

    def test_production_orchestrator_keeps_its_generic_name(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())
        self.assertEqual(catalog["skills"]["film-production"]["kind"], "orchestrator")
        for name in ("animation-production", "general-video", "motion-graphics", "micro-drama"):
            with self.subTest(skill=name):
                self.assertNotIn(name, catalog["skills"])
                self.assertFalse((ROOT / ".agents/skills" / name).exists())
        self.assertFalse((ROOT / ".agents/contracts/animation-direction.md").exists())

    def test_generic_production_preserves_each_requested_medium(self):
        scripts = str(ROOT / ".agents/scripts")
        sys.path.insert(0, scripts)
        self.addCleanup(sys.path.remove, scripts)
        profiles = importlib.import_module("production_profiles")
        for medium in ("photographic live action", "2D animation", "stylized 3D"):
            with self.subTest(medium=medium):
                brief = profiles.resolve_brief(
                    {"production": {"medium": medium}}, workflow="film-production"
                )
                self.assertEqual(brief["workflow"], "film-production")
                self.assertEqual(brief["production"]["medium"], medium)
        with self.assertRaisesRegex(ValueError, "Unsupported workflow"):
            profiles.resolve_brief({}, workflow="animation-production")

    def test_existing_profiles_and_schemas_keep_source_compatibility(self):
        manifest = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        source_hashes = {
            ".agents/catalog/production-profiles.json":
                "a69b1433dd5884f6c2f8a6b88c596a3d57316972bd47712c4d650e11497fb119",
            ".agents/scripts/production_profiles.py":
                "4f4f18296648ba5e7051169ed03f3098de6125163eedc620d927337abaa4282d",
            ".agents/contracts/schemas/production.schema.json":
                "890a4080c149791d42624b41fa664928b8883bbfc8326da75ac2dfed08664b8c",
        }
        for relative, source_hash in source_hashes.items():
            with self.subTest(path=relative):
                self.assertEqual(
                    hashlib.sha256((ROOT / relative).read_bytes()).hexdigest(),
                    source_hash,
                )
                self.assertEqual(
                    manifest["imported_files"][relative]["source_sha256"],
                    source_hash,
                )

    def test_asset_and_performance_entrypoints_keep_source_content(self):
        manifest = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        for name in (
            "seedream-character-sheet",
            "seedream-character-outfit",
            "seedream-location-asset",
            "seedance-acting-console",
        ):
            relative = f".agents/skills/{name}/SKILL.md"
            with self.subTest(skill=name):
                self.assertEqual(
                    hashlib.sha256((ROOT / relative).read_bytes()).hexdigest(),
                    manifest["imported_files"][relative]["source_sha256"],
                )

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

    def test_shared_helpers_remain_available_without_microdrama_subtitles(self):
        self.assertTrue(
            (ROOT / ".agents/support/showcase-html/scripts/selection_service.py").is_file()
        )
        self.assertTrue(
            (ROOT / ".agents/support/subtitles/scripts/make_subtitles.py").is_file()
        )
        self.assertTrue((ROOT / ".agents/skills/showcase-html/SKILL.md").is_file())
        self.assertFalse((ROOT / ".agents/skills/microdrama-subtitles").exists())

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

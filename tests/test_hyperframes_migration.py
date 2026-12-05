from __future__ import annotations

import hashlib
import importlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RETAINED = {"hyperframes", "hyperframes-cli", "hyperframes-registry"}
RETIRED = {
    "hyperframes-core",
    "hyperframes-animation",
    "hyperframes-keyframes",
    "hyperframes-creative",
    "hyperframes-studio",
    "hyperframes-audio",
}
SOURCE_REVISION = "d0472870e7be9813b95e80baaecff6f37f725693"


class HyperFramesMigrationTests(unittest.TestCase):
    def test_only_consolidated_entrypoints_and_aliases_remain(self):
        for directory in (".agents/skills", ".claude/skills"):
            with self.subTest(directory=directory):
                names = {
                    path.name for path in (ROOT / directory).glob("hyperframes*")
                }
                self.assertEqual(names, RETAINED)
                self.assertFalse((ROOT / directory / "media-use").exists())
                self.assertFalse((ROOT / directory / "media-use").is_symlink())
        for relative in (".agents/catalog/skills.json", "skills-lock.json"):
            skills = json.loads((ROOT / relative).read_text())["skills"]
            self.assertEqual(
                {name for name in skills if name.startswith("hyperframes")}, RETAINED
            )
            self.assertNotIn("media-use", skills)

    def test_upstream_entrypoint_hashes_are_distinct_from_reviewed_local_bytes(self):
        catalog = json.loads(
            (ROOT / ".agents/catalog/skills.json").read_text()
        )["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        integrity = json.loads(
            (ROOT / ".agents/catalog/integrity.json").read_text()
        )["files"]
        manifest = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        for name in RETAINED:
            relative = f".agents/skills/{name}/SKILL.md"
            with self.subTest(skill=name):
                self.assertEqual(catalog[name]["source_revision"], "v0.10.15")
                self.assertEqual(
                    catalog[name]["upstream_hash"], lock[name]["computedHash"]
                )
                entry = manifest["imported_files"][relative]
                self.assertEqual(entry["source_revision"], SOURCE_REVISION)
                self.assertEqual(entry["source_path"], f"skills/{name}/SKILL.md")
                self.assertEqual(entry["source_sha256"], catalog[name]["upstream_hash"])
                self.assertTrue(entry["previous_imports"])
                digest = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
                self.assertEqual(integrity[relative], digest)
                self.assertNotEqual(digest, catalog[name]["upstream_hash"])

    def test_migration_preserves_cinema_history_and_records_retired_sources(self):
        manifest = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        self.assertEqual(manifest["source_repository"], "byteplus-sa/seed-cinema-studio")
        self.assertEqual(
            manifest["source_revision"], "6c1e782a9f30855a8279a12b140237babb6d36b6"
        )
        matching = [
            sync for sync in manifest["skill_syncs"]
            if sync.get("source_repository") == "heygen-com/hyperframes"
            and sync.get("source_revision") == SOURCE_REVISION
        ]
        self.assertEqual(len(matching), 1)
        sync = matching[0]
        self.assertEqual(set(sync["updated_skills"]), RETAINED)
        self.assertEqual(set(sync["retired_skills"]), RETIRED)
        self.assertEqual(sync["renderer_version"], "0.8.141")
        for name in RETAINED | RETIRED:
            previous = sync["previous_skill_metadata"][name]
            self.assertEqual(previous["catalog"]["source_revision"], "v0.8.141")
            self.assertEqual(
                previous["catalog"]["upstream_hash"], previous["lock"]["computedHash"]
            )
        for name in RETAINED:
            relative = f".agents/skills/{name}/SKILL.md"
            self.assertRegex(
                sync["replaced_files"][relative]["source_sha256"], r"^[a-f0-9]{64}$"
            )
        for name in RETIRED:
            relative = f".agents/skills/{name}/SKILL.md"
            self.assertNotIn(relative, manifest["imported_files"])
            self.assertRegex(sync["retired_files"][relative]["source_sha256"], r"^[a-f0-9]{64}$")
        self.assertIn("hyperframes-studio", manifest["generic_extension"]["skills"])

    def test_audio_helpers_and_font_notices_remain_portable_without_media_use(self):
        manifest = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        for suffix in (
            "scripts/carve.mjs",
            "scripts/carve.test.mjs",
            "scripts/extract-audio-data.py",
            "scripts/trusted_program.py",
            "scripts/lib/audio-carve.mjs",
            "scripts/lib/project-path.mjs",
        ):
            relative = f".agents/skills/hyperframes/audio/{suffix}"
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())
                self.assertEqual(
                    manifest["imported_files"][relative]["source_path"],
                    f"skills/media-use/audio/{suffix}",
                )
        fonts = ROOT / ".agents/skills/hyperframes/assets/frame-presets/code-editorial/fonts"
        for name in ("Inter-400.woff2", "OFL-inter.txt", "OFL-eb-garamond.txt", "OFL-jetbrains-mono.txt"):
            self.assertTrue((fonts / name).is_file())
        self.assertTrue((ROOT / ".agents/skills/hyperframes/LICENSE").is_file())

    def test_repo_overlay_preserves_production_owner_and_opt_in_routes(self):
        overlay = (
            ROOT / ".agents/skills/hyperframes/references/animation-workspace.md"
        ).read_text()
        for name in (
            "film-production", "ricksclips-video", "narrated-animated-short",
            "illustrated-story-short", "story-short-voice", "project.md",
            "production.json", "BRIEF.md", "wordless",
        ):
            self.assertIn(name, overlay)
        self.assertIn("explicit", overlay)
        self.assertIn("second", overlay)
        for name in RETAINED:
            self.assertIn(
                "animation-workspace.md",
                (ROOT / f".agents/skills/{name}/SKILL.md").read_text(),
            )

    def test_active_callers_do_not_dispatch_to_retired_skills(self):
        for relative in (
            ".agents/AGENTS.md",
            ".agents/contracts/routing.md",
            ".agents/contracts/production-policy.md",
            ".agents/skills/film-production/SKILL.md",
            "README.md",
        ):
            text = (ROOT / relative).read_text()
            with self.subTest(path=relative):
                for name in RETIRED:
                    self.assertNotRegex(text, rf"(?<![\w-]){re.escape(name)}(?![\w-])")

    def test_retirement_guard_rejects_directory_alias_and_metadata_reintroduction(self):
        scripts = str(ROOT / ".agents/scripts")
        sys.path.insert(0, scripts)
        self.addCleanup(sys.path.remove, scripts)
        sync_catalog = importlib.import_module("sync_catalog")
        validation = importlib.import_module("validate_workspace")
        self.assertLessEqual(RETIRED, validation.RETIRED_SKILLS)
        for name in RETIRED:
            for surface in ("directory", "alias", "catalog", "lock"):
                with self.subTest(skill=name, surface=surface), tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    (root / ".agents/skills").mkdir(parents=True)
                    (root / ".agents/catalog").mkdir(parents=True)
                    (root / ".claude/skills").mkdir(parents=True)
                    catalog: dict[str, dict[str, object]] = {"skills": {}}
                    lock: dict[str, dict[str, object]] = {"skills": {}}
                    if surface == "directory":
                        (root / ".agents/skills" / name).mkdir()
                    elif surface == "alias":
                        (root / ".claude/skills" / name).symlink_to("missing")
                    elif surface == "catalog":
                        catalog["skills"][name] = {}
                    else:
                        lock["skills"][name] = {}
                    (root / ".agents/catalog/skills.json").write_text(json.dumps(catalog))
                    (root / "skills-lock.json").write_text(json.dumps(lock))
                    (root / "README.md").write_text("# Fixture\n")
                    with self.assertRaisesRegex(ValueError, "Remove retired skills"):
                        sync_catalog.desired_outputs(root, False)

    def test_runtime_pin_privacy_and_launcher_floor_remain_separate(self):
        scripts = str(ROOT / ".agents/scripts")
        sys.path.insert(0, scripts)
        self.addCleanup(sys.path.remove, scripts)
        studio = importlib.import_module("studio_project")
        self.assertEqual(studio.HYPERFRAMES_VERSION, "0.8.141")
        environment = studio.hyperframes_environment()
        for name in (
            "HYPERFRAMES_SKIP_SKILLS", "HYPERFRAMES_NO_UPDATE_CHECK",
            "HYPERFRAMES_NO_TELEMETRY", "DO_NOT_TRACK",
        ):
            self.assertEqual(environment[name], "1")
        launcher = (
            ROOT / ".agents/skills/hyperframes/scripts/plugin-cli.mjs"
        ).read_text()
        self.assertIn('const CLI_FLOOR = "0.9.80";', launcher)
        overlay = (
            ROOT / ".agents/skills/hyperframes/references/workspace-overlay.md"
        ).read_text()
        for phrase in (
            "not evidence", "Do not use the launcher", "audio is sufficient unchanged",
            "optional, not acceptance", "non-Latin", "explicit user scope",
        ):
            self.assertIn(phrase, overlay)


if __name__ == "__main__":
    unittest.main()

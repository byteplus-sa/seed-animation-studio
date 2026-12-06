from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

from test_bootstrap import SKILLS
from test_cinema_capability_import import SOURCE_REVISION as CAPABILITY_SOURCE_REVISION
from test_pr31_sync import (
    SOURCE_HASHES,
    VOICE_ADDITIONS,
    bundle_files,
    heading_fragments,
    local_links,
    validation,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE_WORKSPACE = "ricksclips"
SNAPSHOT_SHA256 = "d9b3e0dacb672a92fc43e765fb6af5aa8a2dda3695ad00809a1771cf1f5b7908"
SOURCE_REVISION = f"local-sha256:{SNAPSHOT_SHA256}"
HISTORICAL_IMPORTS_SHA256 = (
    "76687ad2fbe5170d0578d248a8f3641dccaec02d4a88331adc7006c50a03560a"
)
ADDED_SKILLS = ("ricksclips-video", "seed3d")
VOICE_ROOT = ".agents/skills/story-short-voice"
VOICE_RECORDING = f"{VOICE_ROOT}/assets/roblox-voice-reference.mp3"
VOICE_RECORDING_SHA256 = (
    "a23459e4e691b93d13501aa3b98e71802f7ef26b868f2b48cf399ff91e2277e5"
)
VOICE_SOURCE_MAPPINGS = {
    f"{VOICE_ROOT}/references/roblox-style.md":
        ".agents/skills/roblox-style-voice/SKILL.md",
    VOICE_RECORDING:
        ".agents/skills/roblox-style-voice/assets/voice-reference.mp3",
}


class RicksImportTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads(
            (ROOT / ".agents/catalog/migration.json").read_text()
        )
        self.integrity = json.loads(
            (ROOT / ".agents/catalog/integrity.json").read_text()
        )["files"]

    def local_import(self):
        imports = self.manifest.get("local_imports")
        self.assertIsInstance(imports, list, "Missing local import provenance")
        matching = [
            record for record in imports
            if record.get("source_workspace") == SOURCE_WORKSPACE
        ]
        self.assertEqual(len(matching), 1)
        return matching[0]

    def source_files(self):
        record = self.local_import()
        files = record.get("source_files")
        self.assertIsInstance(files, dict)
        self.assertEqual(record["snapshot_sha256"], SNAPSHOT_SHA256)
        self.assertEqual(
            hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest(),
            SNAPSHOT_SHA256,
            "Source inventory must retain every snapshot path, hash and mode",
        )
        return files

    def assert_portable_file(self, relative):
        path = ROOT / relative
        self.assertFalse(Path(relative).is_absolute(), relative)
        self.assertNotIn("..", Path(relative).parts, relative)
        self.assertTrue(path.is_file(), relative)
        self.assertTrue(path.resolve().is_relative_to(ROOT), relative)
        for component in (path, *path.parents):
            if component == ROOT:
                break
            self.assertFalse(component.is_symlink(), relative)
        return path

    def test_local_import_records_only_approved_additions_and_voice_merge(self):
        record = self.local_import()
        self.assertEqual(record["source_type"], "local-unversioned")
        self.assertCountEqual(record["added_skills"], ADDED_SKILLS)
        self.assertEqual(
            record["merged_skills"], {"roblox-style-voice": "story-short-voice"}
        )
        self.assertIsInstance(record["adapted_destination_files"], list)
        self.assertEqual(
            len(record["adapted_destination_files"]),
            len(set(record["adapted_destination_files"])),
        )
        for relative in record["adapted_destination_files"]:
            with self.subTest(path=relative):
                self.assert_portable_file(relative)

    def test_snapshot_inventory_preserves_all_source_hashes_and_modes(self):
        files = self.source_files()
        self.assertEqual(len(files), 78)
        self.assertEqual(
            {Path(relative).parts[2] for relative in files},
            {"seed3d", "ricksclips-video", "roblox-style-voice"},
        )
        for relative, entry in files.items():
            with self.subTest(path=relative):
                self.assertTrue(relative.startswith(".agents/skills/"))
                self.assertNotIn("..", Path(relative).parts)
                self.assertNotIn("__pycache__", Path(relative).parts)
                self.assertNotEqual(Path(relative).name, ".DS_Store")
                self.assertRegex(entry["sha256"], r"^[0-9a-f]{64}$")
                self.assertIsInstance(entry["mode"], int)

    def test_historical_import_entries_keep_their_original_source_records(self):
        source_fields = {
            "source_path", "source_sha256", "source_revision", "previous_imports"
        }
        imports = {
            relative: entry
            for relative, entry in self.manifest["imported_files"].items()
            if entry.get("source_repository") not in (
                "heygen-com/hyperframes", "lemomo-ai/lemo-opuscar",
            )
        }
        for sync in self.manifest["skill_syncs"]:
            if sync.get("source_repository") == "heygen-com/hyperframes":
                imports.update(sync["replaced_files"])
                imports.update(sync["retired_files"])
        historical = {
            relative: {
                key: value for key, value in entry.items() if key in source_fields
            }
            for relative, entry in imports.items()
            if entry.get("source_workspace") != SOURCE_WORKSPACE
            and not relative.startswith(".agents/skills/seedance-character-sheet/")
            and entry.get("source_revision") != CAPABILITY_SOURCE_REVISION
        }
        self.assertEqual(len(historical), 541)
        serialized = json.dumps(
            historical, sort_keys=True, separators=(",", ":"), ensure_ascii=False
        ) + "\n"
        self.assertEqual(
            hashlib.sha256(serialized.encode()).hexdigest(),
            HISTORICAL_IMPORTS_SHA256,
            "Local overlays must not rewrite historical source provenance",
        )

    def test_full_seed3d_and_ricks_bundles_are_retained_in_all_inventories(self):
        source = self.source_files()
        for name, count in (("seed3d", 4), ("ricksclips-video", 71)):
            prefix = f".agents/skills/{name}/"
            expected = {path for path in source if path.startswith(prefix)}
            with self.subTest(skill=name):
                self.assertEqual(len(expected), count)
                actual = bundle_files(name)
                self.assertLessEqual(expected, actual)
                for inventory in (self.manifest["imported_files"], self.integrity):
                    self.assertLessEqual(expected, set(inventory))
                self.assertEqual(
                    {path for path in self.integrity if path.startswith(prefix)},
                    actual,
                )
                for relative in actual:
                    with self.subTest(path=relative):
                        self.assertNotIn("__pycache__", Path(relative).parts)
                        self.assertNotIn(".DS_Store", Path(relative).parts)
                        self.assertNotEqual(Path(relative).suffix, ".pyc")
                        path = self.assert_portable_file(relative)
                        self.assertEqual(
                            self.integrity[relative],
                            hashlib.sha256(path.read_bytes()).hexdigest(),
                        )
                for relative in expected:
                    with self.subTest(executable=relative):
                        self.assertEqual(
                            bool((ROOT / relative).stat().st_mode & 0o100),
                            bool(source[relative]["mode"] & 0o100),
                        )

    def test_new_import_mappings_use_local_snapshot_provenance(self):
        source = self.source_files()
        expected = {
            relative: relative for relative in source
            if Path(relative).parts[2] in ADDED_SKILLS
        } | VOICE_SOURCE_MAPPINGS
        imported = {
            relative: entry for relative, entry in self.manifest["imported_files"].items()
            if entry.get("source_workspace") == SOURCE_WORKSPACE
        }
        self.assertLessEqual(set(expected), set(imported))
        self.assertLessEqual(
            set(imported), set(expected) | {f"{VOICE_ROOT}/references/voice-presets.md"}
        )
        for relative, entry in imported.items():
            with self.subTest(path=relative):
                source_path = entry["source_path"]
                self.assertTrue(source_path in source, source_path)
                if relative in expected:
                    self.assertEqual(source_path, expected[relative])
                self.assertEqual(entry["source_sha256"], source[source_path]["sha256"])
                self.assertEqual(entry["source_revision"], SOURCE_REVISION)
                self.assert_portable_file(relative)

    def test_changed_imported_files_are_declared_as_destination_adaptations(self):
        source = self.source_files()
        adapted = set(self.local_import()["adapted_destination_files"])
        mappings = {
            relative: relative for relative in source
            if Path(relative).parts[2] in ADDED_SKILLS
        } | VOICE_SOURCE_MAPPINGS
        for relative, source_path in mappings.items():
            with self.subTest(path=relative):
                path = self.assert_portable_file(relative)
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                if digest != source[source_path]["sha256"]:
                    self.assertIn(relative, adapted)
        for relative, source_hash in SOURCE_HASHES.items():
            if not relative.startswith("story-short-voice/"):
                continue
            destination = f".agents/skills/{relative}"
            with self.subTest(path=destination):
                digest = hashlib.sha256((ROOT / destination).read_bytes()).hexdigest()
                if digest != source_hash:
                    self.assertIn(destination, adapted)

    def test_roblox_recording_retains_exact_snapshot_bytes_and_provenance(self):
        source_path = VOICE_SOURCE_MAPPINGS[VOICE_RECORDING]
        self.assertEqual(
            self.source_files()[source_path]["sha256"], VOICE_RECORDING_SHA256
        )
        recording = self.assert_portable_file(VOICE_RECORDING)
        self.assertEqual(
            hashlib.sha256(recording.read_bytes()).hexdigest(), VOICE_RECORDING_SHA256
        )
        self.assertEqual(self.integrity[VOICE_RECORDING], VOICE_RECORDING_SHA256)
        self.assertEqual(
            self.manifest["imported_files"][VOICE_RECORDING]["source_sha256"],
            VOICE_RECORDING_SHA256,
        )

    def test_voice_resources_are_canonical_portable_and_integrity_tracked(self):
        for relative in VOICE_ADDITIONS:
            with self.subTest(path=relative):
                path = self.assert_portable_file(relative)
                self.assertTrue(
                    relative in self.integrity, f"Missing integrity entry: {relative}"
                )
                self.assertEqual(
                    self.integrity[relative],
                    hashlib.sha256(path.read_bytes()).hexdigest(),
                )
        self.assertFalse((ROOT / VOICE_ROOT / "assets/voice-reference.mp3").exists())

    def test_only_selected_canonical_skills_and_relative_host_aliases_are_installed(self):
        canonical = list((ROOT / ".agents/skills").glob("*/SKILL.md"))
        self.assertEqual(len(canonical), len(SKILLS))
        self.assertEqual({path.parent.name for path in canonical}, set(SKILLS))
        aliases = list((ROOT / ".claude/skills").iterdir())
        self.assertEqual({path.name for path in aliases}, set(SKILLS))
        for alias in aliases:
            with self.subTest(skill=alias.name):
                self.assertTrue(alias.is_symlink())
                self.assertFalse(alias.readlink().is_absolute())
                self.assertEqual(
                    alias.resolve(), ROOT / ".agents/skills" / alias.name
                )
                self.assertFalse(alias.resolve().is_symlink())

    def test_merged_voice_names_and_source_metadata_name_are_not_installed(self):
        inventories = [
            json.loads((ROOT / relative).read_text())["skills"]
            for relative in (".agents/catalog/skills.json", "skills-lock.json")
        ] + [self.manifest["skills"]]
        for name in ("roblox-style-voice", "short-story-voice", "animated-shorts-kit"):
            with self.subTest(skill=name):
                for inventory in inventories:
                    self.assertNotIn(name, inventory)
                for directory in (".agents/skills", ".claude/skills"):
                    path = ROOT / directory / name
                    self.assertFalse(path.exists())
                    self.assertFalse(path.is_symlink())

    def test_imported_skill_metadata_catalog_locks_and_readme_agree(self):
        catalog = json.loads(
            (ROOT / ".agents/catalog/skills.json").read_text()
        )["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        readme = (ROOT / "README.md").read_text()
        for name in (*ADDED_SKILLS, "story-short-voice"):
            relative = f".agents/skills/{name}/SKILL.md"
            with self.subTest(skill=name):
                path = self.assert_portable_file(relative)
                metadata, findings = validation.validate_skill(path)
                self.assertEqual(findings, [])
                self.assertEqual(metadata["name"], name)
                self.assertTrue(name in catalog, f"Missing catalog entry: {name}")
                self.assertTrue(name in lock, f"Missing lock entry: {name}")
                self.assertTrue(
                    relative in self.integrity, f"Missing integrity entry: {relative}"
                )
                self.assertEqual(catalog[name]["description"], metadata["description"])
                self.assertEqual(lock[name]["sourceType"], "local")
                self.assertEqual(lock[name]["skillPath"], relative)
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                self.assertEqual(lock[name]["computedHash"], digest)
                self.assertEqual(self.integrity[relative], digest)
                self.assertEqual(
                    len(re.findall(
                        r"^\| \*\*" + re.escape(name) + r"\*\* \|",
                        readme,
                        re.MULTILINE,
                    )),
                    1,
                )

    def test_voice_evaluations_keep_existing_cases_and_accept_added_presets(self):
        path = ROOT / VOICE_ROOT / "evals/evals.json"
        document = json.loads(path.read_text())
        self.assertEqual(document["skill_name"], "story-short-voice")
        cases = validation.load_evaluations(path)
        self.assertLessEqual(
            {
                "audition-actual-script-and-local-name",
                "approved-read-tags-only",
                "transcript-disagrees-with-playback",
            },
            {case["id"] for case in cases},
        )
        self.assertTrue(all(case["assertions"] for case in cases))

    def test_imported_document_links_and_fragments_resolve_locally(self):
        documents = {
            ROOT / relative
            for name in (*ADDED_SKILLS, "story-short-voice")
            for relative in bundle_files(name)
            if relative.endswith(".md")
        }
        self.assertTrue(
            {ROOT / relative for relative in VOICE_ADDITIONS if relative.endswith(".md")}
            <= documents
        )
        portable = (
            validation.read_inventory(ROOT, None)
            | set(self.manifest["imported_files"])
            | set(self.integrity)
        )
        self.assertEqual(
            validation.validate_links(ROOT, sorted(documents), portable), []
        )
        for document in documents:
            for target, fragment in local_links(document):
                with self.subTest(document=document.relative_to(ROOT), target=target):
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.exists())
                    if fragment:
                        self.assertTrue(target.is_file())
                        self.assertIn(fragment, heading_fragments(target))

    def test_voice_presets_and_reference_audio_are_reachable_from_entrypoint(self):
        pending = [ROOT / VOICE_ROOT / "SKILL.md"]
        reached = set()
        while pending:
            document = pending.pop()
            if document in reached:
                continue
            self.assertTrue(document.is_relative_to(ROOT))
            self.assertTrue(document.is_file(), str(document))
            reached.add(document)
            if document.suffix == ".md":
                pending.extend(
                    target for target, _ in local_links(document)
                    if target not in reached and target.is_relative_to(ROOT / VOICE_ROOT)
                )
        self.assertLessEqual({ROOT / path for path in VOICE_ADDITIONS}, reached)


if __name__ == "__main__":
    unittest.main()

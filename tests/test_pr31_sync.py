from __future__ import annotations

import hashlib
import importlib
import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE_REPOSITORY = "byteplus-sa/seed-cinema-studio"
SOURCE_REVISION = "f7b43ff0db816f098a6c618636b9b0c051295137"
BASE_REVISION = "6c1e782a9f30855a8279a12b140237babb6d36b6"
ADDED_SKILLS = (
    "illustrated-story-short",
    "narrated-animated-short",
    "story-short-voice",
)
UPDATED_SKILLS = ("editorial-review", "seedance-shot-design")
SYNCED_SKILLS = ADDED_SKILLS + UPDATED_SKILLS
SOURCE_HASHES = {
    "editorial-review/SKILL.md":
        "70233a41254a9be6cc7f230f45fbf1fd1a0fe7763f01adc13419726397285348",
    "editorial-review/evals/evals.json":
        "7267bdaec3a6438871f46fd9e3e93529728f8d23d4ddb9877fdb770ada222267",
    "editorial-review/references/splice-review.md":
        "f474d677897964bd508c62129c0903104324fbaa508f8d3ec4468dcfbc1f0ab0",
    "illustrated-story-short/SKILL.md":
        "577198a2971b3bf4c6b887e091d7e163aa79bfe909db80970b3c9feb9a0cadf4",
    "illustrated-story-short/agents/openai.yaml":
        "f30b3d5e3b9941e3403108ec314f1e21eca42d3dc44f7a422c79458413387279",
    "illustrated-story-short/evals/evals.json":
        "ff0c8120997c3018e576f1937006cecd54c73cf3f862898954b606e005d64ddb",
    "illustrated-story-short/references/historical-reconstruction.md":
        "9e10e987d47edcd59b9b75f627ce7bfcc7e75ba0dd58d926c5a1942f7342656a",
    "illustrated-story-short/references/shot-handoff.md":
        "1dac21a2d915b1da201a4f1d9822ab7e97457214bccc5dd218fe25cf128d84c4",
    "narrated-animated-short/SKILL.md":
        "7b9a9738cb069102efc1d440dae32806e411d9b9da224c396cf4be0b7405ae68",
    "narrated-animated-short/agents/openai.yaml":
        "100f7b8764420af69df28dddbe2faeb452099230a5f75a2b75f2d83fb7c7b233",
    "narrated-animated-short/evals/evals.json":
        "f7d6353422dbf04eaa88a04ee81259cc8e1573024ec95ffabfc590a4dab9e925",
    "narrated-animated-short/references/narration-to-shot-handoff.md":
        "46cae0d796f181c43e593502ae2f6eeb196f59ddeced96a99893d9768da77434",
    "seedance-shot-design/SKILL.md":
        "630faa08c64621c9a2a6957d4e64876b65036241a57fb41c8c72ed1619f53f1b",
    "seedance-shot-design/agents/openai.yaml":
        "3a946e2c0668e3dcb8474b8aa7c88e2939dd31d3dece3efe4f65df0ca7413382",
    "seedance-shot-design/evals/evals.json":
        "7fcf71a904cec4a72c9e23cd6e529d2c7922529c8da09bf01f5d62cf0593e79e",
    "seedance-shot-design/references/coverage-patterns.md":
        "ea1e95fb25b1b707b6729ba2cdbdd75211cfeca1ab1921fcf3481adb8e9c64d7",
    "seedance-shot-design/references/framing.md":
        "fc7a0ac1b65b82d0fd0d03f3fc1cdca95555c81804deebbfdbe6825f3620b5e8",
    "seedance-shot-design/references/shot-plan-format.md":
        "dd11c35a16a656c580d497d6f9f498dc996c9811ff8785c6ffc8b8c5c8623930",
    "seedance-shot-design/references/worked-repairs.md":
        "364208fedc3d090c92a8fc280c66cc9444618b2567a71794f2f97e96e34329fe",
    "story-short-voice/SKILL.md":
        "5887af6859638fa345f6feea732b85b190f2e44a54e3d8d08af2aaa600b76f7b",
    "story-short-voice/assets/voice-reference.txt":
        "f333eb024a8d2bd7ec4068770263080c924edea6077744f9d54c5d9fb544d2ea",
    "story-short-voice/evals/evals.json":
        "26003b8e77190081121e0338ebd43c7a9d2da9a6df71405789cabfaf05f6d76d",
    "story-short-voice/references/seed-tts-3.md":
        "81cb524808093dd54ae5d39162b6a9714b2a5853f8f1e7a373d2b150242f99ef",
}
PREVIOUS_HASHES = {
    "editorial-review/SKILL.md":
        "c762dac1854ffe01d63043c59df88a24a620743bcb5978fd24c7b5121a94a79f",
    "seedance-shot-design/SKILL.md":
        "00f91c674b1698a796e2fdf002a10cac9dd64af4078bed9b3270e65f2492efca",
    "seedance-shot-design/agents/openai.yaml":
        "3a946e2c0668e3dcb8474b8aa7c88e2939dd31d3dece3efe4f65df0ca7413382",
    "seedance-shot-design/evals/evals.json":
        "6917da740a901b8a67d2b0509c7515e030fa52cac063294b93bc102f6f84ec1e",
    "seedance-shot-design/references/coverage-patterns.md":
        "ea1e95fb25b1b707b6729ba2cdbdd75211cfeca1ab1921fcf3481adb8e9c64d7",
    "seedance-shot-design/references/framing.md":
        "fc7a0ac1b65b82d0fd0d03f3fc1cdca95555c81804deebbfdbe6825f3620b5e8",
    "seedance-shot-design/references/shot-plan-format.md":
        "67251c2d4cfaf86e27bcc0680e7838ca22204d72a7933ff26fdfd2ae00db7976",
    "seedance-shot-design/references/worked-repairs.md":
        "da8ca8e967e2b5e2da478a57d81d3a3a8a3eda7a53748f090f08af5114f32a9b",
}
SEED_TTS_HASHES = {
    "seed-tts-3/SKILL.md":
        "18d01d6068fdd8b5add71124580b00edb36f5b82cc61ee92e365b54279038eee",
    "seed-tts-3/references/expressive-speech.md":
        "2f6d851e33727468a443fc0cff4d5f9bdbb16455f5ced0718182d9eabe8e8615",
    "seed-tts-3/references/languages.md":
        "be5f962f28689b03c257cda74d3edfac92df575962fa0eb0ca35c39737ea6646",
    "seed-tts-3/references/multilingual-dialogue.md":
        "7efe9e70f59baa67c1156563afc7cb543b4f6984f56daecf21defa3ea5b6fc6a",
    "seed-tts-3/references/tags.md":
        "5d2ad4e2c86b5c0313f24095dabdec36b23c11086895e0030d827948b678b002",
}
VOICE_ADDITIONS = {
    ".agents/skills/story-short-voice/references/roblox-style.md",
    ".agents/skills/story-short-voice/assets/roblox-voice-reference.mp3",
    ".agents/skills/story-short-voice/references/voice-presets.md",
}

sys.path.insert(0, str(ROOT / ".agents/scripts"))
try:
    validation = importlib.import_module("validate_workspace")
finally:
    sys.path.pop(0)


def bundle_files(name: str) -> set[str]:
    return {
        path.relative_to(ROOT).as_posix()
        for path in (ROOT / ".agents/skills" / name).rglob("*")
        if path.is_file() or path.is_symlink()
    }


def local_links(document: Path) -> list[tuple[Path, str]]:
    links = []
    for _, line in validation.prose_lines(document):
        for raw in re.findall(r"\]\(([^)]+)\)", line):
            parsed = urlsplit(raw.strip("<>"))
            if parsed.scheme or parsed.netloc:
                continue
            target = (
                (document.parent / unquote(parsed.path)).resolve()
                if parsed.path else document
            )
            links.append((target, unquote(parsed.fragment)))
    return links


def heading_fragments(document: Path) -> set[str]:
    fragments: set[str] = set()
    for _, line in validation.prose_lines(document):
        heading = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if heading is None:
            continue
        base = re.sub(r"[^\w\- ]", "", heading.group(1).lower()).replace(" ", "-")
        fragment = base
        suffix = 0
        while fragment in fragments:
            suffix += 1
            fragment = f"{base}-{suffix}"
        fragments.add(fragment)
    return fragments


class PR31SyncTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads(
            (ROOT / ".agents/catalog/migration.json").read_text()
        )
        self.integrity = json.loads(
            (ROOT / ".agents/catalog/integrity.json").read_text()
        )["files"]

    def test_sync_records_only_the_approved_additions_and_updates(self):
        syncs = self.manifest.get("skill_syncs")
        self.assertIsInstance(syncs, list)
        matching = [
            sync for sync in syncs
            if sync.get("source_repository") == SOURCE_REPOSITORY
            and sync.get("source_pr") == 31
        ]
        self.assertEqual(len(matching), 1)
        sync = matching[0]
        self.assertEqual(sync["source_revision"], SOURCE_REVISION)
        self.assertEqual(sync["base_revision"], BASE_REVISION)
        self.assertCountEqual(sync["added_skills"], ADDED_SKILLS)
        self.assertCountEqual(sync["updated_skills"], UPDATED_SKILLS)
        self.assertEqual(self.manifest["source_repository"], SOURCE_REPOSITORY)
        self.assertEqual(self.manifest["source_revision"], BASE_REVISION)

    def test_complete_bundles_match_manifest_and_integrity_inventory(self):
        for name in SYNCED_SKILLS:
            prefix = f".agents/skills/{name}/"
            expected = {
                f".agents/skills/{path}" for path in SOURCE_HASHES
                if path.startswith(f"{name}/")
            }
            with self.subTest(skill=name):
                self.assertTrue(expected)
                additions = VOICE_ADDITIONS if name == "story-short-voice" else set()
                self.assertEqual(bundle_files(name), expected | additions)
                imported = {
                    path for path in self.manifest["imported_files"]
                    if path.startswith(prefix)
                }
                self.assertLessEqual(expected, imported)
                self.assertLessEqual(imported, expected | additions)
                self.assertEqual(
                    {path for path in self.integrity if path.startswith(prefix)},
                    expected | additions,
                )

    def test_each_synced_file_has_pinned_source_and_current_integrity(self):
        for path, source_hash in SOURCE_HASHES.items():
            relative = f".agents/skills/{path}"
            with self.subTest(path=relative):
                entry = self.manifest["imported_files"][relative]
                self.assertEqual(entry["source_path"], relative)
                self.assertEqual(entry["source_revision"], SOURCE_REVISION)
                self.assertEqual(entry["source_sha256"], source_hash)
                file = ROOT / relative
                self.assertFalse(file.is_symlink())
                self.assertTrue(file.resolve().is_relative_to(ROOT))
                self.assertEqual(
                    self.integrity[relative],
                    hashlib.sha256(file.read_bytes()).hexdigest(),
                )

    def test_updated_entries_preserve_the_original_import_history(self):
        for path, previous_hash in PREVIOUS_HASHES.items():
            relative = f".agents/skills/{path}"
            with self.subTest(path=relative):
                entry = self.manifest["imported_files"][relative]
                previous = entry.get("previous_imports")
                self.assertIsInstance(previous, list)
                self.assertTrue(
                    any(
                        record.get("source_revision") == BASE_REVISION
                        and record.get("source_path") == relative
                        and record.get("source_sha256") == previous_hash
                        for record in previous
                    ),
                    f"Missing original import for {relative}",
                )

    def test_generic_tts_and_canonical_voice_transcript_preserve_source_bytes(self):
        expected_hashes = SEED_TTS_HASHES | {
            path: digest for path, digest in SOURCE_HASHES.items()
            if path == "story-short-voice/assets/voice-reference.txt"
        }
        self.assertEqual(
            bundle_files("seed-tts-3"),
            {f".agents/skills/{path}" for path in SEED_TTS_HASHES},
        )
        for path, digest in expected_hashes.items():
            with self.subTest(path=path):
                self.assertEqual(
                    hashlib.sha256(
                        (ROOT / ".agents/skills" / path).read_bytes()
                    ).hexdigest(),
                    digest,
                )

    def test_voice_merge_ships_only_the_authorized_recording(self):
        recording = (
            ".agents/skills/story-short-voice/assets/roblox-voice-reference.mp3"
        )
        for name in ADDED_SKILLS:
            for path in bundle_files(name):
                with self.subTest(path=path):
                    if path == recording:
                        self.assertFalse((ROOT / path).is_symlink())
                        self.assertTrue((ROOT / path).is_file())
                    else:
                        self.assertIn(
                            Path(path).suffix, {".md", ".yaml", ".json", ".txt"}
                        )

    def test_synced_skills_have_valid_metadata_locks_aliases_and_evaluations(self):
        catalog = json.loads(
            (ROOT / ".agents/catalog/skills.json").read_text()
        )["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        readme = (ROOT / "README.md").read_text()
        for name in SYNCED_SKILLS:
            relative = f".agents/skills/{name}/SKILL.md"
            with self.subTest(skill=name):
                metadata, findings = validation.validate_skill(ROOT / relative)
                self.assertEqual(findings, [])
                self.assertEqual(catalog[name]["description"], metadata["description"])
                self.assertEqual(
                    catalog[name]["kind"],
                    "orchestrator" if name in ADDED_SKILLS[:2] else "leaf",
                )
                self.assertEqual(lock[name]["sourceType"], "local")
                self.assertEqual(lock[name]["skillPath"], relative)
                self.assertEqual(lock[name]["computedHash"], self.integrity[relative])
                alias = ROOT / ".claude/skills" / name
                self.assertTrue(alias.is_symlink())
                self.assertFalse(alias.readlink().is_absolute())
                self.assertEqual(alias.resolve(), (ROOT / relative).parent)
                self.assertEqual(
                    len(re.findall(
                        r"^\| \*\*" + re.escape(name) + r"\*\* \|",
                        readme,
                        re.MULTILINE,
                    )),
                    1,
                )
                cases = validation.load_evaluations(
                    (ROOT / relative).parent / "evals/evals.json"
                )
                self.assertTrue(cases)
                self.assertTrue(all(case["assertions"] for case in cases))

    def test_optional_source_dependencies_remain_uninstalled(self):
        inventories = [
            json.loads((ROOT / path).read_text())["skills"]
            for path in (".agents/catalog/skills.json", "skills-lock.json")
        ]
        inventories.append(self.manifest["skills"])
        for name in (
            "template-factory",
            "seedream-character-sheet-cleanup",
            "seedance-lens-presets",
            "seedance-virtual-portrait",
            "seed-genjutsu",
            "micro-drama",
            "general-video",
            "motion-graphics",
            "showcase-html",
            "microdrama-subtitles",
        ):
            with self.subTest(skill=name):
                for inventory in inventories:
                    self.assertNotIn(name, inventory)
                for directory in (".agents/skills", ".claude/skills"):
                    path = ROOT / directory / name
                    self.assertFalse(path.exists())
                    self.assertFalse(path.is_symlink())

    def test_synced_document_links_and_fragments_resolve_locally(self):
        documents = [
            ROOT / path for path in (
                "AGENTS.md",
                ".agents/AGENTS.md",
                ".agents/contracts/routing.md",
                ".agents/contracts/workspace-scope.md",
                ".agents/contracts/lemo-opuscar.md",
                "docs/SOURCE_MIGRATION.md",
                "README.md",
            )
        ]
        documents.extend(
            ROOT / ".agents/skills" / path for path in SOURCE_HASHES
            if path.endswith(".md")
        )
        portable = (
            validation.read_inventory(ROOT, None)
            | set(self.manifest["imported_files"])
            | set(self.integrity)
        )
        portable.update(path.relative_to(ROOT).as_posix() for path in documents)
        self.assertEqual(validation.validate_links(ROOT, documents, portable), [])
        for document in documents:
            for target, fragment in local_links(document):
                with self.subTest(document=document.relative_to(ROOT), target=target):
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.exists())
                    if fragment:
                        self.assertTrue(target.is_file())
                        self.assertIn(fragment, heading_fragments(target))

    def test_narration_routing_and_splice_review_are_reachable(self):
        narration = ROOT / ".agents/skills/narrated-animated-short/SKILL.md"
        routes = {
            ROOT / ".agents/contracts/routing.md",
            ROOT / ".agents/AGENTS.md",
        }
        self.assertTrue(
            any(target in routes and fragment for target, fragment in local_links(narration)),
            "Narration must link to a destination routing section",
        )
        splice = ROOT / ".agents/skills/editorial-review/references/splice-review.md"
        for relative in (
            ".agents/skills/editorial-review/SKILL.md",
            ".agents/skills/narrated-animated-short/references/narration-to-shot-handoff.md",
        ):
            with self.subTest(path=relative):
                self.assertIn(splice, {target for target, _ in local_links(ROOT / relative)})


if __name__ == "__main__":
    unittest.main()

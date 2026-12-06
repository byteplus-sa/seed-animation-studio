import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_REVISION = "a16752d0029409de2c0a32f3a21ce5382c011854"
ADDED_SKILLS = {
    "seedance-lens-presets",
    "seedance-lighting-presets",
    "seedance-fight-choreography",
    "template-factory",
    "production-localize",
    "showcase-html",
    "seed-audio-15-prompt",
}


class CinemaCapabilityImportTests(unittest.TestCase):
    def test_exact_requested_additions_have_pinned_provenance(self):
        manifest = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        records = [
            record for record in manifest["skill_syncs"]
            if record["source_revision"] == SOURCE_REVISION
        ]
        self.assertEqual(len(records), 1)
        self.assertEqual(set(records[0]["added_skills"]), ADDED_SKILLS)
        for name in ADDED_SKILLS:
            relative = f".agents/skills/{name}/SKILL.md"
            entry = manifest["imported_files"][relative]
            self.assertEqual(entry["source_revision"], SOURCE_REVISION)
            self.assertEqual(entry["source_path"], relative)
            self.assertRegex(entry["source_sha256"], r"^[0-9a-f]{64}$")

    def test_requested_skills_have_discovery_and_current_integrity(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        integrity = json.loads((ROOT / ".agents/catalog/integrity.json").read_text())["files"]
        routes = (ROOT / ".agents/contracts/routing.md").read_text()
        for name in ADDED_SKILLS:
            with self.subTest(skill=name):
                self.assertIn(name, catalog)
                self.assertIn(name, lock)
                self.assertIn(f"`{name}`", routes)
                relative = f".agents/skills/{name}/SKILL.md"
                digest = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
                self.assertEqual(integrity[relative], digest)
                self.assertEqual(lock[name]["computedHash"], digest)
                alias = ROOT / ".claude/skills" / name
                self.assertTrue(alias.is_symlink())
                self.assertEqual(alias.resolve(), (ROOT / relative).parent)

    def test_no_unrequested_specialist_or_second_voice_skill_is_installed(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"]
        for name in (
            "color-grade-palettes",
            "seed-genjutsu",
            "seedance-virtual-portrait",
            "microdrama-localize",
            "roblox-style-voice",
        ):
            with self.subTest(skill=name):
                self.assertNotIn(name, catalog)
                self.assertFalse((ROOT / ".agents/skills" / name).exists())
        self.assertIn("story-short-voice", catalog)
        self.assertIn("narrated-animated-short", catalog)
        self.assertNotIn("media-review", catalog)

    def test_standalone_lighting_does_not_dispatch_an_absent_grading_skill(self):
        entry = (ROOT / ".agents/skills/seedance-lighting-presets/SKILL.md").read_text()
        self.assertNotIn("use color-grade-palettes", entry)
        routing = (ROOT / ".agents/contracts/routing.md").read_text()
        self.assertIn("`color-grade-palettes` is not installed", routing)

    def test_audio_prompting_requires_explicit_selection_without_generation(self):
        text = (ROOT / ".agents/skills/seed-audio-15-prompt/SKILL.md").read_text()
        for boundary in (
            "only when Seed Audio 1.5 is explicitly selected",
            "does not select a model, authorize generation",
            "do not call APIs",
            "Never claim to have watched a video or listened",
        ):
            with self.subTest(boundary=boundary):
                self.assertIn(boundary, text)
        guide = (ROOT / ".agents/AGENTS.md").read_text()
        self.assertIn("outside automated sync allowlists", guide)

    def test_unchanged_prompt_leaves_keep_all_source_bytes(self):
        manifest = json.loads((ROOT / ".agents/catalog/migration.json").read_text())
        for name in (
            "seedance-lens-presets",
            "seedance-fight-choreography",
            "seed-audio-15-prompt",
        ):
            for path in (ROOT / ".agents/skills" / name).rglob("*"):
                if not path.is_file():
                    continue
                relative = path.relative_to(ROOT).as_posix()
                with self.subTest(path=relative):
                    self.assertEqual(
                        hashlib.sha256(path.read_bytes()).hexdigest(),
                        manifest["imported_files"][relative]["source_sha256"],
                    )


if __name__ == "__main__":
    unittest.main()

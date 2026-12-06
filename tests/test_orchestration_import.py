from __future__ import annotations

import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
CONTRACTS = ROOT / ".agents/contracts"
sys.path.insert(0, str(ROOT / ".agents/scripts"))

import production_post
import validate_workspace


def prose(path):
    return " ".join(path.read_text().split())


class OrchestrationImportTests(unittest.TestCase):
    def test_owned_bundles_have_valid_metadata_and_resolvable_local_links(self):
        documents = [
            SKILLS / name / "SKILL.md"
            for name in ("template-factory", "production-localize")
        ]
        for document in documents:
            with self.subTest(document=document):
                metadata, findings = validate_workspace.validate_skill(document)
                self.assertEqual(findings, [])
                self.assertIn("Orchestrat", metadata["description"])
                self.assertLess(len(document.read_text().splitlines()), 250)
        documents.extend(CONTRACTS / name for name in (
            "generation-access.md", "production-localization.md",
        ))
        inventory = validate_workspace.read_inventory(ROOT, None)
        inventory.update(path.relative_to(ROOT).as_posix() for path in documents)
        self.assertEqual(validate_workspace.validate_links(ROOT, documents, inventory), [])

    def test_template_keeps_generic_direct_video_and_explicit_storyboard_routes(self):
        text = prose(SKILLS / "template-factory/SKILL.md")
        for requirement in (
            "**direct video reference**",
            "only when the user explicitly asks for a storyboard",
            "Use `seedance-prompt`",
            "Use `seedream-storyboard`",
            "planning and review material",
            "never generation references",
            "Board-only requests stop at the board",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

    def test_missing_transformation_dependency_returns_bounded_handoff(self):
        text = prose(SKILLS / "template-factory/SKILL.md")
        for requirement in (
            "`seed-genjutsu` is not installed",
            "cannot execute",
            "character swaps, restyle and motion transfer",
            "Do not install it or reconstruct its two-stage scene recipe",
            "bounded handoff",
            "source inventory",
            "requested changes",
            "unresolved requirements",
            "not a substitute for the unavailable transformation",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)
        self.assertNotIn("../seed-genjutsu/", text)
        self.assertNotIn("scene image is default-on", text.lower())
        self.assertFalse((SKILLS / "seed-genjutsu").exists())

    def test_template_prompt_only_and_generation_safeguards_stay_distinct(self):
        text = prose(SKILLS / "template-factory/SKILL.md")
        for requirement in (
            "no extraction, upload, generation or registration",
            "explicit model pins",
            "Unknown/unsupported support remains pending",
            "Preserve native and supplied audio unchanged",
            "required canon",
            "prepare_request.py --register",
            'resolution: "480p"',
            "draft: true",
            "draft-promotion.md",
            "generation-access.md",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)

    def test_lumina_is_explicit_available_and_not_a_dependency_bypass(self):
        text = prose(CONTRACTS / "generation-access.md")
        for requirement in (
            "explicitly requested standalone Template Factory",
            "actually available",
            "not installed by this repository",
            "does not supply missing specialist skills",
            "Never automatically fall back",
            "submission_unknown",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)
        ui = validate_workspace.YAML(typ="safe").load(
            (SKILLS / "template-factory/agents/openai.yaml").read_text()
        )["interface"]["default_prompt"]
        self.assertIn("$template-factory", ui)
        self.assertIn("unavailable", ui)

    def test_template_evaluations_cover_the_destination_dependency_gap(self):
        cases = validate_workspace.load_evaluations(
            SKILLS / "template-factory/evals/evals.json"
        )
        self.assertTrue(set(range(1, 11)) <= {case["id"] for case in cases})
        blocked = [
            case for case in cases
            if "seed-genjutsu" in case["expected_output"]
            and "handoff" in case["expected_output"]
        ]
        for scenario in ("character", "restyle", "motion", "storyboard"):
            with self.subTest(scenario=scenario):
                self.assertTrue(any(scenario in case["prompt"].lower() for case in blocked))
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["expected_output"].strip())
                self.assertTrue(case["assertions"])
                self.assertNotIn("observed_decisions", case)

    def test_localization_routes_only_to_destination_support(self):
        skill = prose(SKILLS / "production-localize/SKILL.md")
        contract = prose(CONTRACTS / "production-localization.md")
        for text in (skill, contract):
            with self.subTest(text=text[:70]):
                self.assertIn("`microdrama-localize` is not installed", text)
                self.assertIn("do not dispatch", text)
                self.assertIn("production_post.py", text)
                self.assertIn("localization.schema.json", text)
                self.assertIn(".agents/support/subtitles/", text)
                self.assertNotIn("retained `microdrama-localize`", text)
                self.assertNotIn("Retain `microdrama-localize`", text)
        self.assertIn("`film-production`", skill)
        self.assertIn("no new workflow values", contract)
        self.assertFalse((SKILLS / "microdrama-localize").exists())

    def test_localization_preserves_generation_audio_canon_and_review_boundaries(self):
        text = prose(SKILLS / "production-localize/SKILL.md")
        for requirement in (
            "generation-access.md",
            "explicit model pins",
            "native Draft",
            'resolution: "480p"',
            "draft: true",
            "unchanged canon",
            "preserve background stems and patch changed lines only",
            "never invent dialogue",
            "task_ids.json",
            "never duplicate a paid operation",
            "not speech quality",
            "unresolved",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, text)
        contract = prose(CONTRACTS / "production-localization.md")
        self.assertIn("plain 480p is not native Draft", contract)
        self.assertIn("Source hashes must be the pre-work hashes", contract)


class LocalizationRuntimeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.project = Path(directory.name)
        (self.project / "master.bin").write_bytes(b"source master, not media QA")
        (self.project / "lines.json").write_text(json.dumps({
            "schema_version": 1,
            "offset_s": 0,
            "lines": [{
                "id": "short-line-010",
                "speaker": "Speaker",
                "start_s": 0.5,
                "end_s": 2.5,
                "text": {"en": "Hello.", "es": "Hola."},
            }],
        }))
        (self.project / "localized.srt").write_text(
            "1\n00:00:00,500 --> 00:00:02,500\nHola.\n"
        )
        self.record = {
            "schema_version": 1,
            "unit_id": "short",
            "target_language": "es",
            "route": "subtitles",
            "source_master": self.asset("master.bin"),
            "source_inputs": [self.asset("lines.json")],
            "outputs": [self.asset("localized.srt")],
            "lip_sync": {"verdict": "not_applicable", "evidence": []},
            "cultural_review": {
                "status": "unverified", "evidence": [],
                "note": "Synthetic fixture; no native-speaker review.",
            },
        }

    def asset(self, relative):
        return {
            "path": relative,
            "sha256": hashlib.sha256((self.project / relative).read_bytes()).hexdigest(),
        }

    def findings(self, record=None, unit="short"):
        return production_post.validate_localization(
            self.project, self.record if record is None else record, unit_id=unit,
        )

    def run_script(self, relative, *arguments):
        return subprocess.run(
            [sys.executable, "-B", str(ROOT / relative), *map(str, arguments)],
            cwd=ROOT, capture_output=True, text=True, check=False, timeout=30,
        )

    def test_valid_record_is_read_only_and_never_an_approval(self):
        original = copy.deepcopy(self.record)
        files = {path.name: path.read_bytes() for path in self.project.iterdir()}
        self.assertEqual(self.findings(), [])
        self.assertEqual(self.record, original)
        self.assertEqual(
            {path.name: path.read_bytes() for path in self.project.iterdir()}, files,
        )

    def test_invalid_empty_and_incomplete_records_fail_closed(self):
        for record in (None, {}, [], dict(self.record, outputs=[])):
            with self.subTest(record=record):
                findings = production_post.validate_localization(self.project, record)
                self.assertTrue(findings)
                self.assertEqual({finding.code for finding in findings}, {"schema"})

    def test_source_drift_and_foreign_unit_are_rejected(self):
        (self.project / "master.bin").write_bytes(b"changed source")
        self.assertIn("stale", {finding.code for finding in self.findings()})
        self.assertIn("scope", {finding.code for finding in self.findings(unit="other")})

    def test_missing_and_traversing_output_paths_are_rejected(self):
        for relative in ("missing.srt", "../outside.srt", "/outside.srt"):
            with self.subTest(relative=relative):
                record = copy.deepcopy(self.record)
                record["outputs"][0]["path"] = relative
                self.assertIn("path", {finding.code for finding in self.findings(record)})

    def test_source_aliases_are_rejected_by_path_symlink_and_hardlink(self):
        source = self.project / "master.bin"
        (self.project / "symlink.bin").symlink_to(source)
        (self.project / "hardlink.bin").hardlink_to(source)
        for relative in ("master.bin", "symlink.bin", "hardlink.bin"):
            with self.subTest(relative=relative):
                record = copy.deepcopy(self.record)
                record["outputs"] = [self.asset(relative)]
                self.assertIn(
                    "preservation", {finding.code for finding in self.findings(record)},
                )

    def test_route_specific_lip_sync_needs_actual_evidence(self):
        for route, accepted, rejected in (
            ("revoice", "approximate", "native"),
            ("regenerate", "native", "approximate"),
        ):
            with self.subTest(route=route):
                record = copy.deepcopy(self.record)
                record["route"] = route
                record["lip_sync"]["verdict"] = "unverified"
                self.assertEqual(self.findings(record), [])
                record["lip_sync"]["verdict"] = accepted
                self.assertIn("evidence", {item.code for item in self.findings(record)})
                record["lip_sync"]["verdict"] = rejected
                self.assertIn("lip_sync", {item.code for item in self.findings(record)})

    def test_shared_subtitle_cli_and_localization_cli_round_trip(self):
        preserved = {
            name: (self.project / name).read_bytes()
            for name in ("master.bin", "lines.json")
        }
        result = self.run_script(
            ".agents/skills/subtitle-sidecars/scripts/make_subtitles.py",
            "--input", self.project / "lines.json", "--master-stem", "master-v02",
            "--language", "es", "--format", "both", "--overlap", "error",
            "--out-dir", self.project / "out",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["warnings"], [])
        self.assertEqual(len(report["files"]), 2)
        self.assertEqual(
            (self.project / "out/master-v02.es.srt").read_text(),
            (self.project / "localized.srt").read_text(),
        )
        self.record["outputs"] = [
            self.asset(Path(item["path"]).relative_to(self.project).as_posix())
            for item in report["files"]
        ]
        (self.project / "record.json").write_text(json.dumps(self.record))
        result = self.run_script(
            ".agents/scripts/production_post.py", "localization", self.project,
            "--record", "record.json", "--unit", "short",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout), {
            "valid": True, "review_status": "not_evaluated", "findings": [],
        })
        for name, content in preserved.items():
            self.assertEqual((self.project / name).read_bytes(), content)
        self.assertFalse((self.project / "studio").exists())
        self.assertFalse((self.project / "task_ids.json").exists())

    def test_localization_cli_reports_missing_record_without_writes(self):
        before = set(self.project.iterdir())
        result = self.run_script(
            ".agents/scripts/production_post.py", "localization", self.project,
            "--record", "missing.json", "--unit", "short",
        )
        self.assertEqual(result.returncode, 2)
        report = json.loads(result.stdout)
        self.assertFalse(report["valid"])
        self.assertEqual(report["review_status"], "not_evaluated")
        self.assertEqual(report["findings"][0]["code"], "record")
        self.assertEqual(set(self.project.iterdir()), before)


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/showcase-html"
SUPPORT = ROOT / ".agents/support/showcase-html"
GENERATOR = SUPPORT / "scripts/generate_showcase.py"
SUPPORT_FILES = {
    "assets/byteplus-logo.svg",
    "assets/production-canvas.json",
    "assets/review-page.css",
    "references/production-canvas.md",
    "references/schema.md",
    "renderer.js",
    "scripts/generate_showcase.py",
    "scripts/portfolio.py",
    "scripts/selection_service.py",
    "scripts/stage_lock.py",
    "template.html",
}


class PageResources(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tags: list[str] = []
        self.resources: list[tuple[str, str]] = []

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        self.tags.append(tag)
        attributes = dict(attrs)
        value = attributes.get("href" if tag == "link" else "src")
        if value is not None and tag in {"link", "img", "audio", "video", "script"}:
            self.resources.append((tag, value))


class ShowcaseImportTests(unittest.TestCase):
    def test_skill_is_discovery_only_and_support_has_the_complete_runtime(self):
        files = {
            path.relative_to(BUNDLE).as_posix()
            for path in BUNDLE.rglob("*")
            if path.is_file()
        }
        self.assertEqual(files, {"SKILL.md", "agents/openai.yaml"})
        for relative in SUPPORT_FILES:
            with self.subTest(path=relative):
                self.assertTrue((SUPPORT / relative).is_file())
                self.assertFalse((BUNDLE / relative).exists())

    def test_metadata_and_ui_keep_new_productions_on_studio(self):
        text = (BUNDLE / "SKILL.md").read_text()
        metadata = YAML(typ="safe").load(text.split("---", 2)[1])
        self.assertEqual(set(metadata), {"name", "description"})
        self.assertEqual(metadata["name"], BUNDLE.name)
        self.assertLessEqual(len(metadata["description"]), 200)
        self.assertNotRegex(metadata["description"], r": |[<>]|TODO")
        self.assertIn("legacy", metadata["description"].lower())
        interface = YAML(typ="safe").load(
            (BUNDLE / "agents/openai.yaml").read_text()
        )["interface"]
        self.assertIn("$showcase-html", interface["default_prompt"])
        self.assertIn("Studio", interface["default_prompt"])
        self.assertNotIn("every production stage", interface["short_description"])

    def test_instructions_bound_legacy_initialization_and_use_shared_commands(self):
        text = (BUNDLE / "SKILL.md").read_text()
        prose = " ".join(text.split())
        for requirement in (
            "New registered productions use Studio",
            "Do not create a production `showcase.json`",
            "`--init` is legacy-only",
            "Do not use `--serve` for Studio",
            "never a Studio stage gate",
            "no script, no server",
            "test_showcase*.py",
            "--no-sync",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, prose)
        self.assertNotIn(
            "Create `showcase.json` and `index.html` when a production project is initialized",
            prose,
        )
        self.assertNotIn("uv sync", text)
        self.assertNotIn("SHOWCASE_BROWSER_SMOKE", text)
        self.assertNotIn(".agents/skills/showcase-html/scripts/", text)
        for script in ("generate_showcase.py", "stage_lock.py", "portfolio.py"):
            self.assertIn(f".agents/support/showcase-html/scripts/{script}", text)
        self.assertLess(len(text.splitlines()), 250)

    def test_skill_links_resolve_to_shared_docs_and_commands_exist(self):
        text = (BUNDLE / "SKILL.md").read_text()
        links = re.findall(r"\]\(([^)]+)\)", text)
        self.assertIn("../../support/showcase-html/references/schema.md", links)
        self.assertIn("../../support/showcase-html/references/production-canvas.md", links)
        for target in links:
            with self.subTest(target=target):
                path = (BUNDLE / target.split("#", 1)[0]).resolve()
                self.assertTrue(path.is_relative_to(ROOT.resolve()))
                self.assertTrue(path.is_file())
        for command in re.findall(r"\.agents/[\w/.-]+\.py", text):
            self.assertTrue((ROOT / command).is_file(), command)
        self.assertTrue(text.isascii())
        self.assertEqual(text.count("```") % 2, 0)

    def test_studio_and_showcase_resolve_the_same_selection_service_and_assets(self):
        result = subprocess.run(
            [
                sys.executable,
                "-B",
                "-c",
                (
                    "import json, sys; "
                    "sys.path.insert(0, sys.argv[1]); "
                    "import studio_project; "
                    "service = studio_project.selection_service(); "
                    "import generate_showcase; "
                    "print(json.dumps({"
                    "'selection': service.__file__, "
                    "'generator': generate_showcase.__file__, "
                    "'studio_css': str(studio_project.REVIEW_PAGE_CSS), "
                    "'quick_css': str(generate_showcase.REVIEW_PAGE_CSS), "
                    "'template': str(generate_showcase.TEMPLATE), "
                    "'renderer': str(generate_showcase.RENDERER)}))"
                ),
                str(ROOT / ".agents/scripts"),
            ],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        paths = json.loads(result.stdout)
        expected = {
            "selection": "scripts/selection_service.py",
            "generator": "scripts/generate_showcase.py",
            "studio_css": "assets/review-page.css",
            "quick_css": "assets/review-page.css",
            "template": "template.html",
            "renderer": "renderer.js",
        }
        self.assertEqual(set(paths), set(expected))
        for name, relative in expected.items():
            self.assertEqual(Path(paths[name]).resolve(), (SUPPORT / relative).resolve())


class ShowcaseGalleryTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="showcase-import-")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.project = self.root / "synthetic production"
        self.project.mkdir()
        (self.project / "project.md").write_text("# Synthetic fixture\n")
        studio = self.project / "studio"
        studio.mkdir()
        (studio / "index.html").write_text("<main>Existing Studio composition</main>")
        self.media = self.project / "media"
        self.media.mkdir()
        self.image = self.media / "frame & reference.svg"
        self.image.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16">'
            '<rect width="16" height="16" fill="#123456"/></svg>'
        )
        self.audio = self.media / "tone.wav"
        with wave.open(str(self.audio), "wb") as output:
            output.setnchannels(1)
            output.setsampwidth(2)
            output.setframerate(8000)
            output.writeframes(b"\x00\x00" * 800)
        self.output = self.project / "review" / "comparison.html"

    def snapshot(self):
        return {
            path.relative_to(self.root).as_posix(): hashlib.sha256(
                path.read_bytes()
            ).hexdigest()
            for path in self.root.rglob("*")
            if path.is_file()
        }

    def run_gallery(self, *arguments):
        return subprocess.run(
            [sys.executable, "-B", str(GENERATOR), *map(str, arguments)],
            cwd=self.root,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

    def test_quick_gallery_writes_static_html_css_and_preserves_production(self):
        before = self.snapshot()
        result = self.run_gallery(
            "--quick", self.image, self.audio, "--out", self.output
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        page = PageResources()
        page.feed(self.output.read_text())
        self.assertNotIn("script", page.tags)
        self.assertNotIn("form", page.tags)
        self.assertNotIn("button", page.tags)
        resources = {}
        for tag, value in page.resources:
            parsed = urlsplit(value)
            self.assertEqual((parsed.scheme, parsed.netloc), ("", ""))
            self.assertFalse(Path(unquote(parsed.path)).is_absolute())
            resources[tag] = (self.output.parent / unquote(parsed.path)).resolve()
        self.assertEqual(
            resources,
            {
                "link": self.output.with_suffix(".css").resolve(),
                "img": self.image.resolve(),
                "audio": self.audio.resolve(),
            },
        )
        self.assertEqual(
            self.output.with_suffix(".css").read_bytes(),
            (SUPPORT / "assets/review-page.css").read_bytes(),
        )
        after = self.snapshot()
        for relative, digest in before.items():
            self.assertEqual(after[relative], digest)
        self.assertEqual(
            set(after) - set(before),
            {
                self.output.relative_to(self.root).as_posix(),
                self.output.with_suffix(".css").relative_to(self.root).as_posix(),
            },
        )
        self.assertEqual(list(self.root.rglob("showcase.json")), [])
        self.assertEqual(list(self.root.rglob("selection*")), [])

    def test_missing_quick_input_fails_without_writing_output_or_state(self):
        before = self.snapshot()
        result = self.run_gallery(
            "--quick", self.media / "missing.png", "--out", self.output
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("no valid media files found", result.stderr)
        self.assertEqual(self.snapshot(), before)
        self.assertFalse(self.output.parent.exists())

    def test_empty_quick_input_fails_without_writes(self):
        before = self.snapshot()
        result = self.run_gallery("--quick", "--out", self.output)
        self.assertEqual(result.returncode, 2)
        self.assertIn("expected at least one argument", result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_quick_rejects_stateful_flags_before_creating_files(self):
        before = self.snapshot()
        for arguments in (
            ("--serve",),
            ("--apply", "{}"),
            ("--stage", "brief-development"),
            ("--stage-decision", "{}"),
            ("--set-approval-mode", "approve_for_me"),
            ("--init",),
            ("--check",),
        ):
            with self.subTest(arguments=arguments):
                result = self.run_gallery(
                    "--quick", self.image, "--out", self.output, *arguments
                )
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(self.snapshot(), before)

    def test_missing_legacy_manifest_is_not_implicitly_initialized(self):
        before = self.snapshot()
        result = self.run_gallery(self.project, "--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("showcase.json", result.stderr + result.stdout)
        self.assertEqual(self.snapshot(), before)

    @unittest.skipUnless(
        shutil.which("ffmpeg") and shutil.which("ffprobe"),
        "Synthetic video fixture requires existing FFmpeg and ffprobe",
    )
    def test_quick_video_gallery_has_relative_player_and_probe_metadata(self):
        video = self.media / "take 01.mp4"
        fixture = subprocess.run(
            [
                "ffmpeg", "-v", "error", "-nostdin",
                "-f", "lavfi", "-i", "color=c=blue:s=32x32:r=4",
                "-t", "0.5", "-an", "-c:v", "libx264",
                "-pix_fmt", "yuv420p", str(video),
            ],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(fixture.returncode, 0, fixture.stderr)
        before = self.snapshot()
        result = self.run_gallery("--quick", video, "--out", self.output)
        self.assertEqual(result.returncode, 0, result.stderr)
        text = self.output.read_text()
        page = PageResources()
        page.feed(text)
        self.assertEqual(page.tags.count("video"), 1)
        self.assertIn(("video", "../media/take%2001.mp4"), page.resources)
        self.assertIn("32x32", text)
        self.assertRegex(text, r"\b4(?:\.0)?fps\b")
        self.assertNotIn("script", page.tags)
        after = self.snapshot()
        for relative, digest in before.items():
            self.assertEqual(after[relative], digest)
        self.assertEqual(list(self.root.rglob("showcase.json")), [])


if __name__ == "__main__":
    unittest.main()

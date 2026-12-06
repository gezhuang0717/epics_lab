"""Manual export trust-boundary checks; no conversion or device is started."""
import base64
import importlib.util
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
import subprocess
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("manual_library", ROOT / "tools/build_manual_library.py")
library = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(library)


class ManualLibraryTests(unittest.TestCase):
    def test_long_heading_is_not_wrapped_in_fragile_latex_command(self):
        with tempfile.TemporaryDirectory(prefix="manual-heading-check-", dir=ROOT / "evidence") as directory:
            folder = Path(directory)
            filter_path = folder / "paper.lua"
            filter_path.write_text(library.PAPER_FILTER)
            result = subprocess.run([str(library.PANDOC), "--from=markdown", "--to=latex", "--lua-filter", str(filter_path)],
                                    input="## Installation and troubleshooting\n\nsynthetic_configuration\n", text=True, capture_output=True, check=True)
            self.assertIn("Installation and troubleshooting", " ".join(result.stdout.split()))
            self.assertNotIn(r"\seqsplit{troubleshooting}", result.stdout)
            self.assertIn(r"\seqsplit{synthetic\_configuration}", result.stdout)

    def test_dependencies_cannot_escape_release(self):
        with self.assertRaisesRegex(ValueError, "outside this release"):
            library.local_path(ROOT / "../outside.md")

    def test_manual_links_keep_edition_language_and_fragment(self):
        with tempfile.TemporaryDirectory(prefix="manual-check-", dir=ROOT / "evidence") as directory:
            folder = Path(directory)
            source = folder / "first.md"
            source.write_text("# First\n")
            target = folder / "next.md"
            target.write_text("# Next\n")
            chinese = folder / "next-zh.md"
            chinese.write_text("# 下一步\n")
            records = [{"id": "next", "source_en": str(target.relative_to(ROOT)),
                        "source_zh": str(chinese.relative_to(ROOT))}]
            prepared, inputs = library.prepare(source, "[Next](next.md#setup)", "pdf", records, folder, {})
            self.assertEqual(prepared.read_text(), "[Next](<next_EN.pdf#setup>)")
            self.assertEqual(inputs, {})

    def test_local_dependencies_are_hash_bound_and_external_links_unchanged(self):
        with tempfile.TemporaryDirectory(prefix="manual-check-", dir=ROOT / "evidence") as directory:
            folder = Path(directory)
            source = folder / "first.md"
            source.write_text("# First\n")
            target = folder / "data.csv"
            target.write_text("value\n1\n")
            prepared, inputs = library.prepare(source, "[Data](data.csv) [Official](https://epics-controls.org)", "html", [], folder, {})
            self.assertIn("https://epics-controls.org", prepared.read_text())
            self.assertEqual(inputs[str(target.relative_to(ROOT))], library.digest(target))

    def test_missing_local_dependency_is_rejected(self):
        with tempfile.TemporaryDirectory(prefix="manual-check-", dir=ROOT / "evidence") as directory:
            folder = Path(directory)
            source = folder / "first.md"
            with self.assertRaisesRegex(ValueError, "Broken source link"):
                library.prepare(source, "[Missing](missing.md)", "md", [], folder, {})

    def test_shrinking_render_archives_stale_pages_and_counts_current_pdf(self):
        with tempfile.TemporaryDirectory(prefix="manual-render-check-", dir=ROOT / "evidence") as directory:
            folder = Path(directory)
            base = folder / "sample"
            base.with_suffix(".pdf").write_bytes(b"PDF page count supplied by isolated reader fixture")
            (folder / "pdf").mkdir()
            (folder / "pdf/page-9.png").write_bytes(b"previous render")
            def render(*args, **kwargs):
                (folder / "pdf/page-1.png").write_bytes(base64.b64decode(
                    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aWZkAAAAASUVORK5CYII="))
            image = MagicMock()
            dependencies = {
                "pypdf": SimpleNamespace(PdfReader=lambda _: SimpleNamespace(pages=[object()])),
                "PIL": SimpleNamespace(Image=SimpleNamespace(new=lambda *args: image, open=lambda _: image),
                                       ImageDraw=SimpleNamespace(Draw=lambda _: MagicMock())),
            }
            with patch.object(library, "run", side_effect=render), patch.dict(sys.modules, dependencies):
                receipt = library.render_export(base, "pdf", folder, None, {}, 110)
            self.assertEqual(receipt["pages"], 1)
            self.assertFalse((folder / "pdf/page-9.png").exists())
            self.assertEqual(len(list((folder / "previous-renders").glob("pdf-*/page-9.png"))), 1)


if __name__ == "__main__":
    unittest.main()

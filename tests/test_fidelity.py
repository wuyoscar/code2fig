# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Run with uv run tests/test_fidelity.py. No external artwork required."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pymupdf as pdf

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "code2fig-reproduce" / "scripts"


class FidelityTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        with pdf.open() as doc:
            page = doc.new_page(width=200, height=100)
            page.draw_line((20, 30), (70, 30), width=0.5, dashes="[3 2] 1")
            page.draw_line((25, 10), (25, 60))
            page.insert_text((35, 25), "Label", fontsize=8)
            page.draw_rect((145, 5, 190, 20), fill=(1, 0, 0))
            doc.save(self.work / "source.pdf")

    def invoke(self, script, *args, ok=True, failure=2):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / script), *args],
            cwd=self.work,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0 if ok else failure, result.stderr)

    def test_measure_preserves_centerlines_and_baselines(self):
        self.invoke("measure.py", "source.pdf", "--clip", "15", "5", "95", "65", "--out", "m.json")
        data = json.loads((self.work / "m.json").read_text())
        self.assertEqual([p["rect"] for p in data["paths"]], [[20, 30, 70, 30], [25, 10, 25, 60]])
        self.assertIn("3 2", data["paths"][0]["dashes"])
        self.assertEqual(data["text_runs"][0]["origin"], [35, 25])
        self.invoke("measure.py", "source.pdf", "--page", "0", "--out", "invalid.json", ok=False)

    def test_exact_checks_the_export_and_keeps_the_proof(self):
        args = ("source.pdf", "drawing.pdf", "--exact", "--out", "proof.pdf", "--force")
        src = self.work / "source.pdf"
        dest = self.work / "drawing.pdf"
        dest.write_bytes(src.read_bytes())
        self.invoke("pair.py", *args)
        for change in ("hairline", "bounds"):
            with pdf.open(src) as doc:
                if change == "hairline":
                    doc[0].draw_line((3, 3), (5, 3), width=0.1)
                else:
                    doc[0].set_cropbox(pdf.Rect(0, 0, 199, 100))
                doc.save(dest)
            self.invoke("pair.py", *args, ok=False, failure=1)
            with pdf.open(self.work / "proof.pdf") as proof:
                self.assertEqual(len(proof), 1)

    def test_refresh_comparison_after_edit(self):
        args = ["source.pdf", "drawing.pdf", "--grid", "2", "1", "--out", "pair.pdf"]
        src = self.work / "source.pdf"
        original = src.read_bytes()
        dest = self.work / "drawing.pdf"
        dest.write_bytes(original)
        self.invoke("pair.py", *args)
        with pdf.open(src) as doc:
            doc[0].insert_text((125, 80), "Revision")
            doc.save(dest)
        self.invoke("pair.py", *args, ok=False)
        self.invoke("pair.py", *args, "--force")
        with pdf.open(self.work / "pair.pdf") as doc:
            self.assertEqual(len(doc), 3)
            self.assertNotIn("Revision", doc[1].get_text())
            self.assertIn("Revision", doc[2].get_text())
            self.assertFalse(doc[2].get_images())
        self.invoke("pair.py", *args[:2], "--out", "source.pdf", "--force", ok=False)
        self.assertEqual(src.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()

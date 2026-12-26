"""Offline smoke tests. Run with python3 -m unittest discover -s tests."""
import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
EXAMPLES = SKILLS / "ux-cro-audit/examples"
CALC = SKILLS / "ux-audit-analytics/scripts/funnel.py"
PDF = SKILLS / "ux-audit-review/scripts/check_pdf.py"


def run(*args):
    return subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True)


class ReleaseTest(unittest.TestCase):
    def test_collection(self):
        sections = json.loads((ROOT / "skills.sh.json").read_text())["groupings"]
        found = [n for s in sections for n in s["skills"]]
        self.assertEqual(len(found), 11)
        self.assertCountEqual(found, [p.parent.name for p in SKILLS.glob("*/SKILL.md")])
        for name in found:
            folder = SKILLS / name
            self.assertIn(f"\nname: {name}\n", (folder / "SKILL.md").read_text())
            self.assertIn(f"${name} ", (folder / "agents/openai.yaml").read_text())
            for f in folder.rglob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", f.read_text()):
                    if not link.startswith("https://"):
                        resource = (f.parent / link.split("#")[0]).resolve()
                        self.assertTrue(resource.is_relative_to(folder) and resource.is_file(), link)

    def test_standalone_assets(self):
        main = SKILLS / "ux-cro-audit"
        for source, copy in [
            (main / "assets/report-template.md", SKILLS / "ux-audit-report/assets/report-template.md"),
            (EXAMPLES / "course-booking/funnel.csv", SKILLS / "ux-audit-analytics/assets/funnel.csv"),
        ]:
            self.assertEqual(source.read_bytes(), copy.read_bytes())

    def test_matrix(self):
        with (SKILLS / "ux-audit-accessibility/assets/wcag22.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 55)
        self.assertEqual(len({r["kryterium"] for r in rows}), 55)
        self.assertEqual({r["wynik"] for r in rows}, {"niezweryfikowane"})

    def test_course_funnel(self):
        output = run(CALC, EXAMPLES / "course-booking/funnel.csv")
        self.assertEqual(output.returncode, 0)
        self.assertIn("27\t30.00%\t63\t11.25%", output.stdout)
        self.assertIn("36\t50.00%\t36\t30.00%", output.stdout)

    def test_missing_and_zero_counts(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "sample.csv"
            initial = "segment,unit,step,count\nx,users,entry,3\nx,users,choice,"
            for invalid in ("", "4", "-1"):
                f.write_text(initial + invalid)
                self.assertEqual(run(CALC, f).returncode, 2)
            f.write_text(initial + "0\nx,users,click,0")
            self.assertIn("click\t0\tn/d\t0\t0.00%", run(CALC, f).stdout)

    def test_pdf_unavailable(self):
        result = run("-S", PDF, "no-file.pdf")
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()

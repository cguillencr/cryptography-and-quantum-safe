import csv
import unittest
from pathlib import Path


class GroundTruthTest(unittest.TestCase):
    def test_reference_matches_table(self):
        folder = Path(__file__).resolve().parents[1] / "labs" / "ground-truth"
        with (folder / "ground-truth-v0.1.csv").open(encoding="utf-8-sig", newline="") as f:
            header, *cases = csv.reader(f)
        self.assertEqual(len(header), 8)
        self.assertEqual(len(cases), 48)
        self.assertEqual(len({row[0] for row in cases}), 48)
        guide = (folder / "README.md").read_text()
        for row in cases:
            self.assertEqual(len(row), 8)
            self.assertEqual(guide.count("| " + " | ".join(row[:6]) + " |"), 1, row[0])

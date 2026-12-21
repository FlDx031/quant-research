import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "shrinkage"


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


class TestExample(unittest.TestCase):
    def test_cli_matches_all_reference_metrics(self):
        with tempfile.TemporaryDirectory() as work:
            output = Path(work) / "results.csv"
            subprocess.run(
                [sys.executable, str(EXAMPLE / "experiment.py"), "--output", str(output)],
                cwd=work, check=True, capture_output=True, text=True,
            )
            actual, expected = read_rows(output), read_rows(EXAMPLE / "expected.csv")
        self.assertEqual(len(actual), 6)
        self.assertEqual(len(actual), len(expected))
        for row, ref in zip(actual, expected):
            self.assertEqual(set(row), set(ref))
            for key, value in ref.items():
                self.assertAlmostEqual(float(row[key]), float(value), places=11, msg=key)
            self.assertLessEqual(float(row["oracle_variance"]), float(row["sample_mean_variance"]))

    def test_known_direction_and_baseline(self):
        rows = read_rows(EXAMPLE / "expected.csv")
        no_factor = [row for row in rows if float(row["rho"]) == 0]
        self.assertEqual(len(no_factor), 3)
        for row in no_factor:
            self.assertAlmostEqual(float(row["equal_weight_variance"]), 1 / 20)
        reversal = [row for row in rows if float(row["rho"]) == 0.5 and int(row["n"]) == 500]
        self.assertEqual(len(reversal), 1)
        self.assertGreater(float(reversal[0]["mc95_low"]), 0)


if __name__ == "__main__":
    unittest.main()

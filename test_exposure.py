import json
from pathlib import Path
import unittest

import exposure as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_incomplete_row(self):
        self.sample["gully"][0].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)

    def test_separate_exposures(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["unique_exposed"],3)
        self.assertEqual(r["assets"]["Route 1"]["overlap_cells"],0)
        self.assertEqual(r["assets"]["School"]["overlap_cells"],1)


if __name__ == "__main__":
    unittest.main()

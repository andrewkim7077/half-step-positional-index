"""Tests for the pair-counting error taxonomy.

Author: ANDREW NGAO KIMENYE (Independent Researcher — Kenya)
License: MIT License
"""

import unittest

from error_taxonomy import STUDY_ITEMS, Item, classify, count, hedges_g


class TestCount(unittest.TestCase):
    def test_four_models_for_four_items(self):
        # Matches the grid regions in INSTRUCTOR-GUIDE.md.
        self.assertEqual(count(4, ordered=False, repetition=False), 6)
        self.assertEqual(count(4, ordered=False, repetition=True), 10)
        self.assertEqual(count(4, ordered=True, repetition=True), 16)
        self.assertEqual(count(4, ordered=True, repetition=False), 12)

    def test_study_answer_key(self):
        key = [count(i.x, i.ordered, i.repetition) for i in STUDY_ITEMS]
        self.assertEqual(key, [28, 15, 16, 30])


class TestClassify(unittest.TestCase):
    unordered8 = Item(8, ordered=False, repetition=False)

    def test_correct_and_blank(self):
        self.assertEqual(classify(self.unordered8, 28), "correct")
        self.assertEqual(classify(self.unordered8, None), "blank")

    def test_model_confusions(self):
        self.assertEqual(classify(self.unordered8, 56), "order confusion")
        self.assertEqual(classify(self.unordered8, 36), "repetition confusion")
        self.assertEqual(classify(self.unordered8, 64), "order and repetition confusion")

    def test_off_by_one(self):
        # C(7, 2) = 21: the learner counted one item too few.
        self.assertEqual(classify(self.unordered8, 21), "off-by-one item count")

    def test_parity_rounding(self):
        # P(8) = 3.5; rounding to 3 or 4 gives 24 or 32.
        self.assertEqual(classify(self.unordered8, 24), "parity rounding")
        self.assertEqual(classify(self.unordered8, 32), "parity rounding")

    def test_odd_count_has_no_parity_rounding(self):
        # P(9) = 4 is a whole mark, so 9 * 3 = 27 is not a rounding error.
        self.assertEqual(classify(Item(9, False, False), 27), "unclassified")

    def test_inclusive_parity_rounding(self):
        # With repetition, x = 4 gives P + 1 = 2.5; 4 * 2 = 8 and 4 * 3 = 12.
        item = Item(4, ordered=False, repetition=True)
        self.assertEqual(classify(item, 10), "correct")
        self.assertEqual(classify(item, 8), "parity rounding")


class TestHedgesG(unittest.TestCase):
    def test_undefined_for_tiny_groups(self):
        self.assertIsNone(hedges_g([1.0], [2.0, 3.0]))

    def test_sign_and_size(self):
        g = hedges_g([2, 3, 3, 4], [3, 4, 4, 5])
        self.assertGreater(g, 0)
        # d = 1 / sqrt(2/3) = 1.2247; small-sample correction 1 - 3/23.
        self.assertAlmostEqual(g, 1.2247449 * (1 - 3 / 23), places=4)


if __name__ == "__main__":
    unittest.main()

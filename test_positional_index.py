"""
Unit Test Suite for Half-Step Positional Index Library
Author: ANDREW NGAO KIMENYE (Independent Researcher — Kenya)
License: MIT License
"""

import math
import unittest
from fractions import Fraction
from positional_index import (
    condensed_pair_index,
    condensed_index_to_pair,
    pair_to_condensed_index,
    half_step_position,
    pairwise_count_safe,
    higher_order_position,
    forward_half_step_position,
    inclusive_triangular_sum,
)


class TestPositionalIndex(unittest.TestCase):
    def test_base_cases(self):
        self.assertEqual(half_step_position(1), Fraction(0, 1))
        self.assertEqual(half_step_position(2), Fraction(1, 2))
        self.assertEqual(pairwise_count_safe(1), 0)
        self.assertEqual(pairwise_count_safe(2), 1)

    def test_parity_divisibility_1_to_100(self):
        for x in range(1, 101):
            val = pairwise_count_safe(x)
            self.assertEqual(val, math.comb(x, 2))
            if x % 2 == 1:
                self.assertEqual(val % x, 0)
            else:
                self.assertEqual(val % x, x // 2)

    def test_large_integer_precision(self):
        x = 10**12 + 1
        expected = (x * (x - 1)) // 2
        self.assertEqual(pairwise_count_safe(x), expected)

    def test_3d_tetrahedral_mod3_rule(self):
        for x in range(1, 50):
            p3 = higher_order_position(x, 3)
            self.assertEqual(x * p3, math.comb(x, 3))
            if x % 3 != 0:
                self.assertEqual(p3.denominator, 1)

    def test_forward_shifted_sums(self):
        for x in range(1, 50):
            self.assertEqual(inclusive_triangular_sum(x), x * (x + 1) // 2)
            self.assertEqual(x * forward_half_step_position(x), x * (x + 1) // 2)

    def test_condensed_pair_index(self):
        for n in range(2, 15):
            pairs = ((i, j) for i in range(n) for j in range(i + 1, n))
            for offset, (i, j) in enumerate(pairs):
                self.assertEqual(condensed_pair_index(n, i, j), offset)
        for args in ((0, 0, 1), (5, -1, 1), (5, 1, 1), (5, 3, 1), (5, 1, 5)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                condensed_pair_index(*args)
        with self.assertRaises(TypeError):
            condensed_pair_index(5, 0.5, 2)

    def test_condensed_indices_round_trip(self):
        for n in range(2, 40):
            pairs = ((i, j) for i in range(n) for j in range(i + 1, n))
            for k, (i, j) in enumerate(pairs):
                self.assertEqual(pair_to_condensed_index(i, j, n), k)
                self.assertEqual(condensed_index_to_pair(k, n), (i, j))

    def test_inverse_condensed_boundaries(self):
        n = 10**30
        for i, j in ((0, 1), (0, n - 1), (1, 2), (n // 2, n // 2 + 1),
                     (n // 2, n - 1), (n - 2, n - 1)):
            k = pair_to_condensed_index(i, j, n)
            self.assertEqual(condensed_index_to_pair(k, n), (i, j))
        for k, n in ((0, 0), (0, 1), (0, -1), (-1, 5), (10, 5)):
            with self.subTest(k=k, n=n), self.assertRaises(ValueError):
                condensed_index_to_pair(k, n)
        with self.assertRaises(TypeError):
            condensed_index_to_pair(1.5, 5)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            half_step_position(0)
        with self.assertRaises(ValueError):
            pairwise_count_safe(-5)


if __name__ == "__main__":
    unittest.main()

"""
Half-Step Positional Index Library
Author: ANDREW NGAO KIMENYE (Independent Researcher — Kenya)
License: MIT License
"""

from fractions import Fraction
import math
from operator import index


def half_step_position(x: int) -> Fraction:
    """Return the zero-indexed half-step position P2(x) = (x - 1) / 2."""
    if x < 1:
        raise ValueError("x must be a positive integer >= 1")
    return Fraction(x - 1, 2)


def pairwise_count_safe(x: int) -> int:
    """Compute C(x, 2) = x * P2(x) using parity-branched overflow-safe arithmetic."""
    if x < 1:
        raise ValueError("x must be a positive integer >= 1")
    if x % 2 == 1:
        return x * ((x - 1) // 2)
    return (x // 2) * (x - 1)


def higher_order_position(x: int, k: int) -> Fraction:
    """Return the generalized k-order positional coordinate Pk(x) = C(x, k) / x."""
    if x < 1 or k < 1:
        raise ValueError("x and k must be positive integers >= 1")
    if k > x:
        return Fraction(0, 1)
    return Fraction(math.comb(x, k), x)


def forward_half_step_position(x: int) -> Fraction:
    """Return the forward-shifted position P+(x) = (x + 1) / 2 for inclusive sums T_x."""
    if x < 1:
        raise ValueError("x must be a positive integer >= 1")
    return Fraction(x + 1, 2)


def inclusive_triangular_sum(x: int) -> int:
    """Compute T_x = 1 + 2 + ... + x = x * P+(x) using overflow-safe parity branching."""
    if x < 1:
        raise ValueError("x must be a positive integer >= 1")
    if x % 2 == 1:
        return x * ((x + 1) // 2)
    return (x // 2) * (x + 1)



def condensed_pair_index(n: int, i: int, j: int) -> int:
    """Return the zero-based SciPy pdist offset for a pair with 0 <= i < j < n.

    For five items, (0, 1), (1, 2), and (3, 4) map to 0, 4, and 9.
    Indices must be integers. Reversed pairs and diagonal entries are invalid.
    """
    n, i, j = index(n), index(i), index(j)
    if not 0 <= i < j < n:
        raise ValueError("expected 0 <= i < j < n")
    return pairwise_count_safe(n) - pairwise_count_safe(n - i) + j - i - 1


if __name__ == "__main__":
    print("Half-Step Positional Index Reference Table (x = 1..15)")
    print("Author: ANDREW NGAO KIMENYE (Independent Researcher — Kenya)\n")
    print(f"{'x':>3} | {'P2(x)':>7} | {'x*P2(x)':>8} | {'P3(x)':>8} | {'x*P3(x)':>8} | {'P+(x)':>7} | {'x*P+(x)':>8}")
    print("-" * 64)
    for n in range(1, 16):
        p2 = half_step_position(n)
        c2 = pairwise_count_safe(n)
        p3 = higher_order_position(n, 3)
        c3 = math.comb(n, 3)
        pp = forward_half_step_position(n)
        tp = inclusive_triangular_sum(n)
        print(f"{n:>3} | {float(p2):>7.2f} | {c2:>8} | {float(p3):>8.3f} | {c3:>8} | {float(pp):>7.2f} | {tp:>8}")

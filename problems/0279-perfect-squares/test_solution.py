import pytest

from dp import Solution as DP
from solution import Solution as Math

SOLVERS = [DP(), Math()]
IDS = ["dp", "math"]


@pytest.mark.parametrize("solver", SOLVERS, ids=IDS)
@pytest.mark.parametrize("n,expected", [
    (12, 3),      # LeetCode example 1: 4 + 4 + 4 (greedy 9+1+1+1 would give 4)
    (13, 2),      # example 2: 4 + 9
    (1, 1),
    (7, 4),       # 7 = 4 + 1 + 1 + 1, remainder 7 mod 8
    (28, 4),      # 4 x 7
    (25, 1),
    (10000, 1),
    (9999, 4),    # 9999 = 8*1249 + 7
])
def test_examples(solver, n, expected):
    assert solver.numSquares(n) == expected


def test_math_matches_dp_up_to_10000():
    dp, math = DP(), Math()
    table = [0] + [10 ** 9] * 10000           # one DP table for every n at once
    for i in range(1, 10001):
        j = 1
        while j * j <= i:
            table[i] = min(table[i], table[i - j * j] + 1)
            j += 1
    assert all(math.numSquares(n) == table[n] for n in range(1, 10001))
    assert dp.numSquares(9973) == table[9973]


def test_never_more_than_four():
    math = Math()
    assert max(math.numSquares(n) for n in range(1, 20001)) == 4

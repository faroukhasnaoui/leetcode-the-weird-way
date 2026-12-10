import random
import string

import pytest

from sliding_window import Solution as SlidingWindow
from solution import Solution as Staircase

SOLVERS = [SlidingWindow(), Staircase()]
IDS = ["sliding_window", "staircase"]


def brute_force(s):
    best = 0
    for i in range(len(s)):
        seen = set()
        for ch in s[i:]:
            if ch in seen:
                break
            seen.add(ch)
        best = max(best, len(seen))
    return best


@pytest.mark.parametrize("solver", SOLVERS, ids=IDS)
@pytest.mark.parametrize("s,expected", [
    ("abcabcbb", 3),     # LeetCode example 1
    ("bbbbb", 1),        # example 2
    ("pwwkew", 3),       # example 3: "wke", not the subsequence "pwke"
    ("", 0),             # empty string
    (" ", 1),            # a space is a character
    ("abba", 2),         # the reason for the max
    ("dvdf", 3),
    ("tmmzuxt", 5),
])
def test_examples(solver, s, expected):
    assert solver.lengthOfLongestSubstring(s) == expected


@pytest.mark.parametrize("solver", SOLVERS, ids=IDS)
def test_random_against_brute_force(solver):
    rng = random.Random(3)
    for _ in range(2000):
        alphabet = rng.choice(["ab", "abc", "abcdef", string.ascii_lowercase, string.printable[:95]])
        s = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 40)))
        assert solver.lengthOfLongestSubstring(s) == brute_force(s)


def test_pigeonhole_bound():
    s = string.printable[:95] * 20          # every printable character, repeated
    assert Staircase().lengthOfLongestSubstring(s) == 95

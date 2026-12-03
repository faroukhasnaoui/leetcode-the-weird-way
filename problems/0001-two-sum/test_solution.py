import random

import pytest

from hashmap import Solution as HashMap
from solution import Solution as Polynomial

SOLVERS = [HashMap(), Polynomial()]


def check(nums, target, answer):
    i, j = answer
    assert i != j and 0 <= i < len(nums) and 0 <= j < len(nums)
    assert nums[i] + nums[j] == target


@pytest.mark.parametrize("solver", SOLVERS, ids=["hashmap", "polynomial"])
@pytest.mark.parametrize("nums,target", [
    ([2, 7, 11, 15], 9),          # LeetCode example 1
    ([3, 2, 4], 6),               # example 2: 3 + 3 must not count
    ([3, 3], 6),                  # example 3: same value, two indices
    ([-3, 4, 3, 90], 0),          # negative numbers
    ([0, 4, 3, 0], 0),            # zeros
    ([-10**9, 10**9, 5], 0),      # huge range -> hash map fallback
])
def test_examples(solver, nums, target):
    check(nums, target, solver.twoSum(nums, target))


@pytest.mark.parametrize("solver", SOLVERS, ids=["hashmap", "polynomial"])
def test_random_against_brute_force(solver):
    rng = random.Random(1)
    for _ in range(300):
        n = rng.randint(2, 60)
        nums = [rng.randint(-500, 500) for _ in range(n)]
        i, j = rng.sample(range(n), 2)
        target = nums[i] + nums[j]
        # keep the answer unique, as LeetCode guarantees
        pairs = [(a, b) for a in range(n) for b in range(a + 1, n) if nums[a] + nums[b] == target]
        if len(pairs) != 1:
            continue
        assert sorted(solver.twoSum(nums, target)) == list(pairs[0])

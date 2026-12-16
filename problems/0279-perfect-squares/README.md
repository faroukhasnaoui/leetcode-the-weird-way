# 279. Perfect Squares · solved with 250 years of number theory

[Problem on LeetCode](https://leetcode.com/problems/perfect-squares/) · Medium · [🎬 Video](https://www.youtube.com/watch?v=jfqADgxKNKo)

> Given an integer `n`, return the least number of perfect square numbers that sum to `n`.
> Example: `12 = 4 + 4 + 4` → 3 (greedy `9 + 1 + 1 + 1` gives 4), `13 = 4 + 9` → 2.

## The usual way: dynamic programming

`dp[i] = 1 + min(dp[i - j²])` over every square `j² ≤ i`. Fill the table up to `n`.
**O(n·√n)** time (about 700,000 steps for `n = 10⁴`), **O(n)** space. → [`dp.py`](dp.py)

## The weird way: four questions about n

1. **Lagrange's four-square theorem (1770):** every positive integer is a sum of four squares,
   so the answer is always 1, 2, 3 or 4.
2. **1** if `n` is a perfect square.
3. **Divide out every 4:** `4m` is a sum of k squares exactly when `m` is (double or halve every side).
4. **Legendre's three-square theorem (1797):** a number needs 4 squares exactly when
   `n = 4ᵃ(8b + 7)`. The easy half: squares mod 8 are only 0, 1 or 4, and no three of those add up
   to 7.
5. **2** if `n - a²` is a square for some `a ≤ √n`
   (Fermat: exactly when every prime `4k + 3` appears an even number of times).
6. Otherwise **3**.

→ [`solution.py`](solution.py) (LeetCode format, accepted: **1 ms, beats 98.02%**)

## Is it faster?

| | DP | Number theory |
|---|---|---|
| Time | O(n·√n) | O(√n) |
| Space | O(n) | O(1) |
| LeetCode (Python) | ~1–2 s | 1 ms |

Yes, by about a thousand times. The DP solves every number up to `n` to answer one; the theorems
only look at `n` itself.

## Run it

```bash
pip install -r ../../requirements.txt
pytest -q
```

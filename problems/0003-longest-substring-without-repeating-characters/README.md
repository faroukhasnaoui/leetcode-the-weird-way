# 3. Longest Substring Without Repeating Characters · solved with a staircase

[Problem on LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · Medium · [🎬 Video](https://www.youtube.com/watch?v=U9tvkhYR8Gs)

> Given a string `s`, find the length of the longest substring without repeating characters.
> A substring is contiguous: in `"pwwkew"` the answer is `"wke"`, not the subsequence `"pwke"`.

## The usual way: sliding window

Grow the window to the right; when the new letter is already inside, move `left` past its
previous copy: `left = max(left, last[ch] + 1)`. The `max` stops `left` from moving backwards
(try `"abba"`). **O(n)** time, **O(min(n, |Σ|))** space. → [`sliding_window.py`](sliding_window.py)

## The weird way: a staircase under a diagonal

1. **Previous twins.** `prev[j]` = index of the previous copy of `s[j]`, or `-1`.
   For `"abcabcbb"`: `prev = [-1, -1, -1, 0, 1, 2, 4, 6]`.
2. **Trapped twins.** `s[i..j]` repeats a letter exactly when some `k` in `[i, j]` has `prev[k] ≥ i`.
3. **The picture.** Plot the dots `(j, prev[j])`. They all sit below the diagonal `y = j`.
   The window is valid when every dot up to `j` is below height `i`, i.e. when the
   **tallest** one is: `max(prev[0..j]) < i`.
4. **The staircase.** That running maximum never goes down. The smallest valid start is
   `i = stairs(j) + 1`, so the longest window ending at `j` has length `j - stairs(j)`:
   the vertical gap between the diagonal and the staircase.

```
answer = max over j of ( j - max(prev[0..j]) )
```

→ [`solution.py`](solution.py) (LeetCode format, accepted)

Rename `left = stairs + 1` and you get the sliding window back, line for line.
The famous `max` is just "a staircase never goes down".

## Bonus

- **Pigeonhole:** the input uses at most 95 printable characters, so the answer is ≤ 95, and even
  brute force only needs to look 95 letters ahead: O(95·n).
- **Primes:** give each letter its own prime; a substring has no repeats exactly when the product
  of its primes is square-free (unique prime factorisation). Not practical: the products get huge.

## Complexity

| | Sliding window | Staircase |
|---|---|---|
| Time | O(n) | O(n) |
| Space | O(min(n, \|Σ\|)) | O(min(n, \|Σ\|)) |

Same algorithm. The math doesn't make it faster here; it explains why it works.

## Run it

```bash
pip install -r ../../requirements.txt
pytest -q
```

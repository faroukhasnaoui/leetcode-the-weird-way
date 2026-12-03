# 1. Two Sum · solved with polynomials

[Problem on LeetCode](https://leetcode.com/problems/two-sum/) · Easy · [🎬 Video](https://youtu.be/hB8TNHhyqFQ?si=_hX0VzSaqA8fWR4J)

> Given an array `nums` and a `target`, return the indices of the two numbers that add up to `target`.
> Exactly one solution exists, and you may not use the same element twice.

## The usual way: hash map

Walk the array once; for each `x`, check whether `target - x` was already seen.
**O(n)** time, **O(n)** space. → [`hashmap.py`](hashmap.py)

## The weird way: generating functions + FFT

Multiplying powers adds exponents: `x² · x⁷ = x⁹`. So hide every number in an exponent:

```
P(x) = Σ x^(a_k)          which values exist
Q(x) = Σ k · x^(a_k)      the same, weighted by index
```

- The coefficient of `x^target` in `P(x)²` counts the pairs that add up to `target`.
- In `P(x) · Q(x)` the same coefficient adds up their **indices**: the answer pair `(i, j)` appears as
  `(i, j)` and `(j, i)`, giving `i + j`. Subtract the "same element twice" terms (indices with `2·a = target`)
  and you are left with `S = i + j`.
- Since `j = S - i`, one scan finds the pair.
- The **Fast Fourier Transform** multiplies the polynomials in `O(R log R)`, where `R = max - min`.
  Negative numbers work by shifting every exponent by `-min`.

→ [`solution.py`](solution.py) (LeetCode format, accepted)

## Is it faster?

| | Hash map | Polynomials + FFT |
|---|---|---|
| Time | O(n) | O(n + R log R) |
| Space | O(n) | O(R) |
| Values up to ±10⁹ | ✅ | ❌ a polynomial of degree 2·10⁹ needs ~16 GB |

Honestly: no. With huge values the polynomial doesn't fit in memory, so the solution falls back
to the hash map when `R > 2²⁰`. The point is the idea: **turning sums into products**, which is
also how FFT-based algorithms count pairs, convolve signals and multiply big integers.

## Run it

```bash
pip install -r ../../requirements.txt
pytest -q
```

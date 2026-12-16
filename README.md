# LeetCode, the weird way

Classic coding problems, solved twice: first the way interviewers expect, then with an unexpected
piece of math. Every solution is tested and comes with a video explanation animated in Python with Manim.

🎬 Videos: [YouTube @farouk.hasnaoui](https://youtube.com/@farouk.hasnaoui) · 🌐 [faroukhasnaoui.tech](https://faroukhasnaoui.tech)

| # | Problem | Usual way | Weird way | Code | Video |
|---|---|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Hash map | Generating functions + FFT | [0001-two-sum](problems/0001-two-sum) | [Link](https://youtu.be/hB8TNHhyqFQ?si=_hX0VzSaqA8fWR4J) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Sliding window | Running maximum: a staircase under a diagonal | [0003-longest-substring-without-repeating-characters](problems/0003-longest-substring-without-repeating-characters) | [Link](https://www.youtube.com/watch?v=U9tvkhYR8Gs) |
| 279 | [Perfect Squares](https://leetcode.com/problems/perfect-squares/) | Dynamic programming | Lagrange's four-square + Legendre's three-square theorems | [0279-perfect-squares](problems/0279-perfect-squares) | [Link](https://www.youtube.com/watch?v=jfqADgxKNKo) |

## Structure

Each problem has its own folder:

```
problems/
  0001-two-sum/
    README.md          the problem, both ideas, complexity
    hashmap.py         the usual solution (LeetCode format)
    solution.py        the weird solution (LeetCode format)
    test_solution.py   examples + random tests against brute force
  0003-longest-substring-without-repeating-characters/
    README.md
    sliding_window.py  the usual solution
    solution.py        the weird solution
    test_solution.py
  0279-perfect-squares/
    README.md
    dp.py              the usual solution
    solution.py        the weird solution
    test_solution.py
```

## Run the tests

Every folder has its own `test_solution.py`, so run them folder by folder:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
for d in problems/*/; do (cd "$d" && pytest -q); done
```

## License

MIT · Farouk Hasnaoui
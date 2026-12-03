# LeetCode, the weird way

Classic coding problems, solved twice: first the way interviewers expect, then with an unexpected
piece of math. Every solution is tested and comes with a video explanation animated in Python with Manim.

🎬 Videos: [YouTube @farouk.hasnaoui](https://youtube.com/@farouk.hasnaoui) · 🌐 [faroukhasnaoui.tech](https://faroukhasnaoui.tech)

| # | Problem | Usual way | Weird way | Code | Video |
|---|---|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Hash map | Generating functions + FFT | [0001-two-sum](problems/0001-two-sum) | [Link](https://youtu.be/hB8TNHhyqFQ?si=_hX0VzSaqA8fWR4J) |

## Structure

```
problems/
  0001-two-sum/
    README.md          the problem, both ideas, complexity
    hashmap.py         the usual solution (LeetCode format)
    solution.py        the weird solution (LeetCode format)
    test_solution.py   examples + random tests against brute force
```

## Run the tests

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

## License

MIT · Farouk Hasnaoui

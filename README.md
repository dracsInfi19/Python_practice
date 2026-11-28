# Python Practice

Python problem-solving exercises, one script per problem. Each script runs standalone from the command line and reads its input from the terminal.

## Problems

| File | Problem | Concepts |
|---|---|---|
| [`a.py`](a.py) | Pattern matching with `.` (any single character) and `*` (repeat previous character) | String indexing, slicing, loops, conditionals |
| [`b.py`](b.py) | Integer to Roman numeral converter | Dictionary lookup, place-value decomposition, integer division and modulus |
| [`c.py`](c.py) | Two-player tic-tac-toe on the console | Dictionary as board state, functions, turn alternation |
| [`d.py`](d.py) | Maximum water volume held between two walls (container with most water) | Nested loops, `min`/`max`, brute-force search |

## Run

```
python a.py
```

Requires Python 3. No external packages.

## Planned Improvements

| File | Improvement |
|---|---|
| `a.py` | Replace the case-by-case logic with a general matcher (recursion with memoization or dynamic programming) |
| `b.py` | Handle digits equal to zero and values above 3999; add input validation |
| `c.py` | Add win and draw detection and invalid-move handling |
| `d.py` | Reduce O(n^2) brute force to O(n) with the two-pointer method; add test cases |
| All | Add unit tests and a short problem statement in each file header |

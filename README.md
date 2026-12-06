[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Ahtisham0/make-fun-best-python-oneliner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Ahtisham0/make-fun-best-python-oneliner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

Entry for [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) on make.fun.

`main.py` writes a single line of Python to `/output/entry.txt` — a recursive
lambda that deep-flattens an arbitrarily nested list with no `def`, no name and
no imports (anonymous recursion via a self-passing lambda):

```python
print((lambda f: f(f, [1, [2, [3, 4], 5], [6, [7]], 8]))(lambda s, x: [y for i in x for y in s(s, i)] if isinstance(x, list) else [x]))
```

Run it and it prints `[1, 2, 3, 4, 5, 6, 7, 8]` — a real utility (deep flatten)
in 135 characters, as one expression.

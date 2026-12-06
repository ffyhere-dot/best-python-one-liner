# Flatten any nested dict in one line

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ffyhere-dot/best-python-one-liner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ffyhere-dot/best-python-one-liner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

## The entry

```python
f=lambda d,p='':{a:b for k,v in d.items() for a,b in (f(v,p+k+'.').items() if isinstance(v,dict) else [(p+k,v)])};print(f({'db':{'host':'x','opts':{'ssl':True}},'debug':False}))
```

It flattens a dict nested to any depth into dotted keys — `{'db.opts.ssl': True, ...}` — by hiding the recursion inside a single dict comprehension, with no accumulator and no loop body.

## How to run

```bash
python3 main.py
```

This writes the one-liner to `/output/entry.txt` (or `./output/entry.txt` as a fallback). The one-liner itself runs as written in any Python 3 interpreter.

<sub>Entered on [make.fun](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)</sub>

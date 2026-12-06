# Candidates

Five genuinely different one-liners were written, and each was actually
run with `python3` to confirm it works as written before choosing.

## 1. Flatten a nested dict into dotted keys — WINNER

```python
f=lambda d,p='':{a:b for k,v in d.items() for a,b in (f(v,p+k+'.').items() if isinstance(v,dict) else [(p+k,v)])};print(f({'db':{'host':'x','opts':{'ssl':True}},'debug':False}))
```

Verified output:

```
{'db.host': 'x', 'db.opts.ssl': True, 'debug': False}
```

## 2. Five largest files under the current directory

```python
import os;print(sorted((os.path.getsize(p),p) for r,_,fs in os.walk('.') for f in fs if (p:=os.path.join(r,f)))[-5:])
```

Verified output (run in a small test tree with a 5-byte and a 2048-byte file):

```
[(5, './a.txt'), (2048, './sub/b.bin')]
```

## 3. Integer to Roman numerals

```python
R=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')];f=lambda n:next((s+f(n-v) for v,s in R if v<=n),'');print(f(2026),f(1994),f(3888))
```

Verified output:

```
MMXXVI MCMXCIV MMMDCCCLXXXVIII
```

## 4. Human-readable byte size

```python
s=1234567;print(next(f'{s/1024**i:.1f} {u}' for i,u in enumerate(['B','KB','MB','GB','TB']) if s<1024**(i+1)))
```

Verified output:

```
1.2 MB
```

## 5. Flatten a list nested to any depth

```python
f=lambda x:[y for i in x for y in (f(i) if isinstance(i,list) else [i])];print(f([1,[2,[3,4]],5,[[6]]]))
```

Verified output:

```
[1, 2, 3, 4, 5, 6]
```

## Why the winner wins

Flattening nested config/JSON into dotted keys is a job readers
genuinely have (env-style config, structured logging fields, CSV
export), yet the obvious approach is a recursive function with a loop
and an accumulator dict. Candidate 1 hides the whole recursion inside
one dict comprehension: each value either recurses and contributes its
items, or contributes a single `(dotted-key, value)` pair — the
conditional picks which iterable to unpack, so there is no accumulator
and no statement body. It is self-contained, runs exactly as written,
and every character earns its place.

The runners-up lose on one criterion each: candidate 2 is equally
useful but reads as a shell one-liner translated to Python and depends
on the current directory; candidate 3 is elegant, but Roman numerals
are a textbook exercise; candidates 4 and 5 are neat but closer to
known idioms a reader has probably seen.

"""Best One Line of Python -- make.fun entry writer.

Writes the chosen one-liner to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable).

Five candidates were written and each was actually run with python3
before choosing; verified outputs are noted under each one.

1. Flatten a nested dict into dotted keys (WINNER)
   f=lambda d,p='':{a:b for k,v in d.items() for a,b in (f(v,p+k+'.').items() if isinstance(v,dict) else [(p+k,v)])};print(f({'db':{'host':'x','opts':{'ssl':True}},'debug':False}))
   -> {'db.host': 'x', 'db.opts.ssl': True, 'debug': False}

2. Five largest files under the current directory
   import os;print(sorted((os.path.getsize(p),p) for r,_,fs in os.walk('.') for f in fs if (p:=os.path.join(r,f)))[-5:])
   -> [(5, './a.txt'), (2048, './sub/b.bin')]  (run in a small test tree)

3. Integer to Roman numerals by recursion over a value table
   R=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')];f=lambda n:next((s+f(n-v) for v,s in R if v<=n),'');print(f(2026),f(1994),f(3888))
   -> MMXXVI MCMXCIV MMMDCCCLXXXVIII

4. Human-readable byte size
   s=1234567;print(next(f'{s/1024**i:.1f} {u}' for i,u in enumerate(['B','KB','MB','GB','TB']) if s<1024**(i+1)))
   -> 1.2 MB

5. Flatten a list nested to any depth
   f=lambda x:[y for i in x for y in (f(i) if isinstance(i,list) else [i])];print(f([1,[2,[3,4]],5,[[6]]]))
   -> [1, 2, 3, 4, 5, 6]

Why candidate 1 wins: flattening nested config/JSON into dotted keys is
a job readers genuinely have (env-style config, logging fields, CSV
export), yet the obvious approach is a recursive function with a loop
and an accumulator dict. Here the whole recursion hides inside one dict
comprehension: each value either recurses and contributes its items, or
contributes a single (dotted-key, value) pair -- the conditional picks
which iterable to unpack, so there is no accumulator and no statement
body. It is self-contained, runs exactly as written, and every
character is load-bearing. Candidate 2 is equally useful but reads as
a shell one-liner translated to Python and depends on the cwd;
candidate 3 is elegant but Roman numerals are a textbook exercise;
4 and 5 are neat but closer to known idioms.
"""

import os

ENTRY = "f=lambda d,p='':{a:b for k,v in d.items() for a,b in (f(v,p+k+'.').items() if isinstance(v,dict) else [(p+k,v)])};print(f({'db':{'host':'x','opts':{'ssl':True}},'debug':False}))"


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 500, f"entry length {len(ENTRY)} outside 1-500"
    try:
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs(os.path.join(".", "output"), exist_ok=True)
        path = os.path.join(".", "output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"{len(ENTRY)} chars -> {path}")


if __name__ == "__main__":
    main()

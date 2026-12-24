#!/usr/bin/env python3
"""Check bilinear algorithms for the truncated product c = a*b mod x^n over F2.

Two file formats are accepted:
  *.txt   a header line "# n=<n>", then one product per line as three hex numbers "a b c"
  *.json  {"dims": [n, n, n], "ring": "Z2", "rank": R, "u": [...], "v": [...], "w": [...]},
          where each entry lists [index, coefficient] pairs (coefficients taken mod 2)

Bit i of a (of b) selects the input coefficient a_i (b_i). The product (sum of the selected a_i)
times (sum of the selected b_j) is added to every output coefficient c_k whose bit k is set in c.
The algorithm is correct when, for every pair (i, j), the products containing both a_i and b_j
add up (mod 2) to x^(i+j) if i+j < n and to 0 otherwise. The map is bilinear, so these n*n
checks decide correctness.

usage: python3 check.py FILE [FILE ...]      prints OK per file; exit status 0 only if all pass
       python3 check.py --control FILE       drops one product; must print FAIL (the check bites)
Standard library only.
"""
import json
import sys


def mask(entries):
    m = 0
    for index, coefficient in entries:
        if coefficient % 2:
            m ^= 1 << index
    return m


def load(path):
    if path.endswith(".json"):
        d = json.load(open(path))
        n = d["dims"][0]
        if d.get("ring") != "Z2" or d["dims"] != [n, n, n]:
            raise SystemExit(f"{path}: not an F2 witness for a square tensor")
        rows = [(mask(u), mask(v), mask(w)) for u, v, w in zip(d["u"], d["v"], d["w"])]
        if not (len(d["u"]) == len(d["v"]) == len(d["w"]) == d["rank"]):
            raise SystemExit(f"{path}: rank field does not match the number of products")
        return n, rows
    n, rows = None, []
    for line in open(path):
        s = line.strip()
        if not s:
            continue
        if s.startswith("#"):
            head = s[1:].strip()
            if head.startswith("n="):
                n = int(head[2:].split()[0])
            continue
        a, b, c = (int(x, 16) for x in s.split())
        rows.append((a, b, c))
    if n is None:
        raise SystemExit(f"{path}: missing '# n=' header")
    return n, rows


def correct(n, rows):
    full = (1 << n) - 1
    for a, b, c in rows:
        if not a or not b or not c or a & ~full or b & ~full or c & ~full:
            return False
    for i in range(n):
        for j in range(n):
            acc = 0
            for a, b, c in rows:
                if (a >> i) & 1 and (b >> j) & 1:
                    acc ^= c
            if acc != ((1 << (i + j)) if i + j < n else 0):
                return False
    return True


def main(argv):
    control = "--control" in argv
    files = [a for a in argv if a != "--control"]
    if not files:
        print(__doc__)
        return 2
    all_ok = True
    for path in files:
        n, rows = load(path)
        if control:
            rows = rows[1:]
        ok = correct(n, rows)
        all_ok &= ok
        tag = " (control: one product removed)" if control else ""
        print(f"{path}: n={n}, {len(rows)} products: {'OK' if ok else 'FAIL'}{tag}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

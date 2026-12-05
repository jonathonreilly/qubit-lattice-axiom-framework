#!/usr/bin/env python3
"""peel_check_torus.py -- independent check of peel_margin.c on a real torus (Z/L)^4.

It does not share code with peel_margin.c.  For a sample of patterns it builds the torus, the
set S of the pattern, and, for each of the 24 direction rankings, the set of ACCEPTED bulk
plaquettes straight from the definition (a plaquette of S is accepted if one of its links lies in
no plaquette of S that is earlier in the total order).  It then checks:
  (1) max over rankings of the accepted bulk count == best * ((L-2)/2)^4, with "best" read from
      ./peel_margin (query mode);
  (2) the accepted plaquettes, taken in the total order, each have a link that lies in no earlier
      ACCEPTED plaquette (the property Lemma FRESH needs).
Integers only.  Build peel_margin first (cc -O2 -o peel_margin peel_margin.c).
Run:  python3 -I peel_check_torus.py [L]     (default L = 6)
"""
import itertools, random, subprocess, sys, os

L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
assert L % 2 == 0 and L >= 6
ORI = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

def add(x, d, s=1):
    y = list(x); y[d] = (y[d] + s) % L; return tuple(y)

def links_of(o, x):
    mu, nu = ORI[o]
    return [(x, mu), (add(x, mu), nu), (add(x, nu), mu), (x, nu)]

def class_bit(o, x):
    mu, nu = ORI[o]
    rho, sigma = [d for d in range(4) if d not in (mu, nu)]
    return 4 * o + 2 * (x[rho] % 2) + (x[sigma] % 2)

sites = list(itertools.product(range(L), repeat=4))
plaq = [(o, x) for o in range(6) for x in sites]
on_link = {}
for p in plaq:
    for l in links_of(*p):
        on_link.setdefault(l, []).append(p)
assert all(len(v) == 6 for v in on_link.values())
bulk = [p for p in plaq if all(1 <= c <= L - 2 for c in p[1])]

def accepted(pattern, rank):
    """rank[d] = significance of direction d (3 = most significant)."""
    order = sorted(range(4), key=lambda d: -rank[d])
    key = lambda p: tuple(p[1][d] for d in order) + (p[0],)
    inS = lambda p: (pattern >> class_bit(*p)) & 1
    acc = []
    for p in bulk:
        if not inS(p):
            continue
        kp = key(p)
        for l in links_of(*p):
            if not any(q != p and inS(q) and key(q) < kp for q in on_link[l]):
                acc.append(p); break
    acc.sort(key=key)
    return acc

def peelable(acc):
    used = set()
    for p in acc:
        ls = links_of(*p)
        if all(l in used for l in ls):
            return False
        used.update(ls)
    return True

random.seed(20261130)
pats = [0x000001, 0x7fffff, 0xffffff, 0x000003, 0x005055, 0x777777, 0x77f7ff, 0x3fffff, 0x001011,
        0x155557, 0x377557]
pats += [random.getrandbits(24) for _ in range(14)]
exe = os.path.join(os.path.dirname(os.path.abspath(__file__)), "peel_margin")
out = subprocess.run([exe] + ["0x%06x" % p for p in pats], capture_output=True, text=True, check=True).stdout
best_c = {int(line.split()[0], 16): int(line.split()[2]) for line in out.strip().splitlines()}
cell = ((L - 2) // 2) ** 4
ok = True
for pat in pats:
    counts = []
    for rank in itertools.permutations(range(4)):
        acc = accepted(pat, rank)
        if not peelable(acc):
            ok = False; print("NOT PEELABLE", hex(pat), rank)
        counts.append(len(acc))
    m = max(counts)
    good = (m == best_c[pat] * cell)
    ok = ok and good
    print("0x%06x  k=%2d  max accepted bulk=%5d  best(C)*cell=%5d  %s" %
          (pat, bin(pat).count("1"), m, best_c[pat] * cell, "ok" if good else "MISMATCH"))
print("RESULT: TORUS-CHECK-OK" if ok else "RESULT: TORUS-CHECK-FAIL")
sys.exit(0 if ok else 1)

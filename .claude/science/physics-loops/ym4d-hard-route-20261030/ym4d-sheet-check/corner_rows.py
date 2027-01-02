"""Lower-priority G(1/5) input: brute-force the two four-odd-ray rows (sizes 2..7)."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as Fr
E = [(a, b) for a, b in combinations(range(8), 2) if a // 2 != b // 2]
assert len(E) == 24
target = sum(1 << r for r in (0, 2, 4, 6))
def row(forbid):
    es = [e for e in E if e != forbid]
    h1, h2 = es[:12], es[12:]
    def half(hs):
        c = Counter()
        for m in range(1 << len(hs)):
            par = 0; s = 0
            for k, (a, b) in enumerate(hs):
                if m >> k & 1:
                    par ^= (1 << a) ^ (1 << b); s += 1
            c[(par, s)] += 1
        return c
    A, B = half(h1), half(h2)
    out = Counter()
    for (p, s), n in A.items():
        for s2 in range(0, 12):
            m = B.get((p ^ target, s2))
            if m: out[s + s2] += n * m
    return [out[s] for s in range(2, 8)]
r1, r2 = row((0, 2)), row((0, 3))
print('odd-odd forbidden (0,2):', r1, ' note (2,12,63,260,793,1936)')
print('odd-even forbidden (0,3):', r2, ' note (3,14,63,266,804,1904)')
z = Fr(6, 25)
print('weight row1 =', float(sum(n * z ** (s + 2) for s, n in enumerate(r1))), ' row2 =', float(sum(n * z ** (s + 2) for s, n in enumerate(r2))),
      ' row2 - 2z^3 - z^4 =', float(sum(n * z ** (s + 2) for s, n in enumerate(r2)) - 2 * z ** 3 - z ** 4))

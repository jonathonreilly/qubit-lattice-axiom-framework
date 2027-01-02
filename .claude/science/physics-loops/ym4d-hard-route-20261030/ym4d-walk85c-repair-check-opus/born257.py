"""Lane-style birth bound with own geometry: upper counts on the 257-fold of L=d0+7d1+19d2+43d3,
lower counts = (own 2048-image O) - (257-fold count of paths starting with the forbidden arc)."""
import sys, json, itertools
from fractions import Fraction as Fr
sys.path.insert(0, '.')
from heat import A, types
O = json.load(open('heat_tables.json'))['O']
LF = (1, 7, 19, 43)
def hist(forbid, N=14, cells=257):
    # forward vertex-function recurrence on the fold, start type 0 cell 0
    jumps = [[(u, sum(a*b for a, b in zip(LF, d)) % cells) for u, d in A[t]] for t in range(32)]
    F0 = [[0]*cells for _ in range(32)]; F0[0][0] = 1
    F1 = [[0]*cells for _ in range(32)]
    for a, (u, s) in enumerate(jumps[0]):
        if a != forbid: F1[u][s] += 1
    hs = [F0, F1]
    for n in range(1, N):
        old, now = hs[-2], hs[-1]
        new = [[0]*cells for _ in range(32)]
        for t in range(32):
            for u, s in jumps[t]:
                row = now[t]; nr = new[u]
                for c in range(cells):
                    if row[c]: nr[(c+s) % cells] += row[c]
        fac = 6 if (n == 1 and forbid is None) else 5
        for t in range(32):
            for c in range(cells): new[t][c] -= fac*old[t][c]
        hs.append(new)
    return [h[0][0] for h in hs]
allf = hist(None)
LENGTHS = (4, 6, 8, 10, 12, 14)
prob = [Fr(k, 10**6) for k in (4800, 14655, 19225, 22417, 24653, 26315)]
hits = {a: hist(a) for a in range(6)}
print('all-first 257 returns', [allf[n] for n in LENGTHS], ' own O (2048) at n:', [O[n//2] for n in LENGTHS])
def upper(h, n): return Fr(h[n], 5**n)
def lower(h, n): return Fr(O[n//2] - (allf[n] - h[n]), 5**n)
def later(h, s): return sum(upper(h, n) for n in LENGTHS if n <= s)
for a in range(6):
    h = hits[a]
    bs = []
    for i, r in enumerate(LENGTHS):
        b = sum(lower(h, n) - upper(h, n)*max(later(hits[f], r-n) for f in range(6)) for n in LENGTHS if n <= r)
        bs.append(b)
    print('forbid arc', a, 'allowed returns', [h[n] for n in LENGTHS], 'born', [round(float(b), 9) for b in bs], 'all >= prob:', all(prob[i] <= bs[i] for i in range(6)))

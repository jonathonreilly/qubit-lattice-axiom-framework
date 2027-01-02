"""Exact Z^4 nonbacktracking returns within 10 steps from node 0 (cell 0), and per-target maxima."""
from collections import defaultdict
from fractions import Fraction as F
from g2 import step
def run(forbid, nmax):
    # state: (node, arrival slot or None, cell vector) -> count
    cur = {(0, forbid, (0,0,0,0)): 1}
    ret = []; tmax = []
    for n in range(1, nmax+1):
        nxt = defaultdict(int)
        for (v, k, c), m in cur.items():
            for kk in range(6):
                if kk == k: continue
                s = step[6*v+kk]
                nc = tuple(a+b for a, b in zip(c, s['t']))
                nxt[(s['dest'], s['slot'], nc)] += m
        cur = nxt
        tot = defaultdict(int)
        for (v, k, c), m in cur.items(): tot[(v, c)] += m
        ret.append(tot.get((0, (0,0,0,0)), 0)); tmax.append(max(tot.values()))
    return ret, tmax
r0, _ = run(0, 10); r4, _ = run(4, 10); r6, m6 = run(None, 10)
print("returns forbid slot0:", r0); print("returns forbid slot4:", r4); print("returns all first arcs:", r6)
print("per-target max (all first arcs), s=1..9:", m6[:9])
caps = [1,2,4,8,36,184,537,2180,8457]
print("lattice max <= lane caps:", all(a <= b for a, b in zip(m6, caps)))
EN = lambda r, n: sum(F(r[l-1], 5**l) for l in range(1, n+1))
add6 = EN(r6, 6)
for name, r in (("slot0", r0), ("slot4", r4)):
    p = EN(r, 10) / (1 + add6)
    print(name, "E[N10] =", float(EN(r, 10)), " lower bound on P(first return<=10) =", float(p), ">= 21/1000:", p >= F(21,1000))
Q = sum(F(len([l for l in (4,6,8,10) if l > s]) * caps[s-1], 5**s) for s in range(1, 10))
print("Q from lane caps =", Q, float(Q), "<= 137/100:", Q <= F(137,100))
Ql = sum(F(len([l for l in (4,6,8,10) if l > s]) * m6[s-1], 5**s) for s in range(1, 10))
print("Q from exact lattice maxima =", float(Ql))

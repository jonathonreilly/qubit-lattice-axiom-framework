"""Driver: python3 drive.py PAIR full|quick
Per selected rep node: C_m (m<=10), C0_m (m<=12 if full else <=10), sums of D_r over six out-arcs and over
their reversals (r=5,6 ordinary; r=6,7 marked).  Per unselected rep link: same over its six plaquette arcs
(one orientation; reversal sums are the other orientation), and the per-mark maximum of rooted closed words
R_m(h) over its 12 arcs for m=4..10 (N_m(h) <= R_m(h)/2)."""
import sys
from itertools import product
from walks import *

pair = tuple(int(c) for c in sys.argv[1])
mode = sys.argv[2]
g = G(pair)
reps = [(x, i) for x in product((0, 1), repeat=4) for i in range(4)]
selreps = [e for e in reps if g.sel(e)]
unsreps = [e for e in reps if not g.sel(e)]

def summ(arcs, m0max, do_marks_per_h=False):
    C = {}; C0 = {}
    for f in arcs:
        r = closed_counts(g, f, 10)
        for m, c in r.items():
            C[m] = C.get(m, 0) + c
        r0 = closed_counts(g, f, m0max, marked=True)
        for m, d in r0.items():
            C0[m] = C0.get(m, 0) + d.get(0, 0)
    D = {}
    for key, r, mk in (("D5", 5, False), ("D6", 6, False), ("Ds6", 6, True), ("Ds7", 7, True)):
        fw = sum(row_norm2(g, f, r, mk) for f in arcs)
        bw = sum(row_norm2(g, rev(f), r, mk) for f in arcs)
        D[key] = (fw, bw)
    return C, C0, D

print(f"pair {pair}")
m0 = 12 if mode == "full" else 10
worst = {}
for v in selreps:
    arcs = g.arcs_out(v)
    C, C0, D = summ(arcs, m0)
    print("SEL", v, "C", [C[m] for m in (4, 6, 8, 10)], "C0", [C0[m] for m in range(4, m0 + 1, 2)], "D", D, flush=True)
for e in unsreps:
    fs = faces_at(e)
    arcs = []
    for f in fs:
        s, _ = g.facesplit(f)
        arcs.append((s[0], s[1], f))
    C, C0, D = summ(arcs, m0)
    # per-mark maxima, both orientations
    allarcs = arcs + [rev(a) for a in arcs]
    bit_e = None
    perh = {}
    for a in allarcs:
        r0 = closed_counts(g, a, 10, marked=True)
        for m, d in r0.items():
            for h, c in d.items():
                if h == 0:
                    continue
                perh.setdefault(m, {})
                perh[m][h] = perh[m].get(h, 0) + c
    if e not in g.bit:
        g.bit[e] = len(g.bit)
    eb = 1 << g.bit[e]
    mx = {}
    for m, d in perh.items():
        vals = [c for h, c in d.items() if h & eb]
        mx[m] = max(vals) if vals else 0
    print("UNS", e, "C", [C[m] for m in (4, 6, 8, 10)], "C0", [C0[m] for m in range(4, m0 + 1, 2)], "D", D,
          "maxR_h", [mx.get(m, 0) for m in (4, 6, 8, 10)], flush=True)

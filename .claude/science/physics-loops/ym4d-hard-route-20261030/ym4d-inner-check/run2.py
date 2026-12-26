"""Six-step visit-product kernel sums, per-mark maxima at lengths 10 and 12, and the marked
collision sum D_8^0, on Z^4 (row 2166 check)."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z4 import *
from math import factorial
from fractions import Fraction as Fr
t0 = Fr(25, 24); rho = Fr(25, 36)
gtab = {0: Fr(1)}
for j in range(1, 8):
    gtab[j] = t0 ** (j - 1) * Fr(2 ** j, factorial(j + 1))
alpha = 1 - 3 * (1 - rho) / 625
T = time.time()
what = sys.argv[1]

def vp(nodes):
    c = Counter(nodes); r = Fr(1)
    for v in c.values():
        r *= gtab[v]
    return r

def pred(b):
    p, t, h = b
    return [(q, hh, tt) for (q, tt, hh) in arcs_out(t) if q != p]

if what == "kernel":
    mxr = Fr(0); mxc = Fr(0); minlap = 10 ** 9
    for l in sel_reps():
        for a in arcs_out(l):
            rs = Fr(0); laps = 0
            def rec(arc, depth, nodes):
                global rs, laps
                if depth == 6:
                    w = vp(nodes); rs += w
                    if nodes[4] == nodes[0]: laps += 1
                    return
                for b in succ(arc):
                    rec(b, depth + 1, nodes + [b[2]] if depth < 5 else nodes)
            rec(a, 0, [a[2]])
            mxr = max(mxr, rs); minlap = min(minlap, laps)
            cs = Fr(0)
            def recb(arc, depth, nodes):
                global cs
                if depth == 6:
                    cs += vp(nodes); return
                for c in pred(arc):
                    recb(c, depth + 1, nodes + [arc[1]])
            recb(a, 0, [])
            mxc = max(mxc, cs)
    print("6-step kernel over 192 arc classes: max row sum = %.4f, max column sum = %.4f, 5^6 alpha = %.4f" % (mxr, mxc, 5 ** 6 * alpha))
    print("row <= 5^6 alpha:", mxr <= 5 ** 6 * alpha, " column <= 5^6 alpha:", mxc <= 5 ** 6 * alpha, " min number of lap paths (junction 0 = junction 4):", minlap)
    print("rows/5^6 max = %.6f vs alpha = %.6f" % (mxr / 5 ** 6, alpha))

if what in ("R10", "R12"):
    k = 5 if what == "R10" else 6
    best = 0; tot = 0
    for l in uns_reps():
        bit = 1 << lid(l)
        cnt = Counter()
        for a in unsel_start_arcs(l, both=True):
            P1 = paths(a, k)
            Pb = []
            for b in arcs_out(a[1]):
                if b[0] != a[0]:
                    Pb.extend(paths(b, k))
            byend = defaultdict(list)
            for arc, m in Pb:
                byend[arc[2]].append((arc[0], m))
            for arc, m in P1:
                for q, mb in byend.get(arc[2], ()):
                    if q != arc[0]:
                        hm = m ^ mb
                        if hm & bit:
                            cnt[hm] += 1
        mx = max(cnt.values()); best = max(best, mx); tot += 1
        print(what, l, "max_h R(h) over marks containing the link =", mx, "t=%.0f" % (time.time() - T), flush=True)
    print(what, "max over 32 unselected classes:", best, "-> walk-mass coefficient bound 2*max =", 2 * best)

if what == "D8":
    res = Counter()
    for kind, reps in (("sel", sel_reps()), ("uns", uns_reps())):
        for l in reps:
            st = arcs_out(l) if kind == "sel" else unsel_start_arcs(l)
            tot = 0
            for a in st:
                cur = Counter({(a, 0): 1})
                for step in range(8):
                    nxt = Counter()
                    for (arc, m), c in cur.items():
                        for b in succ(arc):
                            nxt[(b, m ^ pinfo(b[0])[2])] += c
                    cur = nxt
                tot += sum(c * c for c in cur.values())
            res[(kind, tot)] += 1
            print(kind, l, "D_8^0 =", tot, "t=%.0f" % (time.time() - T), flush=True)
    print("SUMMARY D_8^0:", dict(res), " note's bound 6585990")

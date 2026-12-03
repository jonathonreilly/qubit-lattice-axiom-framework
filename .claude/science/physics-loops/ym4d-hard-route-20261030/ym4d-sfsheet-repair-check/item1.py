import sys, itertools; sys.path.insert(0, sys.argv[1])
from graph import *
from collections import Counter, defaultdict
def run(P):
    # (a) every plaquette has all four colours; colour of link well defined (periodic)
    for (b, bd) in plaqs(P):
        cs = sorted(col(l[0], l[1]) for l, _ in bd)
        assert cs == [0,1,2,3], (b, cs)
    # colour at other endpoint: formula evaluated at other endpoint with the same axis
    for (z, i) in links(P):
        w = add(z, i, 1, P)
        assert col(z, i) == col(w, i)
    out = {}
    for pair in ((0,1),(2,3)):
        sel = lambda l: col(*l) in pair
        nbr = defaultdict(list); bad = 0
        types = Counter()
        for (b, bd) in plaqs(P):
            s = [(l, o) for l, o in bd if sel(l)]
            assert len(s) == 2 and col(*s[0][0]) != col(*s[1][0])
            (l1, o1), (l2, o2) = s
            nbr[l1].append((l2, b)); nbr[l2].append((l1, b))
            # orientation: X->Y side assignment
            lam = {0:0, 1:1, 2:1, 3:0}
            def XY(l):
                z, i = l; a, c = endpoints(l, P)
                upper = col(*l) == pair[1]
                sig = lam[i] ^ int(upper)
                ev, od = (a, c) if parity(a) == 0 else (c, a)
                X = ev if sig == 0 else od
                return +1 if X == a else -1   # +1: X->Y is the positive direction
            # traversal direction relative to X->Y orientation
            d1 = o1 * XY(l1); d2 = o2 * XY(l2)
            if d1 == d2: bad += 1
            # type: adjacent (share a vertex) or parallel
            e1 = set(endpoints(l1, P)); e2 = set(endpoints(l2, P))
            types['adj' if e1 & e2 else 'par'] += 1
        for l, ns in nbr.items():
            assert len(ns) == 6 and len(set(n for n, _ in ns)) == 6, l
        # neighbour rules
        for l, ns in nbr.items():
            z, i = l; a, c = endpoints(l, P)
            ev, od = (a, c) if parity(a) == 0 else (c, a)
            for (m, b) in ns:
                mz, mi = m; me = set(endpoints(m, P))
                if ev in me: assert mi == i ^ 1, ('even', l, m)
                elif od in me: assert mi == i ^ 2, ('odd', l, m)
                else:
                    assert mi == i
                    # displaced by +-e_{i^3}
                    diff = [(mz[k]-z[k]) % P[k] for k in range(4)]
                    nz = [k for k in range(4) if diff[k] != 0]
                    assert nz == [i ^ 3] and diff[i^3] in (1, P[i^3]-1), (l, m)
        out[pair] = (len(nbr), bad, dict(types))
    return out
for P in [(6,6,6,6), (6,8,10,6), (8,6,6,12), (10,10,6,8)]:
    print(P, run(P))

import sys, itertools; sys.path.insert(0, sys.argv[1])
from graph import *
from collections import Counter, defaultdict
from fractions import Fraction as Q

def build(P, pair):
    sel = lambda l: col(*l) in pair
    out = defaultdict(list)   # node -> list of (nbr, plaquette)
    pl_of_link = defaultdict(list)
    for (b, bd) in plaqs(P):
        s = [l for l, o in bd if sel(l)]
        u = [l for l, o in bd if not sel(l)]
        out[s[0]].append((s[1], b)); out[s[1]].append((s[0], b))
        for l in u: pl_of_link[l].append((b, s[0], s[1]))
    return out, pl_of_link, sel

def stats(P, pair, mmax=8):
    out, plu, sel = build(P, pair)
    def succ(f):  # f = (a, b, p)
        a, b, p = f
        return [(b, c, q) for c, q in out[b] if q != p]
    def closed(f, m):  # (B^m)_{ff}
        cur = Counter({f: 1})
        for _ in range(m):
            nxt = Counter()
            for g, n in cur.items():
                for h in succ(g): nxt[h] += n
            cur = nxt
        return cur[f]
    def D4(f):
        cur = Counter({f: 1})
        for _ in range(4):
            nxt = Counter()
            for g, n in cur.items():
                for h in succ(g): nxt[h] += n
            cur = nxt
        return sum(n*n for n in cur.values())
    res = {'node_out': Counter(), 'node_in_D4': Counter(), 'unsel': Counter(), 'types': Counter()}
    bases = list(itertools.product(range(2), repeat=4))
    for z in bases:
        for i in range(4):
            l = (z, i)
            if sel(l):
                outs = [(l, c, q) for c, q in out[l]]
                ins = [(c, l, q) for c, q in out[l]]
                key = tuple([sum(closed(f, m) for f in outs) for m in (2, 4, 6, 8)]
                            + [sum(D4(f) for f in outs), sum(D4(f) for f in ins)])
                res['node_out'][key] += 1
                for f in outs:
                    a, b, q = f
                    t = 'adj' if set(endpoints(a, P)) & set(endpoints(b, P)) else 'par'
                    res['types'][(t, closed(f, 4), closed(f, 6), D4(f), D4((b, a, q)))] += 1
            else:
                fs = [(s0, s1, b) for b, s0, s1 in plu[l]]
                key = tuple([sum(closed(f, m) for f in fs) for m in (4, 6, 8)]
                            + [sum(D4(f) for f in fs), sum(D4((f[1], f[0], f[2])) for f in fs)])
                res['unsel'][key] += 1
    return res

for P in [(6,6,6,6), (6,6,6,8), (8,8,8,8), (6,10,8,12)]:
    for pair in ((0,1),(2,3)):
        r = stats(P, pair)
        print(P, pair)
        print('  node: (B2,B4,B6,B8 out-sums, D4 out, D4 in) ->', dict(r['node_out']))
        print('  unselected: (B4,B6,B8 sums, D4 f, D4 fbar) ->', dict(r['unsel']))
        print('  per-edge types (type,B4,B6,D4f,D4fbar) ->', dict(r['types']))
        sys.stdout.flush()
x = Q(3, 20)
S = 2*(4*x**4 + 170*x**6 + 7110*x**8/(1-25*x**2))
print('S =', S, S < Q(1, 60))

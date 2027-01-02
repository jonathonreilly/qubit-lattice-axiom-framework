# Falsifier test for Lemma POLY (cmtex-slice-r2.md section 4).
# Blocks: label n, cyclic list of visits (node, sign) with alternating signs +,-,+,-..., fixed SU(2) transports.
# (i) Monte Carlo estimate of the Haar integral of prod chi_n(W_beta);
# (ii) the bound  prod_i 1/(s_i+1)! * sqrt(sum_M 4^Frow) * sqrt(sum_M 4^Fcol).
# Floating point guide only.
import numpy as np, itertools, math, sys
rng = np.random.default_rng(20261212)

def qmul(a, b):
    a0,a1,a2,a3 = a[...,0],a[...,1],a[...,2],a[...,3]
    b0,b1,b2,b3 = b[...,0],b[...,1],b[...,2],b[...,3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,
                     a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1,
                     a0*b3+a1*b2-a2*b1+a3*b0], axis=-1)
def qinv(a):
    return a*np.array([1,-1,-1,-1.0])
def haar(n):
    q = rng.normal(size=(n,4)); return q/np.linalg.norm(q,axis=1,keepdims=True)
def chi(n, t):   # t = trace = 2 cos theta
    if n == 1: return t
    if n == 2: return t*t-1
    if n == 3: return t**3-2*t
    raise ValueError

def mc_integral(nodes, blocks, nsamp=4_000_000, chunk=200_000):
    tot = 0.0; tot2 = 0.0; done = 0
    while done < nsamp:
        g = {i: haar(chunk) for i in nodes}
        val = np.ones(chunk)
        for (n, visits, Ts) in blocks:
            w = None
            for (i, sg), T in zip(visits, Ts):
                x = g[i] if sg > 0 else qinv(g[i])
                w = x if w is None else qmul(w, x)
                w = qmul(w, np.broadcast_to(T, w.shape))
            val = val*chi(n, 2*w[:,0])
        tot += val.sum(); tot2 += (val*val).sum(); done += chunk
    m = tot/done; sd = math.sqrt(max(tot2/done-m*m,0)/done)
    return m, sd

def matchings(items, bad):
    # perfect matchings of list items; bad(a,b) True => pair forbidden
    if not items: yield []; return
    a = items[0]
    for j in range(1, len(items)):
        b = items[j]
        if bad(a,b): continue
        rest = items[1:j]+items[j+1:]
        for m in matchings(rest, bad): yield [(a,b)]+m

def poly_bound(nodes, blocks):
    # corners: (beta, a, v)
    corners_at = {i: [] for i in nodes}
    for bi,(n, visits, Ts) in enumerate(blocks):
        for a in range(n):
            for v,(i,sg) in enumerate(visits):
                assert sg == (1 if v%2==0 else -1)
                corners_at[i].append((bi,a,v))
    for i in nodes:
        if len(corners_at[i])%2: return 0.0, 0, 0
    bad = lambda c1,c2: (c1[0]==c2[0] and c1[2]==c2[2])
    per_node = [list(matchings(corners_at[i], bad)) for i in nodes]
    pref = 1.0
    for i in nodes: pref /= math.factorial(len(corners_at[i])//2+1)
    def ncycles(pairs, seg):
        # union-find over corners
        par = {}
        def f(x):
            while par.setdefault(x,x) != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        for (c1,c2) in pairs: par[f(c1)] = f(c2)
        for (c1,c2) in seg: par[f(c1)] = f(c2)
        return len({f(x) for x in list(par)})
    rowseg = []; colseg = []
    for bi,(n, visits, Ts) in enumerate(blocks):
        k = len(visits)
        for a in range(n):
            for v in range(k):
                c1 = (bi,a,v); c2 = (bi,a,(v+1)%k)
                (colseg if v%2==0 else rowseg).append((c1,c2))
    Srow = 0.0; Scol = 0.0; nM = 0; direct = 0.0
    for combo in itertools.product(*per_node):
        pairs = [p for m in combo for p in m]
        fr = ncycles(pairs, rowseg); fc = ncycles(pairs, colseg)
        Srow += 4.0**fr; Scol += 4.0**fc; nM += 1
    return pref*math.sqrt(Srow*Scol), nM, pref

def rT(k): return [haar(1)[0] for _ in range(k)]
def idT(k): return [np.array([1.0,0,0,0]) for _ in range(k)]

tests = []
# E1: 4-gon on nodes 1..4 plus 2-gons on (1,2) and (3,4)
for name, mk in (("random T", rT), ("identity T", idT)):
    tests.append(("E1 4-gon + two 2-gons, "+name, [1,2,3,4],
        [(1, [(1,1),(2,-1),(3,1),(4,-1)], mk(4)), (1, [(1,1),(2,-1)], mk(2)), (1, [(3,1),(4,-1)], mk(2))]))
    tests.append(("E2 two 4-gons on the same nodes, "+name, [1,2,3,4],
        [(1, [(1,1),(2,-1),(3,1),(4,-1)], mk(4)), (1, [(1,1),(2,-1),(3,1),(4,-1)], mk(4))]))
    tests.append(("E3 two label-2 2-gons on (1,2), "+name, [1,2],
        [(2, [(1,1),(2,-1)], mk(2)), (2, [(1,1),(2,-1)], mk(2))]))
    tests.append(("E4 6-gon + three 2-gons on (1,2),(3,4),(5,6), "+name, [1,2,3,4,5,6],
        [(1, [(1,1),(2,-1),(3,1),(4,-1),(5,1),(6,-1)], mk(6)), (1, [(1,1),(2,-1)], mk(2)), (1, [(3,1),(4,-1)], mk(2)), (1, [(5,1),(6,-1)], mk(2))]))
    tests.append(("E5 6-gon + three 2-gons on (2,3),(4,5),(6,1), "+name, [1,2,3,4,5,6],
        [(1, [(1,1),(2,-1),(3,1),(4,-1),(5,1),(6,-1)], mk(6)), (1, [(3,1),(2,-1)], mk(2)), (1, [(5,1),(4,-1)], mk(2)), (1, [(1,1),(6,-1)], mk(2))]))
    tests.append(("E6 4-gon + label-2 2-gon on (1,2) + 2-gon (3,4) + 4-gon again, "+name, [1,2,3,4],
        [(1, [(1,1),(2,-1),(3,1),(4,-1)], mk(4)), (2, [(1,1),(2,-1)], mk(2)), (1, [(3,1),(4,-1)], mk(2)), (1, [(1,1),(2,-1),(3,1),(4,-1)], mk(4)), (1, [(3,1),(4,-1)], mk(2))]))
    tests.append(("E7 label-2 4-gon + two label-2 2-gons, "+name, [1,2,3,4],
        [(2, [(1,1),(2,-1),(3,1),(4,-1)], mk(4)), (2, [(1,1),(2,-1)], mk(2)), (2, [(3,1),(4,-1)], mk(2))]))
    tests.append(("E8 4-gon visiting node 1 twice (1,2,1,3) + 2-gons (1,2),(1,3), "+name, [1,2,3],
        [(1, [(1,1),(2,-1),(1,1),(3,-1)], mk(4)), (1, [(1,1),(2,-1)], mk(2)), (1, [(1,1),(3,-1)], mk(2))]))
worst = 0.0
for name, nodes, blocks in tests:
    bound, nM, pref = poly_bound(nodes, blocks)
    m, sd = mc_integral(nodes, blocks, nsamp=3_000_000)
    ratio = abs(m)/bound if bound > 0 else float('nan')
    worst = max(worst, (abs(m)-4*sd)/bound if bound>0 else 0)
    print("%-62s MC=%+.5f +- %.5f  bound=%.5f  (#M=%d, prefactor=%.5g)  |MC|/bound=%.3f" % (name, m, sd, bound, nM, pref, ratio))
print("largest (|MC|-4sd)/bound over tests: %.3f  (a value above 1 would refute the lemma)" % worst)

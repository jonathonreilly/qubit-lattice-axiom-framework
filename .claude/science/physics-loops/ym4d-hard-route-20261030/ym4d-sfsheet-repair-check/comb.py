from fractions import Fraction as Q
from itertools import product, permutations
from math import comb, factorial

def tree_and_pairs(d):
    sites = list(product((-1,0,1), repeat=d))
    edges = []  # (x, mu) edge from x to x+e_mu, both in cell
    for x in sites:
        for mu in range(d):
            if x[mu] < 1:
                edges.append((x, mu))
    assert len(edges) == 2*d*3**(d-1)
    # tree: edge in direction mu in tree iff all coords nu>mu are 0 (root)
    tree = {e for e in edges if all(e[0][nu]==0 for nu in range(e[1]+1, d))}
    assert len(tree) == 3**d - 1
    # check tree spans and is a tree (union-find)
    par = {s: s for s in sites}
    def f(s):
        while par[s] != s:
            par[s] = par[par[s]]; s = par[s]
        return s
    for (x, mu) in tree:
        y = list(x); y[mu] += 1; y = tuple(y)
        a, b = f(x), f(y)
        assert a != b
        par[a] = b
    assert len({f(s) for s in sites}) == 1
    free = [e for e in edges if e not in tree]
    plaqs = set()
    for (x, mu) in free:
        nus = [nu for nu in range(mu+1, d) if x[nu] != 0]
        # edge x->x+mu: coordinate x[nu] displaced; note x+mu has same nu coords
        nu = max(nus)
        s = 1 if x[nu] > 0 else -1
        xp = list(x); xp[nu] -= s; xp = tuple(xp)
        # transverse sides: nu-edges between xp and x, and between xp+mu and x+mu
        def nu_edge(p, q):
            # edge in direction nu joining p and q (differ by 1 in nu)
            lo = p if p[nu] < q[nu] else q
            return (lo, nu)
        xm = list(x); xm[mu] += 1; xm = tuple(xm)
        xpm = list(xp); xpm[mu] += 1; xpm = tuple(xpm)
        assert nu_edge(xp, x) in tree and nu_edge(xpm, xm) in tree
        # nearer edge (xp,mu) displaced-higher count strictly smaller
        cnt = lambda z: sum(1 for k in range(mu+1, d) if z[k] != 0)
        assert cnt(xp) < cnt(x)
        plaqs.add(frozenset([(x, mu), (xp, mu)]))
    assert len(plaqs) == len(free)
    return len(tree), len(free)

def face_graph(d, selected_axes):
    pos = list(product((-1,0,1), repeat=d-1))
    removed = {tuple([0]*(d-1))}
    for ax in selected_axes:
        for s in (1,-1):
            p = [0]*(d-1); p[ax] = s; removed.add(tuple(p))
    assert len(removed) == 7
    V = [p for p in pos if p not in removed]
    Vs = set(V)
    E = []
    for p in V:
        for k in range(d-1):
            if p[k] < 1:
                q = list(p); q[k] += 1; q = tuple(q)
                if q in Vs:
                    E.append((p, q))
    par = {p: p for p in V}
    def f(s):
        while par[s] != s:
            par[s] = par[par[s]]; s = par[s]
        return s
    for p, q in E:
        a, b = f(p), f(q)
        if a != b: par[a] = b
    comps = len({f(p) for p in V})
    return len(V), len(E), comps

def cut_counts(d):
    z = o = t = 0
    for x in product((-1,0,1), repeat=d):
        for mu in range(d):
            for nu in range(mu+1, d):
                c = (x[mu] == 1) + (x[nu] == 1)  # base at +1 means link leaves cell
                if c == 0: z += 1
                elif c == 1: o += 1
                else: t += 1
    return z, o, t

for d in (4, 5):
    print(d, 'tree,free', tree_and_pairs(d))
    print(d, 'cuts', cut_counts(d))
print('face4', face_graph(4, (0,1,2)))
print('face5', face_graph(5, (0,1,2)))
# (14) averages
avg = Q(sum(comb(3,j)*2**j*(j*j+4*j)**2 for j in range(4)), 27)
print('(14) avg', avg, float(avg))

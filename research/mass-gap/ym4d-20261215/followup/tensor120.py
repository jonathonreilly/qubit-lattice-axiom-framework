"""Finite rational controls for the next-bit heat-bath estimate."""
from fractions import Fraction as Q
from math import comb


def cheb(n, x):
    a, b = 1, x
    for _ in range(abs(n)):
        a, b = b, 2*x*b - a
    return a


def shifted(n, d, x):
    # Degree d+1 approximation of x^(n+1), preserving both endpoints.
    return x * sum(Q(comb(2*n, k), 4**n) *
                   (cheb(k-n, 2*x-1) if abs(k-n) <= d else 1)
                   for k in range(2*n+1))


def check_polynomial():
    for n, d in ((9, 4), (32, 10)):
        tail = sum(Q(comb(2*n, k), 4**n)
                   for k in range(2*n+1) if abs(k-n) > d)
        for j in range(17):
            x = Q(j, 16)
            assert shifted(n, n, x) == x**(n+1)
            assert abs(shifted(n, d, x)-x**(n+1)) <= 2*x*tail
        assert shifted(n, d, Q(1)) == 1


def circle(a, b, pinned):
    # R is similar to the reversible two-state Markov matrix W/(a+3b).
    # The first auxiliary reading is a label with emission weights 1,4.
    L, h = 12, 6
    W = ((a+2*b, b), (3*b, a))
    states = range(1 << L)
    x = [s & 1 for s in states]
    y = [(s >> h) & 1 for s in states]
    base = []
    for s in states:
        weight = 1
        for i in range(L):
            weight *= W[(s >> i) & 1][(s >> ((i+1) % L)) & 1]
        base.append(weight)
    assert sum(base) == (a+3*b)**L + (a-b)**L
    wt = [base[s]*(1+3*x[s] if pinned else 1) for s in states]
    den = sum(wt)
    def mean(f):
        return Q(sum(w*v for w, v in zip(wt, f)), den)
    def inner(f, g):
        return Q(sum(w*u*v for w, u, v in zip(wt, f, g)), den)
    def redraw(f, retained, weights):
        num, norm = {}, {}
        for s, w, v in zip(states, weights, f):
            i = s & retained
            num[i] = num.get(i, 0)+w*v
            norm[i] = norm.get(i, 0)+w
        vals = {i: Q(num[i], norm[i]) for i in num}
        return [vals[s & retained] for s in states]
    even = sum(1 << i for i in range(0, L, 2))
    odd = ((1 << L)-1)^even
    def T(f, weights=wt):
        for retained in (odd, even, odd):
            f = redraw(f, retained, weights)
        return f
    p = mean(x)
    variance = p*(1-p)
    f = [v-p for v in x]
    g = redraw(f, 1 << h, wt)
    assert inner(f, g) == inner(g, g)
    u = g
    for _ in range(2):
        u = T(u)
        assert inner(f, u) == inner(f, g)
    if pinned:
        assert mean(T(f, base)) != 0
    v = T(T(f))
    z = T(T(v))
    returned = [(r+p) for r in z]
    by_branch = redraw(returned, 1, wt)
    assert by_branch[1]-by_branch[0] == inner(v, v)/variance
    assert inner(f, z) == inner(v, v)
    assert inner(g, g) <= inner(v, v) <= variance
    return inner(g, g)/variance, inner(v, v)/variance


def check_coupling():
    # Joint exterior proposal. Three exterior values, acceptances A0 and A1.
    weights = [Q(1, 2), Q(1, 6), Q(1, 3)]
    a = [Q(2, 7), Q(1, 3), Q(3, 4)]
    b = [Q(3, 7), Q(1, 4), Q(5, 8)]
    z = sum(w*max(u, v) for w, u, v in zip(weights, a, b))
    for own, other in ((a, b), (b, a)):
        norm = sum(w*u for w, u in zip(weights, own))
        fresh = sum(w*max(0, v-u) for w, u, v in zip(weights, own, other))
        for w, u in zip(weights, own):
            target = w*u/norm
            assert (w*u+fresh*target)/z == target


def check_tree(s):
    from itertools import product
    sites = list(product(range(s), repeat=3))
    def link(x, d):
        return tuple(x), d
    known = {link(x, d) for d in range(3) for x in sites
             if x[d] < s-1 and all(v == 0 for v in x[:d])}
    assert len(known) == s**3-1
    def step(x, d, transverse):
        t = transverse
        lower = list(x)
        lower[t] -= 1
        far = list(lower)
        far[d] = (far[d]+1) % s
        assert {link(lower, d), link(lower, t), link(far, t)} <= known
        assert link(x, d) not in known
        known.add(link(x, d))
    for d, t in [(1, 0), (2, 1), (2, 0)]:
        for x in sites:
            if x[d] < s-1 and x[t] and all(v == 0 for v in x[:t]):
                step(x, d, t)
    for d in range(3):
        for x in sites:
            if x[d] != s-1:
                continue
            dirs = [t for t in range(3) if t != d and x[t]]
            if dirs:
                step(x, d, dirs[0])
            else:
                known.add(link(x, d))
    assert len(known) == 3*s**3


if __name__ == "__main__":
    check_coupling()
    for side in (4, 8):
        check_tree(side)
    check_polynomial()
    circle(7, 1, True)
    signal, memory = circle(3997, 1, False)
    assert memory >= signal > Q(99, 100)
    print("Tree, joint rejection, Chebyshev tails, prefix, support, branch difference and slow sign pass")

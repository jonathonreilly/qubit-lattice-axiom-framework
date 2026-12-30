"""CT294. Exact product-chain checks and finite selection controls. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, prod, sqrt


def check_tensor():
    sig = Q(49, 50)
    bits = list(product((-1, 1), repeat=3))
    # Distinct conditional covariance structures. A label moves the slow column.
    for j in range(3):
        f = {x: Q(4*x[j]+x[(j+1) % 3]*x[j]+3*prod(x)+2*x[0], 7) for x in bits}
        g = {x: f[x]+Q(x[(j+2) % 3]-2*prod(x), 8) for x in bits}
        S = [tuple(i for i in range(3) if m >> i & 1) for m in range(1, 8)]
        def coeff(h):
            return {s: sum(h[x]*prod(x[i] for i in s) for x in bits)/8 for s in S}
        def shares(c):
            return [sum(c[s]**2/len(s) for s in S if i in s) for i in range(3)]
        p, q = coeff(f), coeff(g)
        u, v = shares(p), shares(q)
        assert sum(u) == sum(y*y for y in f.values())/8
        assert sum(v) == sum(y*y for y in g.values())/8
        assert sum(p[s]**2*len(s) for s in S) > sum(u)
        for i in range(3):
            cost = sum((f[x]-f[x[:i]+(-x[i],)+x[i+1:]])**2 for x in bits)/32
            assert cost == sum(p[s]**2 for s in S if i in s) >= u[i]
        for d in range(1, 8):
            good = [sum((i+j+t) % 4 != 0 and i != j for t in range(d)) for i in range(3)]
            r = [sig**t for t in good]
            # Direct endpoint sum vs centered tensor components.
            cov = sum(f[x]*g[y]*prod(1+x[i]*y[i]*r[i] for i in range(3))
                      for x,y in product(bits, repeat=2))/64
            assert cov == sum(p[s]*q[s]*prod(r[i] for i in s) for s in S)
            bad = sum((u[i]+v[i])/2 for i in range(3) if 2*good[i] < d)
            assert abs(cov) <= sig**(d/2)*(sum(u)+sum(v))/2 + bad


def check_flags():
    assert 1-exp(-4/1000)*(1-sqrt(19/20)) < 49/50
    for d in range(1, 13):
        for mask in range(1 << d):
            if mask.bit_count()*2 <= d:
                continue
            for B in (2, 4, 6):
                last, count = -B, 0
                for i in range(d):
                    if (mask >> i) & 1 and i >= last+B:
                        last, count = i, count+1
                assert count >= 1 and 2*B*count >= d
    for n in (2, 7, 41):
        # The same active sign is selected with certainty. Using its base
        # probability 1/n without a density cost would give a false bound.
        a = [1 if j == 0 else 0 for j in range(n)]
        H = sum(x*log(n*x) for x in a if x)
        assert H == log(n) and sum(x*x for x in a) == 1 > 1/n
        for b in (2, 4, 16):
            assert Q(1,n)**b < Q(1,n)
            assert sum(Q(1,b) for _ in range(b))*log(n) == H
        for t in (.2, 2., 10.):
            assert t <= H+log((exp(t)+n-1)/n)


if __name__ == "__main__":
    check_tensor()
    check_flags()
    print("Tensor pairings, flags, selection penalty and shared-label controls passed.")

"""Orthogonal prefix experiment, OC245. Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import cos, pi, sqrt, exp, asinh


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def minus(a, b):
    return tuple(x-y for x, y in zip(a, b))


def mul(t, a):
    return tuple(t*x for x in a)


def young():
    delta = Q(2, 3)
    s = [(Q(1), Q(0)), (Q(-3, 5), Q(4, 5))]
    for p in (Q(0), Q(1, 5), Q(1, 2), Q(1)):
        wt = (p, 1-p)
        t = tuple(dot(wt, v) for v in zip(*s))
        e = [(Q(1, 3), Q(2, 3)), (Q(-1), Q(0))]
        def phi(v, x):
            return delta*(dot(v, x)-1)-dot(v, t)+(dot(t, t)+1-dot(v, v))/4
        def deficit(v, x):
            d = minus(minus(v, x), mul(-1/delta, t))
            return (1-dot(v, v))/12+dot(d, d)/3
        assert sum(w*phi(v, x) for w,v,x in zip(wt,e,s)) == -sum(
            w*deficit(v, x) for w,v,x in zip(wt,e,s))
        assert sum(w*dot(minus(x, mul(1/delta, t)), minus(x, mul(1/delta, t)))
                   for w,x in zip(wt,s)) == 1-3*dot(t,t)/4
    # At the extremal perpendicular point take a trial z rotated toward q.
    # Test the worst parallel external field +5 and a second direction.
    for j in range(5):
        L = j + 12 - 2*sqrt(26)
        for ell in (-5, 0, 5):
            angle = .01
            u, v = cos(angle), sqrt(1-cos(angle)**2)
            old = ell + 2*sqrt(26)
            new = ell*u + sqrt((4+u)**2+(1+v)**2) + sqrt(26)
            start = ell + j + 12
            assert abs(start-old-L) < 1e-12 and new > old
            assert ell*u+sqrt((4+u)**2+(1-v)**2)+sqrt(26) < old


def binary():
    # Exact common-pin mixture. X_i conditionally independent, correlated
    # in the row, each prefix innovation centered under the row probability.
    n = 4
    signs = (-1, 1)
    prob = {}
    for z in signs:
        for x in product(signs, repeat=n):
            p = Q(1, 2)
            for t in x:
                p *= Q(3 if t == z else 1, 4)
            prob[z,x] = p
    assert sum(prob.values()) == 1
    def mean(a):
        return sum(prob[o]*a[o] for o in prob)
    def inner(a, b):
        return sum(prob[o]*a[o]*b[o] for o in prob)
    def cond(a, key):
        num, den = {}, {}
        for o in prob:
            k = key(*o)
            num[k] = num.get(k, 0)+prob[o]*a[o]
            den[k] = den.get(k, 0)+prob[o]
        return {o: num[key(*o)]/den[key(*o)] for o in prob}
    def diff(a,b):
        return {o:a[o]-b[o] for o in prob}
    def add(rows):
        return {o:sum(a[o] for a in rows) for o in prob}
    def prefix(a,i):
        return cond(a,lambda z,x:x[:i])
    S, A, U, raw = [], [], [], []
    for i in range(n):
        w = {(z,x):Q(x[i]*(2+sum(x[:i]))) for z,x in prob}
        b = diff(w,prefix(w,i))
        c = cond(b,lambda z,x:(z,x[:i]))
        s = diff(b,c)
        a = prefix(s,n)
        u = prefix(a,i+1)
        assert not any(prefix(a,i).values())
        assert not any(cond(s,lambda z,x:z).values())
        assert inner(s,s) == inner(b,u)
        assert all(inner(s,t) == 0 for t in S)
        S.append(s); A.append(a); U.append(u); raw.append(b)
    y = add(S)
    f = prefix(y,n)
    assert f == add(A) and not mean(f)
    assert inner(y,y) == sum(inner(s,s) for s in S)
    assert f != add(U) and inner(f,f) < inner(y,y)
    # A second conditionally independent pin measures the projected square.
    assert inner(f,f) == inner(f,y)
    # A martingale orthogonal before revealing Z need not remain centered.
    assert any(cond(add(raw),lambda z,x:z).values())


def normal():
    for m in (8,32,128,512):
        for g in (1.,1/m):
            mu = g/m
            d = 8+mu*mu
            for p in (0., pi/4, pi):
                # Take equal momentum in every spatial direction.
                b = d-6*cos(p)
                E = 2*asinh(sqrt((b-2)/4))
                r = exp(-E)
                sigma = 1/r-r
                assert abs((1/r+r)-b) < 1e-12
                full = b/sigma
                assert abs(full*(1-r*r)/(1+r*r)-1) < 1e-10
                cost = d/sigma
                assert cost*2 >= full-1e-10
                if p == 0:
                    assert cost > 3*full
                    assert abs(cost*g/m-4) < .02
                if p == pi:
                    assert cost < full
            assert (d-2)/d >= .75
        for N in (m,m*m):
            q = Q(1)+Q(N,4)
            r2 = (q-1)/(q+1)
            assert q*(1-r2)/(1+r2) == 1
            # Conditioning X_i on the first i-1 independent noisy copies
            # leaves common variance 1/(i+3), plus one of private variance.
            assert all(1/(1+Q(1,i+3)) >= Q(4,5) for i in (1,N))
            assert q > Q(5,4)
    print("OC245 conditional costs and counterchecks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    young()
    binary()
    normal()


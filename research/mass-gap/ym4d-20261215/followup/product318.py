"""Finite diagnostics for PR318. Floating-point tolerances unless marked."""
from itertools import product
from math import exp, fsum, isclose, log, pi, sqrt
from fractions import Fraction as F


def check(mu, lam, b, p, w, r):
    states = range(len(mu))
    u, d, j = b//2-2*w, p//2-w, b-6*w-2*r
    assert d >= u+w and 1 <= r < u-w

    def k(t, x, y):
        return 1-lam**t + (lam**t/mu[x] if x == y else 0)

    def heat(t):
        return 1+(len(mu)-1)*lam**t

    def info(t):
        return fsum(mu[x]*mu[y]*k(t,x,y)*log(k(t,x,y))
                    for x,y in product(states, repeat=2))

    def pair(x, y, z, t):
        # Original time order x-, x+, y-, y+.
        s = mu[x]*mu[y]*mu[z]*mu[t]*k(2*w,x,y)*k(2*w,z,t)
        return (s*k(u,y,z)*k(u,t,x)/heat(b),
                s*k(2*d,x,y)*k(2*d,z,t)/heat(p)**2)

    table = [pair(*v) for v in product(states,repeat=4)]
    for row in zip(*table):
        assert isclose(fsum(row), 1, rel_tol=2e-11)
    affinity = fsum(sqrt(x*y) for x,y in table)
    delta = info(u-w)-info(u)
    assert -1e-10 <= delta <= w/r*log(heat(j))+1e-10
    assert affinity <= 1/sqrt(heat(b)) + 1e-10
    assert affinity >= exp(-3*delta)/(sqrt(heat(b))*heat(p))-1e-10

    # Two columns of one open stationary path and an independent conditional
    # redraw given the displaced pins. Test both log charges separately.
    raw = [0.]*6
    for x,y,z,t,a,c in product(states,repeat=6):
        prob = (mu[x]*mu[y]*mu[z]*mu[t]*mu[a]*mu[c] *
                k(w,x,y)*k(u-w,y,z)*k(w,z,t) *
                k(w,a,y)*k(u-w,y,c)*k(w,c,t)/k(u,y,t))
        vals = (1,log(k(u-w,y,z)/k(u,x,z)),
                log(k(u-w,y,c)/k(u,y,t)),log(k(2*d,x,a)),log(k(2*d,z,c)),
                log(k(u,a,c)/k(u,x,z)))
        for i,v in enumerate(vals):
            raw[i] += v*prob
    assert abs(raw[0]-1) < 2e-10 and abs(raw[5]) < 2e-10
    assert all(abs(raw[i]-delta)<2e-10 for i in (1,2))
    assert all(raw[i]>=2*info(d)-info(d-w)-2e-10 for i in (3,4))
    # A shared reference can beat every product, arbitrarily close to one.
    return affinity


def exact():
    for n in (2,3,19,10000):
        gram = [F(1,n)]*n
        assert sum(gram)**2 == n*sum(x*x for x in gram)
        assert 1 > F(1,n)
    # Sign-pair table, uniform product and signed rank-one optimum.
    assert F(9,10)**2 > F(79,100)
    z = F(1,5)
    assert (25*(1+z)**2-60*z)/16 == F(3,2)
    assert F(2,3)**2 < F(79,100)
    assert (1-exp(-pi))**12 < .79


if __name__ == "__main__":
    exact()
    values = [check(mu, lam, b, p, w, r)
              for mu in ([.5,.5],[1-1e-8,1e-8],[.1,.3,.6])
              for lam in (.1,.7,.97,.99999)
              for b,p,w,r in ((20,20,1,3),(32,64,2,5),(64,74,4,10))]
    assert min(values)<.79**.25<max(values)
    print(len(values), "ordinary product comparisons passed")

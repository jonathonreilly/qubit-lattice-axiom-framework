"""Two-prefix response checks. Python 3 with NumPy and SciPy."""
from fractions import Fraction as F
from itertools import product
from math import log, log1p, sqrt
import numpy as np
from scipy.special import eval_gegenbauer, eval_legendre, i1


def charges(p):
    """Exact crossed trace, Pearson and bounded joint-vs-product score."""
    x = set(a for a, b in p)
    y = set(b for a, b in p)
    l = {a: sum(p[a, b] for b in y) for a in x}
    r = {b: sum(p[a, b] for a in x) for b in y}
    q = {(a, b): l[a] * r[b] for a, b in p}
    c = sum((p[k] - q[k])**2 / q[k] for k in p)
    g = sum((p[k] - q[k])**2 / (p[k] + q[k]) for k in p)/2
    assert c == sum((p[a, b]/l[a])*(p[a, b]/r[b]) for a, b in p) - 1
    return c, g


def score(p):
    s = F(0)
    for (a, b), (x, y) in product(p, repeat=2):
        u, v = p[a, b]*p[x, y], p[a, y]*p[x, b]
        s += (u-v)**2 / (u+v)
    return s/2


def prefixes(p, i, j):
    cells = {}
    for (x, y), prob in p.items():
        z = cells.setdefault((x[:i], y[:j]), {})
        k = x[i], y[j]
        z[k] = z.get(k, 0) + prob
    c, g = F(0), F(0)
    for z in cells.values():
        m = sum(z.values())
        u, v = charges({k: a/m for k, a in z.items()})
        c += m*u
        g += m*v
    return c, g


def bits(t, e, tag):
    pi = (1-e, e)
    def step(i, j):
        return (i == j)*t + (1-t)*pi[j]
    p = {(i, j): step(i, j)*step(j, i)/(1+t*t)
         for i, j in product(range(2), repeat=2)}
    stat = {(i, j): pi[i]*step(i, j) for i, j in p}
    pad = {((a, a ^ i), (b, b ^ j)): p[i,j]/4
           for i, j, a, b in product(range(2), repeat=4)}
    c, g = charges(p)
    for i, j in product(range(2), repeat=2):
        assert prefixes(pad, i, j) == ((c,g) if i == j == 1 else (0,0))
        bare = {(a, b): sum(w for (x,y), w in pad.items()
                            if x[i] == a and y[j] == b)
                for a, b in product(range(2), repeat=2)}
        assert charges(bare) == (0, 0)
    d = score(pad)
    assert d == score(p) and 0 < d <= 64*g
    assert d <= 2*(1-1/(1+c)**2)
    # Haar = uniform on the two labels. Repeated trials with fresh
    # pins, versus retries conditional on an unchanged pair of pins.
    m = {i: sum(p[i,j] for j in range(2)) for i in range(2)}
    weights = [4*p[i,j]**2/(m[i]*m[j]) for i,j in p]
    r = sum(weights)/16
    s = sum((1-float(r))**k/k for k in range(1, 161))
    assert abs(log(4)-s-log1p(float(c))) < 1e-13
    assert sum(map(log, weights)) < 0 < log1p(float(c))
    print(tag, "D %.8g station %.8g log(1+C) %.8g 64G %.8g" %
          (d, score(stat), log1p(float(c)), 64*g))
    return d, score(stat), c, g


def column(q, beta=.8):
    # Opposite links on the four-step column with all off-column links fixed.
    angle = np.arange(1, q+1)*np.pi/(q+1)
    x, w = np.cos(angle), 2*np.sin(angle)**2/(q+1)
    z, v = np.polynomial.legendre.leggauss(q)
    v /= 2
    s = np.sin(angle)
    p = x[:,None,None]+x[None,:,None]
    r = beta*np.sqrt(18+8*p+2*(x[:,None,None]*x[None,:,None]
                               +s[:,None,None]*s[None,:,None]*z))
    mu = np.exp(4*beta*p)*(2*i1(r)/r)**2
    W = w[:,None,None]*w[None,:,None]*v
    mu /= np.sum(W*mu)
    m = np.sum((mu @ v)*w, axis=1)
    k = mu/m[:,None,None]
    direct = np.sum(W*(mu-m[:,None,None]*m[None,:,None])**2
                    /(m[:,None,None]*m[None,:,None]))
    trace = np.sum(W*k*k.transpose(1,0,2))-1
    wrong = np.sum(W*(k-1)**2)
    assert abs(direct-trace) < 1e-12 and abs(wrong-trace) > 1e-5
    def block(d):
        total = 0.
        for ell in range(d+1):
            # Real S^2 harmonics, averaged over pairs with fixed angle.
            f = np.asarray([s**ell*eval_gegenbauer(a-ell,ell+1,x)
                            for a in range(max(1,ell),d+1)])
            f /= np.sqrt((f*f)@w)[:,None]
            b = (f*w) @ (k @ (v*eval_legendre(ell,z))) @ (f*w).T
            total += (2*ell+1)*np.trace(b@b)
        return total
    out = direct, block(2), block(10), wrong
    assert abs(out[2]-direct) < 1e-10
    return out


if __name__ == '__main__':
    bits(F(1,12), F(1,2), 'fixed')
    a, b, c, g = bits(F(1,100), F(1,10**10), 'rare fast')
    assert 64*g < F(1,50) and c > F(9,10)
    a, b, c, g = bits(F(999,1000), F(1,10**10), 'hidden')
    assert a > F(49,100) and b < F(1,10**8)
    u, v = column(20), column(32)
    assert max(abs(a-b) for a, b in zip(u,v)) < 1e-10
    print("pinned column C %.9f d2 %.9f d10 %.9f wrong %.9f" % v)
    threshold = 2*sqrt(44)/(1+sqrt(44))**2
    print("D threshold %.9f information targets %.9f %.9f" %
          (threshold, -.5*log(1-threshold/2), log1p(1/sqrt(44))))

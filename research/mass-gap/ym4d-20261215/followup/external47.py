"""EX47. Deterministic finite controls. Standard library, Python 3."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, fsum, log, log1p, pi, prod, sin, cos, tanh, sqrt


def close(a, b, tol=2e-12):
    assert abs(a - b) <= tol, (a, b)


def entropy(p):
    return -fsum(float(x) * log(float(x)) for x in p if x)


def marg(law, idx):
    out = defaultdict(F)
    for w, p in law.items():
        out[tuple(w[i] for i in idx)] += p
    return out


def check_circle():
    # Path enumeration with nonuniform invariant measure.
    pi0 = [F(k, 7) for k in [1, 2, 4]]
    r = F(4, 5)
    n, j = len(pi0), 6
    s = j // 2
    P = [[(1 - r)*p + r*(x == y) for y, p in enumerate(pi0)] for x in range(n)]
    law = {w: prod(P[w[t-1]][w[t]] for t in range(j))
           for w in product(range(n), repeat=j)}
    H = sum(law.values())
    assert H == 1+(n-1)*r**j
    law = {w: p/H for w, p in law.items()}

    def h(idx):
        return entropy(marg(law, idx).values())

    def heat(l):
        return log(float(1+(n-1)*r**l))

    def kernel(l, a, b):
        return 1-r**l + (r**l/pi0[b] if a == b else 0)

    a = [fsum(float(p) * log(float(kernel(j-l, w[0], w[l])))
              for w, p in law.items()) for l in range(j)]
    d = [0] + [a[l]-a[l-1] for l in range(1, j)]
    assert all(x < y for x, y in zip(d, d[1:]))
    X, Y, Z = [0], [s], [-1, 1]
    I = h(X)+h(Y)-h(X+Y)
    V = h(Z)+h(Y)-h(Z+Y)
    B = h(X+Z)+h(X+Y)-h(X)-h(X+Y+Z)
    C = h(X+[1])+h(X+Y)-h(X)-h(X+Y+[1])
    M = h(X+[1])+h(X+[-1])-h(X)-h(X+Z)
    close(B, V-I)
    close(B, 2*C-M)
    # Dropping the conditional redundancy is a strict overcount.
    assert 2*C-B > 1e-6
    nu = {(x,): p for (x,), p in marg(law, X).items()}
    row_kl = fsum(float(p) * log(float(p/(nu[x,]*P[x][y])))
                  for (x, y), p in marg(law, [0, 1]).items())
    close(d[s+1], C+row_kl)
    assert row_kl > 1e-6
    drop = heat(j-2)-heat(j)
    duo = d[s]+d[s+1]
    assert B < 2*d[s+1] and duo < drop
    assert heat(j)-heat(j+2) < duo
    assert heat(j) < I and heat(j) < (1-B/(2*V-B))*heat(j-2)
    q = marg(law, [0, s-1])
    for l, expected in [(s-1, drop-duo), (s+1, duo-heat(j)+heat(j+2))]:
        kl = fsum(float(p)*(log(float(p/(pi0[x]*pi0[y]*kernel(l,x,y)**2)))
                              +heat(2*l)) for (x, y), p in q.items())
        close(kl, expected)
    print("circle B, 2d_(s+1), adjacent sum, log-heat drop",
          *(f"{v:.8f}" for v in [B, 2*d[s+1], duo, drop]))


def J(v):
    if abs(v) == 1:
        return log(2.)
    return ((1+v)*log1p(v)+(1-v)*log1p(-v))/2


def sign(r, s):
    k = r**(s-1)
    c = 2*r*k/(1+(r*k)**2)
    v = (1+r*r)*(1+k*k)/(2*(1+(r*k)**2))*J(min(1., 2*k/(1+k*k)))
    return v, v-J(min(1., c)), c


def check_drift():
    # Gaussian sign observation, integrated directly against its two noise laws.
    v, b, c = sign(.84, 4)
    grid = [(i/40, exp(-.5*(i/40)**2)/sqrt(2*pi)/40)
            for i in range(-400, 401)]
    def test(t):
        m = [(tanh(t + sqrt(t)*z), p) for z, p in grid]  # even integrands
        V = v-fsum(p*J(c*x) for x, p in m)
        D = .5*c*c*fsum(p*(1-x*x)**2/(1-(c*x)**2) for x, p in m)
        return V, D
    for t in [.07, .5, 1., 3.]:
        eps = 1e-5
        close((test(t-eps)[0]-test(t+eps)[0])/(2*eps), test(t)[1], 2e-9)
    # Check against the integrated ratio. Missing the 1/2 fails this test.
    T, count = 24., 1200
    vals = [test(T*i/count) for i in range(count+1)]
    integral = T/(3*count)*fsum((1 if i in (0,count) else 2 if i%2 == 0 else 4)*d/u
                                  for i, (u,d) in enumerate(vals))
    close(integral, log(v/vals[-1][0]), 2e-6)
    assert 0 < log(v/b)-integral < .003 < abs(log(v/b)-2*integral)
    print("log ratio at precision 24, exact terminal", f"{integral:.7f}", f"{log(v/b):.7f}")


def check_haar():
    # Conditional likelihood tilt e^{+-6 beta x_0}, w directed along x_0.
    # Exact spherical quadrature weight sin^2(theta) dtheta up to normalization.
    beta = 2.
    prices = []
    for t in [256., 1024., 4096.]:
        angles = [pi*(i+.5)/2000 for i in range(2000)]
        def tilt(a):
            w = [sin(z)**2*exp((t+a)*(cos(z)-1)) for z in angles]
            total = fsum(w)
            return [x/total for x in w]
        p, q = tilt(6*beta), tilt(-6*beta)
        cost = fsum((x-y)**2/(x+y) for x,y in zip(p,q) if x+y)
        prices.append(cost)
    assert all(x>8*y for x,y in zip(prices, prices[1:]))
    print("radial channel triangular discrimination", *(f"{v:.8g}" for v in prices))


def check_scales():
    for m in [32, 128, 512]:
        L = m*m
        s = 3*m
        v, b, _ = sign(exp(-1/m), s)
        w, a, _ = sign(exp(-L**-2/m), s)
        assert .95 < m*b/v < 1.05 and m*a/w < .01
        assert m*(b+a)/(v+w) < .012
        print("m, m b_j massive, m b_j with hidden sign", m,
              f"{m*b/v:.6f}", f"{m*(b+a)/(v+w):.6f}")
    for L in [256, 1024, 4096]:
        m = L//8
        s = round(.5*m*log(L))
        # One massless mode (unit oscillator in each excitation number).
        def heat(j):
            return -log(-expm1(-j*2*pi/(L*m)))
        price = 2*m*(heat(2*s-2)-heat(2*s))/heat(2*s)
        assert price > 0
        print("L, massless one-mode upper on m b_j", L, f"{price:.6f}")


if __name__ == '__main__':
    check_circle()
    check_drift()
    check_haar()
    check_scales()

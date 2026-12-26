"""OC207 author-side checks. Standard library only. No Wilson trajectory data."""

from fractions import Fraction as Q
from math import exp, log, sqrt, ceil
from itertools import product


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def power(a, n):
    if n == 1:
        return a
    h = power(a, n // 2)
    return multiply(multiply(h, h), a) if n % 2 else multiply(h, h)


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def mean(p, f):
    return sum(float(w) * f(x, y) for (x, y), w in p.items())


def pipeline(beta_steps):
    # A positive convolution on three spins with known Perron root one.
    states = list(product(range(2), repeat=3))

    def step(x, y):
        z = tuple(i ^ j for i, j in zip(x, y))
        # Uniform reset, identity and a correlated flip of bits 1 and 3.
        return Q(1, 32) + Q(1, 2) * (not any(z)) + Q(1, 4) * (z == (1, 0, 1))

    t = [[step(x, y) for y in states] for x in states]
    k = power(t, beta_steps // 2)
    z = trace(power(t, beta_steps))
    zb = trace(power(t, beta_steps - 2))
    p = {(x, y): k[i][j] ** 2 / z
         for i, x in enumerate(states) for j, y in enumerate(states)}
    marginal = {x: sum(p[x, y] for y in states) for x in states}
    h = {(x, y): marginal[x] * marginal[y] for x, y in p}
    assert sum(p.values()) == sum(h.values()) == 1
    assert all(marginal[x] == Q(1, 8) for x in states)
    ss = {}
    loss = {}
    chi = {0: {}, 1: {}}
    for x, y in p:
        ss[x, y] = Q(0)
        loss[x, y] = 0.
        chi[0][x, y] = chi[1][x, y] = Q(0)
        likelihood = Q(1)
        for i in range(3):
            cells = [w for w in states if w[:i] == x[:i]]
            a = sum(p[w, y] for w in cells if w[i]) / sum(p[w, y] for w in cells)
            b = sum(marginal[w] for w in cells if w[i]) / sum(marginal[w] for w in cells)
            likelihood *= a / b if x[i] else (1 - a) / (1 - b)
            ss[x, y] += (a - b) ** 2
            loss[x, y] += (sqrt(a) - sqrt(b)) ** 2 + (sqrt(1-a) - sqrt(1-b)) ** 2
            chi[0][x, y] += (a - b) ** 2 / (b * (1-b))
            chi[1][x, y] += (a - b) ** 2 / (a * (1-a))
        assert likelihood == p[x, y] / h[x, y]
        assert float(ss[x, y]) <= loss[x, y] + 1e-14
    g = log(z)
    affinity = sum(sqrt(p[key] * h[key]) for key in p)
    # Here sqrt(z) A = 1 exactly by the uniform Perron vector.
    assert sum(map(sum, k)) / len(states) == 1
    assert abs(affinity * sqrt(z) - 1) < 1e-13
    info = mean(p, lambda x, y: log(p[x, y] / h[x, y]))
    assert 2 * mean(p, lambda x, y: float(ss[x, y])) <= info
    assert info <= g + beta_steps / 2 * log(zb / z)
    assert mean(p, lambda x, y: (p[x, y] / h[x, y]) ** (2 / beta_steps)) <= (
        float(zb) / float(z) ** (1-2 / beta_steps))
    for idx, (w, other) in enumerate(((p, h), (h, p))):
        f = -log(mean(w, lambda x, y: exp(-ss[x, y])))
        assert f <= 6 * g
        assert mean(w, lambda x, y: sqrt(other[x, y] / w[x, y])
                    * exp(float(ss[x, y]) / 2)) <= 1 + 1e-13
        assert mean(w, lambda x, y: float(w[x, y] / other[x, y])
                    * exp(-chi[idx][x, y])) <= 1 + 1e-13
        # A mistaken reset of the earlier X prefix destroys some dependence.
        dropped = {x: sum(p[t0, x] for t0 in states if t0[2]) / marginal[x]
                   for x in states}
        assert mean(w, lambda x, y: float(ss[x, y])) > 0
        if beta_steps == 4 and idx == 0:
            b3 = sum(q * (dropped[y] - Q(1, 2)) ** 2 for y, q in marginal.items())
            all_bits = sum(sum(q * (sum(p[t0, y] for t0 in states if t0[i])
                                      / q - Q(1, 2)) ** 2 for y, q in marginal.items())
                           for i in range(3))
            assert b3 > 0
            assert sum(p[key] * ss[key] for key in p) > all_bits


def bit_controls():
    # Correct microscopic order via exact rational determinants.
    for p, r in [(Q(1, 2), Q(1, 3)), (Q(1, 10**10), Q(1, 100))]:
        def covariance(x):
            a = (1-p+p*x)**2
            b = p*(1-p)*(1-x)**2
            d = (p+(1-p)*x)**2
            assert a+2*b+d == 1+x*x
            return (a*d-b*b)/(1+x*x)**2
        marg = (p+r*r*(1-p))/(1+r*r)
        ordinary = covariance(r)**2 / (marg*(1-marg))
        if p == Q(1, 2):
            assert ordinary == r*r/(1+r*r)**2
        else:
            assert ordinary > 9000 * covariance(r*r)
    # Independent sites with positive constant energy or cubic mode counting.
    for t in (8, 16):
        n = 16 * t**3
        def forecast(x):
            return x/(1+x)**2
        massive = forecast(exp(-t))
        zero_edge = sum(forecast(exp(-t*(i/n)**(1/3))) for i in range(1, n+1))/n
        assert exp(-t)/4 < massive < exp(-t)
        assert 1 < zero_edge*t**3 < 6


def selector():
    # Enumerate a small transfer directly. Test the mixed-pair bound in (5).
    h, k, n, d = 1, 1, 1, 2
    states = list(product(range(2), repeat=2*n*h+k))
    plus, minus = [sqrt(3)/2, .5], [.5, sqrt(3)/2]
    rho = (1-sqrt(3)/2)/(1+sqrt(3)/2)
    def cell(i, j):
        return (plus[i]*plus[j]+minus[i]*minus[j])/(1+sqrt(3)/2)
    def step(x, y):
        a, f, b = x
        c, g, e = y
        return (exp(-k/(2*d))*plus[f]*plus[g]*cell(a,c)/2
                + minus[f]*minus[g]*cell(b,e)/2)
    t = [[step(x,y) for y in states] for x in states]
    for mat in (t, power(t,d)):
        for i, row in enumerate(mat):
            for j, val in enumerate(row):
                assert val > 0
                assert all(row[j ^ (1<<a)] <= sqrt(3)*val + 1e-14 for a in range(3))
    dmass = (1+rho**(2*d))**n
    mixed = trace(power(t, 2*d)) - dmass*(1+exp(-k))
    assert 0 < mixed < 4**d
    # Stress the asymptotic separation by independent scalar estimates.
    n = 10**6
    h, k = ceil(5*log(n)/log(2/sqrt(3))), ceil(log(n)**2)
    size = 2*n*h+k
    d = ceil(log(size))
    delta = (sqrt(3)/2)**h
    rho = (1-delta)/(1+delta)
    log_mass = n * log(1+rho**(2*d))
    assert log_mass - 2*d*log(2) > n*0.69
    assert log_mass > d*log(4) + 2*k + log(size)
    assert size * ((exp(1)/3)**k + n*delta + exp(-k)) < k


if __name__ == "__main__":
    for b in (4, 6, 10, 20):
        pipeline(b)
    bit_controls()
    selector()
    print("OC207: both laws, near-period moment, lost prefix, bit limits and selector passed")

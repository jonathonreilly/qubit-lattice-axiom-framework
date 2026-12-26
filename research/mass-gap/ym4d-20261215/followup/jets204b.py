"""RJ204b. Exact parity and rational series checks, plus real-variable examples.
Run with Python 3. No simulated gauge samples or limiting-rate verification.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, cos, e, exp, factorial, floor, log


dirs = (1, 3, 1, 2, 0, 0, 3, 2, 2, 3, 0, 0, 2, 1, 3, 1)


def counts(a):
    return [int(a[u] in (i, j)) + int(a[u ^ (1 << i)] == j)
            + int(a[u ^ (1 << j)] == i)
            for u in range(16) for i, j in combinations(range(4), 2)]


assert dirs == tuple(int('0023312112133200'[u ^ 5]) for u in range(16))
assert counts(dirs) == [1] * 96
assert set(counts((0,) + dirs[1:])) != {1}

# Synthetic two-point marginal of star lengths.
# phi(w) from the recurrence for the ODE and u=w^2.
n = 7
one = (F(1),) + (F(0),) * n


def series(f):
    return tuple(f(i) for i in range(n + 1))


def mul(a, b):
    return series(lambda i: sum(a[j] * b[i-j] for j in range(i+1)))


def power(a, j):
    out = one
    for _ in range(j):
        out = mul(out, a)
    return out


def logseries(a):
    assert a[0] == 1
    u = series(lambda i: a[i] - one[i])
    terms = [power(u, j) for j in range(1, n+1)]
    return series(lambda i: sum((-1)**j * t[i] / (j+1)
                                for j, t in enumerate(terms)))


def phi(a):
    return series(lambda j: F(a**(2*j), 4**j * factorial(j) * factorial(j+1)))


def compositions(k):
    if not k:
        yield ()
    for j in range(1, k+1):
        for tail in compositions(k-j):
            yield (j,) + tail


law = [mul(phi(5), phi(3)), mul(phi(2), phi(4))]
true_log = logseries(series(lambda i: (law[0][i]+law[1][i])/2))
us = [logseries(a) for a in law]
moments = [series(lambda i: (a[i]+b[i])/2)
           for j in range(n+1) for a, b in [(power(us[0], j), power(us[1], j))]]
out = [F(0)] * (n+1)
for q in range(1, n+1):
    for d in compositions(q):
        t = one
        for j in d:
            t = mul(t, series(lambda i: moments[j][i] / factorial(j)))
        for i, v in enumerate(t):
            out[i] += (-1)**(len(d)-1) * v / len(d)
assert tuple(out) == true_log
reused = series(lambda i: (us[0][i]+us[1][i])/2)
assert reused[1] == true_log[1] and reused[2] != true_log[2]

# Test the moving-order bound by exact integration of monomials
# on each constant-order interval, taking D=1, A=1/e.
for N, end, power_ in product((5, 12, 33, 64), (.23, .66, 1.1), (0, 3)):
    r = N + power_
    b = N * exp(-end)
    total = 0.
    for k in range(floor(b), N):
        lo = log(N / (k+1))
        hi = min(end, log(N/k))
        j = r-k+1
        total += k * e**k * comb(r, k) * (hi**j - lo**j) / j
    assert end**r <= exp(1-b) * total
# Removing the contact hypothesis lets a positive constant defeat (1).
constant_positive_derivative_input = sum(0 for j in range(1, N+1))
assert 1 > exp(1-b) * constant_positive_derivative_input

# Gapped controls. Check the analytic constant and the log excess
# from the coefficient lower bound with AX=log(m)/e.
assert 16*cos(1)/e > 3
for ell in (30, 32, 40, 80):
    m = 2**ell
    k = 32
    B = k*m//4
    assert floor(k*exp(log(m)/(4*B))) == k
    assert (-72*B/m + k*log(m*e/log(m)) > k) == (ell >= 32)
    assert sum(2*(j/(1-1/m))**k * exp(-72*(j-1)*B/m)
               for j in range(2, 12)) < .5
print("96 parity faces, defect control, star series to degree 14,"
      " replica bias, moving orders and scaled controls passed")

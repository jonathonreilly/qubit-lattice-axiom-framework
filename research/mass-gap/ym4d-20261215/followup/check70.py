"""Round 70 finite controls. Run with the lane numeric lock and one thread."""

from fractions import Fraction as F
from itertools import product
from math import cos, exp, fsum, log, pi, sin, sinh, sqrt
import os
import resource
import sys


def watch():
    factor = 1 if sys.platform == "darwin" else 1024
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * factor
    assert peak < 2_000_000_000
    return peak


def close(x, y, tol=2e-11):
    assert abs(x - y) <= tol * max(1.0, abs(x), abs(y)), (x, y)


def eigen(n, beta):
    term = 1.0
    for i in range(1, n + 1):
        term *= beta / (2 * (i + 1))
    total = term
    for j in range(1, 160):
        term *= beta**2 / (4 * j * (n + j + 1))
        total += term
    return total


def radial(t, coeff):
    # U_n(cos theta) are the zonal harmonics on the unit three-sphere.
    last, this, value = 0.0, 1.0, 0.0
    for c in coeff:
        value += c * this
        last, this = this, 2 * t * this - last
    return value


def times_coordinate(coeff):
    answer = [0.0] * (len(coeff) + 1)
    for n, c in enumerate(coeff):
        answer[n + 1] += c / 2
        if n:
            answer[n - 1] += c / 2
    return answer


def crossing():
    # Direct Haar integration over one link against exp(beta x.y).
    # Integrate the remaining S^2 independently of the harmonic series.
    beta = 2.625
    w = [1, 0.07, -0.05, 0.018, 0.013]
    cw = [eigen(n, beta) * c for n, c in enumerate(w)]
    rhs = times_coordinate(times_coordinate(cw))
    numerator = [c / eigen(n, beta) for n, c in enumerate(rhs)]
    grid = [(cos(pi * i / 96), 2 * sin(pi * i / 96)**2 / 96)
            for i in range(1, 96)]

    def integrate(x, coeff):
        def angular(y):
            a = beta * sqrt((1 - x*x) * (1 - y*y))
            return exp(beta * x * y) * (sinh(a) / a if a else 1)
        return fsum(weight * angular(y) * radial(y, coeff) for y, weight in grid)

    losses = []
    for x in (-1, -0.61, -0.17, 0.0, 0.34, 0.88, 1):
        den = integrate(x, w)
        close(den, radial(x, cw))
        close(integrate(x, numerator) / den, x*x)
        losses.append(abs(integrate(x, times_coordinate(times_coordinate(w))) / den - x*x))
    assert max(losses) > 0.25
    print("PH70  S^3 conditional inverse vs Haar quadrature, 7 positions, wrong inverse rejected")
    count = 0
    for z, beta in ((0.075, 0.5), (1.125, 2.625), (4.5, 8.0), (16.5, 33.0)):
        ratio = exp(beta-z) * eigen(0, z) / eigen(0, beta)
        direct = [fsum(wt * exp(k*(x-1)) for x, wt in grid) for k in (z, beta)]
        close(ratio, direct[0] / direct[1])
        for n in range(1, 48):
            assert exp(beta-z) * eigen(n, z) / eigen(n, beta) < ratio
            count += 1
    print(f"XC70  constant-mode ratio vs quadrature, {count} strict higher-mode comparisons")


def powers():
    a, R, b, t = F(5, 4), F(5, 6), -F(1, 2), F(4, 15)
    # Entries are powers of m at the lower coupling endpoint.
    plane = [b + F(3, 2) + R - 2*a, 2*b + 1 + R - a,
             b + F(1, 2), b + F(1, 2) + R - a, b + 2 + R - 2*a,
             2 - 2*a, 2+b-a + max(a-2*R, -a/3, -t, R-a, t-a),
             2+t-2*a, F(1, 2) + 3*t/2 - 3*a/4]
    assert max(plane) == 0 and plane[2] == 0
    assert plane[-3:] == [F(-1, 60), F(-7, 30), F(-3, 80)]
    assert F(1, 2) + F(1, 2) - 3*a/4 == F(1, 16)  # old inner cutoff
    assert 2+R-2*a == F(1, 3)  # unreversed gradient
    for a in (F(5, 4), F(151, 100)):
        b = F(3, 4)-a
        d, l = F(1, 2), F(1, 5)
        exterior = max(a-2*R, -a/3, -d, R-a)
        diffuse = [2+2*R-3*a, F(5, 2)-2*a, 2+3*R-4*a,
                   2-2*a, 3+2*R-4*a, 2+R-3*a]
        costs = [-3*d/2, d/2-a, -2+2*d, -a, -F(5, 4)+3*d/2, d-1,
                 b, 3*d/2-a, d-a, exterior-l/2, exterior-F(1, 4),
                 3*l/2+exterior-a, exterior-l, l+exterior-a, R-2+3*l]
        assert max(diffuse) <= 0 and max(costs) + 3-2*a <= 0
        assert R > a/2 and R <= 2*a/3
    assert 3*F(2, 5)-F(4, 3) == -F(2, 15)
    assert 2*F(2, 5)-1 == -F(1, 5)
    print("PL70  plane slack 1/60 and 3/80, old cutoff loss 1/16, unreversed loss 1/3")
    print("RT70  diffuse endpoint powers nonpositive, zero powers need logarithmic slack")


def circle():
    # A symmetric positive two-state kernel with unequal diagonal and a movable row.
    # Compare block posteriors by enumeration and by one-time information.
    d, block = 8, 3
    states = (0, 1)
    edges = list(product(states, repeat=2))
    T = {(0, 0): 19, (0, 1): 2, (1, 0): 2, (1, 1): 17}
    G = {(0, 0): 1, (0, 1): -3, (1, 0): 4, (1, 1): -2}
    P = [{(x, y): int(x == y) for x, y in edges}]
    for _ in range(4*d):
        P.append({(x, y): sum(T[x, u]*P[-1][u, y] for u in states) for x, y in edges})
    Z = sum(P[-1][x, x] for x in states)

    def score(h, x, y):
        return F(sum(T[x, u]*G[x, u]*P[h-1][u, y] for u in states), P[h][x, y])

    def pair(h, x, y):
        return F(P[h][x, y] * P[4*d-h][y, x], Z)

    def first(h, x, y, u):
        return F(T[x, u]*P[h-1][u, y], P[h][x, y])

    mf, mi = {}, {}
    for h in range(2, 4*d):
        mf[h] = sum(pair(h, x, y) * score(h, x, y)**2 for x, y in edges)
        mi[h] = fsum(float(pair(h, x, y) * first(h, x, y, u)) *
                     log(first(h, x, y, u) / first(4*d, x, x, u))
                     for x, y in edges for u in states)
    for h in range(2, 4*d-1):
        assert mf[h] >= mf[h+1] and mi[h] + 1e-14 >= mi[h+1]
        cross = sum(pair(h, x, y)*score(h, x, y)*score(4*d-h, x, y)
                    for x, y in edges)
        assert cross == mf[2*d]
    for h, k in ((d, 2*d), (d-2, 2*d-2), (2*d, 3*d)):
        initial, terminal, kl, mass = F(0), F(0), 0.0, F(0)
        for x, y, z in product(states, repeat=3):
            pins = F(P[h][x, y]*P[k-h][y, z]*P[4*d-k][z, x], Z)
            initial += pins * (score(h, x, y)-score(k, x, z))**2
            for path in product(states, repeat=block):
                v, wt = x, 1
                for u in path:
                    wt *= T[v, u]
                    v = u

                def law(j, end, offset):
                    step = sum(T[v, a] * exp(offset*G[v, a]) * P[j-block-1][a, end]
                               for a in states)
                    return wt * step * exp(offset*G[v, path[-2]]) / P[j][x, end]

                def ll(t):
                    return log(law(h, y, t) / law(k, z, t))

                prob = pins * F(wt*P[h-block][v, y], P[h][x, y])
                mass += prob
                kl += float(prob)*ll(0)
                grad = score(h-block, v, y)-score(k-block, v, z)
                close((ll(1e-5)-ll(-1e-5))/2e-5, float(grad), 4e-9)
                terminal += prob * grad**2
        assert mass == 1 and initial == mf[h]-mf[k]
        assert terminal == mf[h-block]-mf[k-block]
        assert terminal != mf[h-block]-mf[k]  # deliberately unshifted far pin
        close(kl, sum(mi[h-i]-mi[k-i] for i in range(block)))
    for m in (mf, mi):
        n = d//2
        u = [m[d-i]-m[2*d-i] for i in range(n+1)]
        v = [m[2*d-i]-m[3*d-i] for i in range(n+1)]
        assert all(a+b >= u[0] for a, b in zip(u, v))
        tv = sum(abs(w[i+1]-w[i]) for i in range(n) for w in (u, v))
        assert tv <= 2*(m[d-n]-m[3*d])
    print("MV70  exact two-state scores and variation, block KL and derivative, wrong pin rejected")


def field():
    # Spherical integral of the Fourier p2^2 multiplier after radial integration.
    # Compare to a real-space second derivative at displacement along axis 1.
    for a in (4, 8, 12, 64):
        shift = 0.5
        n = 2048
        def integrand(i):
            u = -1 + 2*i/n
            return (1-u*u) * (24/(a-1j*shift*u)**5).real
        value = fsum((4 if i % 2 else 2)*integrand(i) for i in range(1, n))
        value *= (2/n)/(3*8*pi*pi)
        spatial = 4*a/(pi*pi*(a*a+shift*shift)**3)
        close(value/spatial, 1)
        assert spatial > 0
    # One fixed spatial frequency. Tangential vs normal ultraviolet cutoff.
    def spectrum(n, normal):
        return fsum((p*p if normal else 1)/(p*p+2) for p in range(-n, n+1))
    assert spectrum(2048, False) - spectrum(1024, False) < 0.001
    assert spectrum(2048, True) - spectrum(1024, True) > 2047
    print("RT70  Fourier integral vs Poisson derivative at 4 lags")
    print("MF70  normal-frequency tail converges for tangential component, control diverges")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[var] == "1"
    for test in (crossing, powers, circle, field):
        watch()
        test()
    print("Finite controls only. No sampling or check of uniform limits.")
    print(f"Nice {os.getpriority(os.PRIO_PROCESS, 0)}, peak {watch()} bytes", file=sys.stderr)

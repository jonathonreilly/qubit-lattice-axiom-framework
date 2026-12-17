"""ND54 finite algebra and scale checks. No Monte Carlo or Wilson data."""
from fractions import Fraction as Q
from math import asinh, cos, cosh, exp, fsum, pi, sin, sqrt


def divergence_test():
    # Gaussian spatial density exp(-sum_i (x_i - s*x_{i-1})^2/2).
    # Raw divergence uses the gradient of this density. Compare to a
    # prescribed mixed first and second chaos in independent innovations.
    s = Q(3, 5)
    x = [Q(2, 7), Q(-4, 5), Q(11, 8), Q(3, 2), Q(-1, 2)]
    a = [Q(1), Q(-1), Q(2), Q(0), Q(1, 3)]
    c = [Q(1, 4), Q(2), Q(0), Q(3, 8), Q(-1)]
    z = [t - s * prev for t, prev in zip(x, [0] + x)]
    target = sum(u * t + v * (t * t - 1) for t, u, v in zip(z, a, c))

    def adjoint(sign):
        b = [Q(0)]
        for t, u, v in zip(z, a, c):
            b.append(u + v * t + sign * s * b[-1])
        score = [t - s * nxt for t, nxt in zip(z, z[1:] + [0])]
        return sum(u * w - v for u, w, v in zip(score, b[1:], c))

    assert adjoint(1) == target
    assert adjoint(0) != target and adjoint(-1) != target
    print("exact mixed source", target, "omitting correction", adjoint(0),
          "reversing sign", adjoint(-1))


def normalizer(b):
    # Integrate the power series termwise using sphere-coordinate moments.
    term = total = 1.0
    for k in range(1, 1000):
        term *= (b * b / 4) / (k * (k + 1))
        total += term
        if term < 1e-17 * total:
            return total
    raise ArithmeticError("series did not settle")


def belt(b, n):
    # Lipschitz test clip(b*x1,-1,1). Split at the two corners.
    # Haar polar quadrature for normalization. In the belt use t=b*x1.
    theta = [pi * (k + 0.5) / n for k in range(n)]
    z = 2 * fsum(sin(q)**2 * exp(b * cos(q)) for q in theta) / n
    assert abs(z / normalizer(b) - 1) < 3e-12
    t = [(k + 0.5) / n for k in range(n)]
    w = [4 * sqrt(1 - (v / b)**2) * cosh(v) / (pi * n * b) for v in t]
    var = 1 - fsum(p * (1 - v*v) for v, p in zip(t, w)) / z
    energy = fsum(p * (b*b - v*v) for v, p in zip(t, w)) / z
    dual = fsum(p * cosh(v)**2 for v, p in zip(t, w)) / z
    return var / energy * b / z, var**2 / dual / (b * z)


def min_precision(m, s):
    # Positive leading pivots test for (I-sJ)^T(I-sJ) - t I.
    lo, hi = 0.0, 1.0
    for _ in range(65):
        t = (lo + hi) / 2
        d = 1 + s*s - t
        for i in range(1, m):
            if d <= 0:
                break
            d = (1 + (s*s if i + 1 < m else 0)) - t - s*s / d
        if d > 0:
            lo = t
        else:
            hi = t
    return (lo + hi) / 2


def check():
    divergence_test()
    print("B, Poincare witness /(Z/B), weighted price witness /(B Z), grid change")
    for b in (6, 20, 60, 160):
        coarse, fine = belt(b, 1024), belt(b, 4096)
        err = max(abs(x-y) for x, y in zip(coarse, fine))
        assert err < 2e-6
        print(b, *(format(v, ".7g") for v in (*fine, err)))
    print("m, s, squared amplification of flat input /m, inverse precision /m, edge")
    for m in (16, 64, 256, 1024):
        for s in (1 - 1 / sqrt(m), 1.0):
            p = min_precision(m, s)
            if s == 1:
                assert abs(p / (4 * sin(pi/(4*m+2))**2) - 1) < 2e-9
            # Separate forward recursion and covariance singular value test.
            z = accum = 0.0
            for _ in range(m):
                z = 1 + s*z
                accum += z*z
            ratio = accum / m
            assert ratio <= (1 + 2e-9) / p
            edge = m * asinh(p / 2)
            print(m, *(format(v, ".8g") for v in (s, ratio/m, 1/(m*p), edge)))
    print("fixed wait, ratio with hidden overlap, ratio without")
    for w in (0, 20, 60):
        e2 = 2.0**-44
        ratio = (exp(-w-1)+e2)/(exp(-w)+e2)
        print(w, format(ratio, ".9g"), format(exp(-1), ".9g"))


if __name__ == "__main__":
    check()

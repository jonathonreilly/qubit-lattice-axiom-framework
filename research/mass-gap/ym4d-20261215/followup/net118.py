"""NR118 finite algebra checks. Python 3, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, log1p, sqrt


def off_diagonal():
    # Two independent signs, in orthogonal coordinates rotated by 45 degrees.
    # Use vectors multiplied by sqrt(2), so the dot product has a factor 1/2.
    e = dropped = 0
    for x, y in product((-1, 1), repeat=2):
        a, b = (x, x), (y, -y)
        terms = [F(i*j, 2) for i, j in zip(a, b)]
        e += sum(terms)**2 / 4
        dropped += sum(t*t for t in terms) / 4
    assert e == 0 and dropped == F(1, 2)


def conditional_covariance():
    # A correlated binary prior, exact one-coordinate posterior forecasts.
    law = [(a, c, F(1 + int(a == c) + int(a == 1), 9))
           for a, c in product((-1, 1), repeat=2)]
    norm = sum(w for _, _, w in law)
    law = [(a, c, w/norm) for a, c, w in law]
    signal = {(a, c): (a, a+c, a*c) for a, c, w in law}
    n = range(3)
    mean = [sum(w*signal[a, c][i] for a, c, w in law) for i in n]

    def outer(a, b):
        return [[a[i]*b[j] for j in n] for i in n]

    def cov(l):
        return [[sum(p*outer(v, v)[i][j] for p, v in l) for j in n] for i in n]

    def forecasts(j):
        for t in (-1, 1):
            sub = [(a, c, w) for a, c, w in law if (a, c)[j] == t]
            p = sum(w for a, c, w in sub)
            yield p, [sum(w*signal[a, c][i] for a, c, w in sub)/p - mean[i] for i in n]

    lx, ly = list(forecasts(0)), list(forecasts(1))
    bx, by = cov(lx), cov(ly)
    sigma = cov([(w, [signal[a, c][i]-mean[i] for i in n]) for a, c, w in law])
    for indices in ((0, 1), (0, 2), (1,), (0, 1, 2)):
        k = sum(p*q*sum(x[i]*y[i] for i in indices)**2 for (p, x), (q, y) in product(lx, ly))
        full = sum(bx[i][j]*by[j][i] for i in indices for j in indices)
        compressed = sum(sigma[i][j]**2 for i in indices for j in indices)
        assert k == full <= compressed <= sum(sigma[i][j]**2 for i in indices for j in n)
    assert full != sum(bx[i][i]*by[i][i] for i in n)


def shifted_gaussian():
    # Test (8) restoring both relative entropies and the true noise shift.
    for h, eps in product((0.125, 1., 128.), (0.02, 0.3, 0.49)):
        terms = []
        for sign in (-1, 1):
            scale = 1 + sign*eps
            ratio = (h + scale**2)/(h+1)
            kl = (ratio - 1 - log(ratio))/2
            terms.append(log1p(h/scale**2)/2 + kl)
        rhs = (eps**2-log1p(-eps**2)+log1p(h)-sum(terms))/2
        expected = h*eps**2/(2*(1+h))
        assert abs(rhs-expected) < 1e-13
        assert abs(rhs+log1p(-eps**2)/2-expected) > 1e-5


def sparse_tilt():
    # Centered rare Bernoulli forecasts. Untilting loses an unbounded factor.
    values = []
    for j in (4, 8, 12, 16):
        p, k = exp(-j), 2*j
        g = sum(q*log((1-p)*exp(-k*x*p) + p*exp(k*x*(1-p)))
                for q, x in ((p, 1-p), (1-p, -p)))
        assert g >= p*(k*(1-p)**2-j)
        values.append(g/(k*p*(1-p))**2)
    assert all(x < y for x, y in zip(values, values[1:]))


if __name__ == "__main__":
    off_diagonal()
    conditional_covariance()
    shifted_gaussian()
    sparse_tilt()
    print("NR118 covariance, projected products, entropy shifts and rare tilts pass")

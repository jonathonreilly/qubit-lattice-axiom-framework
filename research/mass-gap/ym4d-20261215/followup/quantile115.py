"""Finite tests for QT115. Python 3, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt


def reset(n, prob):
    # Under independent uniform endpoints, Hamming type has binomial weight.
    from math import comb
    p = [F(comb(n, j), 2**n) for j in range(n+1)]
    f = [F(3, 2)**j * F(1, 2)**(n-j) for j in range(n+1)]
    r = [1-prob+prob*x for x in f]
    assert sum(w*x for w, x in zip(p, r)) == 1
    c = .75*log(1.5)+.25*log(.5)
    q = float(prob)
    info = sum(float(w*x)*log(float(x)) for w, x in zip(p, r))
    cap = sum(float(w*x)*min(2, max(0, log(float(x)))) for w, x in zip(p, r))
    assert info >= q*n*c+q*log(q)+(1-q)*log(1-q)-1e-10
    assert cap <= 3*q
    return info, cap


def martingale():
    # In a persistent random environment, three previous signs update the next law.
    terms = []
    for x in (-1, 1):
        for w in product((-1, 1), repeat=4):
            J, p, z = F(0), F(1), F(1)
            for u in w:
                a = F(2+x, 4)
                b = (p*a+z*(1-a))/(p+z)
                J += (a-b)**2
                p *= a if u == 1 else 1-a
                z *= 1-a if u == 1 else a
            terms.append((p/2, J, 2*p/(p+z)))
    assert sum(w for w, _, _ in terms) == 1
    assert sum(w/r for w, _, r in terms) == 1
    h = sum(float(w)*exp(float(j)/2)/sqrt(float(r)) for w, j, r in terms)
    assert h < 1
    assert sum(w*(1-j) for w, j, _ in terms) < 1
    # Omitting the likelihood ratio makes the claimed exponential bound false.
    assert sum(float(w)*exp(float(j)/2) for w, j, _ in terms) > 1


if __name__ == "__main__":
    martingale()
    raw, cap = reset(384, F(1, 16))
    assert raw > 2 > cap
    print("martingale and common reset pass; raw %.6f, capped %.6f" % (raw, cap))

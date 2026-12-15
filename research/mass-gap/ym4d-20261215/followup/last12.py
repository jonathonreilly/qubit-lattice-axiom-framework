"""Finite diagnostics for last12.md, standard library only."""
from fractions import Fraction as F
from math import acosh, cosh, exp, sqrt


def chebyshev(d, x):
    a, b = 1, x
    for _ in range(d):
        a, b = b, 2*x*b - a
    return a


def check():
    # Exact last crossing with a growing dictionary on two excited levels.
    q = F(1, 2)
    levels = (F(4, 5), F(9, 10))
    a = lambda s: max(r**s for r in levels[:1 if s < 5 else 2])
    assert a(3) >= q > a(4) and a(5) >= q
    assert max(s for s in range(1, 20) if a(s) >= q) == 6
    assert levels[-1]**7 < q
    # Without shifts a mixed vector can meet the later scalar test
    # while violating the tail bound. With shifts its slow level is exposed.
    t, q, delta = 10000, .25, .5
    d = int(delta*t/2)
    b = q**(1/(t+d))
    slow = .8**(1/t)
    mass = q/(slow**t)
    assert mass*slow**t >= q-1e-14 and mass*slow**(t+1) < q
    tail = 8*q/delta*exp(-2*d*sqrt(delta/(t+d)))
    assert mass > tail
    for j in range(101):
        assert abs(chebyshev(d, 2*j/100-1)) <= 1+1e-9
    for j in range(26):
        u = (.75+j/100)**(1/t)
        x = 2*u/b-1
        p = chebyshev(d, x)
        assert abs(p/cosh(d*acosh(x))-1) < 1e-8
        assert p >= exp(d*sqrt(delta/(t+d)))/2
        assert u**(t+d)-q >= delta/2
    p = chebyshev(d, 2*slow/b-1)
    assert mass*(slow**(t+d)-q)*p*p > (1-mass)*q
    print("last crossing, filter bounds and missing-shift control passed")


if __name__ == "__main__":
    check()

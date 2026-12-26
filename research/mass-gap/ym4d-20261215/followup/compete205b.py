"""Exact small tests of the two competing phases and the local expansion."""
from fractions import Fraction as F
from math import factorial
from itertools import product


def quotient(num, den, n):
    c = []
    for k in range(n + 1):
        c.append((num[k] - sum(den[i] * c[k-i] for i in range(1, k+1))) / den[0])
    return c


def mixed(j, p, order, flip=False):
    # Both jumps on one common sign. p is the probability of the + phase.
    q = [1-p, p]
    moments = [sum(q[i] * ((2*i-1)*j)**k for i in range(2))
               for k in range(order+2)]
    den = [moments[k]/factorial(k) for k in range(order+1)]
    num = [moments[k+1]/factorial(k) for k in range(order+1)]
    if flip:  # deliberately use an independent score
        num = [moments[1]*x for x in den]
    return quotient(num, den, order)


def check_two_phase():
    # Independent recurrence from d(j*tanh(jz))/dz = j² - (j*tanh(jz))².
    n = 39
    a = [F(0)]
    for k in range(n):
        a.append((int(k == 0) - sum(a[i]*a[k-i] for i in range(k+1))) / (k+1))
    b, c = [mixed(j, F(1,2), n) for j in (1, 2)]
    for k in range(n+1):
        assert 2*b[k] - c[k] == (2 - 2**(k+1)) * a[k]
    assert mixed(2, F(1,2), n, True)[1] != c[1]
    assert 2*b[1] + c[1] != 2*b[1] - c[1]
    # At nonzero real displacement use exact rational odds for exp(2u).
    for k in range(14, 33):
        signs = set()
        for v in (F(9,10), F(19,20), F(1), F(21,20), F(11,10)):
            d = [mixed(j, v**j/(1+v**j), k)[k] for j in (1, 2)]
            x = 2*d[0] - d[1]
            if x:
                signs.add(x>0)
        # A real displacement recovers orders missed at the symmetric point.
        assert signs
        if k % 2 == 0:
            assert len(signs) == 2


def ring(t):
    # F_t(z) for a nearest-neighbor minus set gas on a circle.
    # Fictitious positive rational field and boundary fugacities.
    p, r = F(1,3), F(2,5)
    a = [F(0)]*(t+1)
    for s in product(range(2), repeat=t):
        a[sum(s)] += p**sum(s)*r**sum(s[i] != s[i-1] for i in range(t))
    return a


def check_winding():
    for t in (4,6):
        f, g = ring(t), ring(2*t)
        # The doubled cancellation through order t−1 is equivalent before logs.
        diff = [sum(f[i]*f[k-i] for i in range(k+1)) - g[k] for k in range(t+1)]
        assert not any(diff[:t])
        assert diff[t] != 0  # too many terms lifted


if __name__ == "__main__":
    check_two_phase()
    check_winding()
    print("Exact two-phase coefficients, displaced signs and ring winding checked")

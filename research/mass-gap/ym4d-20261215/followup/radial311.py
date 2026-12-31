"""RJ311. Exact normalization, bridge margin and stopped-window controls."""
from fractions import Fraction as Q
from math import factorial, isqrt


def radial():
    for ell in (0, 1, 2, 7, 19):
        def coef(k):
            return Q(1, 2**(ell + 1 + 2*k)*factorial(k)*factorial(k + ell + 1))
        for k in range(12):
            j = ell + 2*k
            previous = coef(k-1) if k else 0
            assert (j*(j+2)-ell*(ell+2))*coef(k) == previous
            # Omitting the four-dimensional radial prefactor r^{-1}.
            assert ((j+1)*(j+3)-ell*(ell+2))*coef(k) != previous


def bridge():
    H = 512
    for b in (8192, 10000, 65536, 1000000):
        # Upper bound by changing sqrt(b) to its integer ceiling.
        m = isqrt(b)
        upper = m + (m*m < b)
        assert b-H-upper >= Q(b, 2)
        for t in range(b, b + m + 1):
            L = Q(t, 2)
            assert H + L/2 <= b-upper
            assert 8*Q(1, 2**(H//64)) + 512/L < Q(1, 4)
            assert t + Q(b*b, t) == 2*b + Q((t-b)**2,t) <= 2*b+1
            assert Q(3, b-H) * 2 < 3  # radial subsolution
        # An antipodal pair needs the b^2 / t price, not half this exponent.
        assert (b-H)**2 > Q(b*b, 2)
        assert (m+1)**2 >= b


def windows():
    # Independent enumeration of discounted first exits in a walk analogue.
    # A path continuing after its first hit would overcount later windows.
    from itertools import product
    N = 9
    h = 3
    discount = Q(2, 3)
    direct = Q(0)
    wrong = Q(0)
    for steps in product((-1, 1), repeat=N):
        z = 0
        found = False
        for t, step in enumerate(steps, 1):
            z += step
            if abs(z) == h:
                amount = discount**t * (2 if z > 0 else 1) / 2**N
                if not found:
                    direct += amount
                wrong += amount
                found = True
    alive = {0: Q(1)}
    total = Q(0)
    for _ in range(N):
        nxt = {}
        for z, mass in alive.items():
            for step in (-1, 1):
                y = z + step
                v = mass * discount / 2
                if abs(y) == h:
                    total += v * (2 if y > 0 else 1)
                else:
                    nxt[y] = nxt.get(y, 0) + v
        alive = nxt
    assert total == direct < wrong


if __name__ == "__main__":
    radial()
    bridge()
    windows()
    print("RJ311 exact Bessel, bridge and disjoint exit controls passed")

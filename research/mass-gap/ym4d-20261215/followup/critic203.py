"""Exact tent and discrete curvature controls, and finite dyadic sector sums."""
from fractions import Fraction as F
from math import exp, log


def tent(t, k):
    return max(F(0), 1 - abs(t - k))


# A measure with separated sharp bends, including at a common endpoint.
atoms = [(F(23, 4), 3), (F(8), 1), (F(47, 4), 4), (F(17), 2)]


def pressure(k):
    return sum(w * max(x - k, 0) for x, w in atoms)


def curvature(k):
    return pressure(k - 1) + pressure(k + 1) - 2 * pressure(k)


for n in range(4, 19):
    assert pressure(n) == sum((k - n) * curvature(k) for k in range(n + 1, 20))
    assert curvature(n) == sum(w * tent(x, n) for x, w in atoms)

for n, b in ((4, 9), (8, 13), (12, 18)):
    for k in range(n + 1, b):
        for t in (F(a, 8) for a in range(3 * 8, 19 * 8)):
            assert tent(t, k) <= (t - n if n <= t <= b else 0)

assert set(range(5, 18)) == set(range(5, 9)) | set(range(9, 13)) | set(range(13, 18))
# No test of the center at eight remains if the two intervals just touch.
assert tent(F(33, 4), 8) > F(33, 4) - 8


def sector_cost(j, extra=0, penalty=12):
    """Finite exponential sum, ideal log ranks before integer rounding.
    Subtract one entire affine line to avoid extensive cancellation.
    """
    T = 2**j
    s = 2 * round(exp(T) / 2)
    V = s**3
    N = s.bit_length() - 1

    def line(i):
        return F(V, 2**i), F(-V, 3*4**i)

    cj, bj = line(j)
    terms = [(-cj, -bj, penalty*j*log(s))]
    for i in range(2, N+1):
        c, b = line(i)
        terms.append((c-cj, b-bj, penalty*(j-i)*log(s)))

    def value(t):
        ell = [float(c + t*b) + a for c, b, a in terms]
        shift = max(ell)
        q = [exp(x-shift) for x in ell]
        z = sum(q)
        return shift + log(z), sum(float(b)*w for (_, b, _), w in zip(terms, q))/z

    hot, _ = value(T)
    cold, slope = value(2*T + extra)
    return hot - cold + (T + extra)*slope, s


for j in (3, 4, 5):
    cost, s = sector_cost(j)
    assert abs(cost - 12*log(s)) < 1e-8
    # Equal counts at the cold tie, or reaching one step beyond, sees the jump.
    assert sector_cost(j, penalty=0)[0] > s*s
    assert sector_cost(j, extra=1)[0] > s*s
print("CR203 discrete curvature, tent coverage, touching and displaced ties passed")

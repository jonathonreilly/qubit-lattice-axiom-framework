"""Exact controls for PS222a,b. Python 3 with assertions enabled."""
from fractions import Fraction as Q
from itertools import product


def sign_law(length, z, a):
    # Latent reversible sign, observed through fresh sign noise of mean a.
    mass = {}
    for h in product((-1, 1), repeat=length):
        hp = Q(1, 2)
        for i in range(1, length):
            hp *= (1 + z * h[i] * h[i - 1]) / 2
        for x in product((-1, 1), repeat=length):
            p = hp
            for i in range(length):
                p *= (1 + a * x[i] * h[i]) / 2
            mass[x] = mass.get(x, 0) + p
    assert sum(mass.values()) == 1
    return mass


def test_predictions():
    u, w = 2, 3
    for a, z in product((Q(1), Q(1, 2)), (Q(0), Q(1, 3), Q(3, 4), Q(1))):
        mass = sign_law(w + u + 1, z, a)
        raw = Q(0)
        for k, y in product(range(w), (-1, 1)):
            py = sum(p for x, p in mass.items() if x[-1] == y)
            diff = sum((x[w-k] - x[w-k-1]) * p
                       for x, p in mass.items() if x[-1] == y)
            raw += diff * diff / py
        # The time covariance is a^2 z^l at positive l, 1 at zero,
        # so the observed spectral weights are a^2 at z and 1-a^2 at 0.
        spectral = a*a * z**(2*u) * (1-z**(2*w)) * (1-z) / (1+z)
        assert raw == a*a * spectral
        if 0 < z < 1:
            assert raw != spectral * (1 + z)  # missing denominator
            assert (raw == spectral) == (a == 1)
        else:
            assert raw == spectral == 0


def test_spatial_filter():
    # The staggered spatial mode has a nonnegative one-row spectral weight.
    # A plain three-point average on the second arm can still flip its sign.
    v = {-1: Q(1, 3), 0: Q(1, 3), 1: Q(1, 3)}
    sign = lambda i: 1 if i % 2 == 0 else -1
    plain = sum(v[i] * sign(i) for i in v)
    square = sum(v[i] * v[j] * sign(i-j) for i, j in product(v, repeat=2))
    assert plain < 0 < square and square == plain ** 2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    test_predictions()
    test_spatial_filter()
    print("exact row predictions, hidden-sign control and staggered filter verified")

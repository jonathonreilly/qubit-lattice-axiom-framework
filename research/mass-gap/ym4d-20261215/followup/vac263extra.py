"""Finite checks for VI263. Run python3 vac263extra.py, without field data."""

from fractions import Fraction as Q
from itertools import product
from math import exp, log


def conditional_components():
    # Raw conditional expectations of four different local outputs in three phases.
    for rare in (Q(1, 3), Q(1, 10000)):
        weights = [rare, (1 - rare) / 3, 2 * (1 - rare) / 3]
        laws = [
            (Q(1), Q(0), Q(0), Q(0)),
            (Q(0), Q(1, 2), Q(1, 6), Q(1, 3)),
            (Q(0), Q(1, 5), Q(2, 5), Q(2, 5)),
        ]
        mean = [sum(w * p[k] for w, p in zip(weights, laws)) for k in range(4)]
        rows = [[v - m for v, m in zip(p, mean)] for p in laws]
        delta = max(sum(abs(x) for x in row) for row in rows)
        signed = max(sum(s * x for s, x in zip(signs, row))
                     for row in rows for signs in product((-1, 1), repeat=4))
        assert signed == delta
        for f in product((-2, -1, 0, 3), repeat=4):
            lhs = sum(w * sum(x * y for x, y in zip(row, f))**2
                      for w, row in zip(weights, rows))
            rhs = 2 * delta * sum(p * y**2 for p, y in zip(mean, f))
            assert lhs <= rhs
        # A frozen sign cannot be discarded by replacing an essential sup by an average.
        assert 2 * (1 - rare) > 4 * rare * (1 - rare)
        assert rare * (1 - rare)**2 + (1 - rare) * rare**2 == rare * (1 - rare)
    print("finite conditional sign tests and frozen rare label passed")


def face_count():
    # Count plaquettes for one ordered pair of distinct axes, with two spectators.
    for L in (3, 5, 8):
        def inside(x, y):
            return 0 <= x < L and 0 <= y < L

        internal = crossing = seam = 0
        for i, j in product(range(-1, L), repeat=2):
            # Link bases on a positively oriented elementary square.
            bases = (inside(i, j), inside(i + 1, j), inside(i, j + 1))
            internal += int(all(bases))
            crossing += int(any(bases) and not all(bases))
            seam += int(inside(i, j) and not all(bases))
        assert internal == (L - 1)**2
        assert crossing == 4 * L - 1 and seam == 2 * L - 1
        assert 6 * L**2 * (crossing + seam) < 36 * L**3
    print("exterior and periodic seam face counts passed")


def penalties():
    # Variational test on a two-label mixture with a different rare weight.
    p, e = 0.01, 0.03
    for t in (0.3, 1.7, 4):
        cost = (1 - e) * log((1 - e) / p) + e * log(e / (1 - p))
        ratio = p + (1 - p) * exp(-t)
        assert log(ratio) >= -t * e - cost
        assert log(ratio) < -t * e  # omitting relative entropy is invalid
    # 64^4 cells per comparison cube and 64 cell steps per side.
    for C, t, err in ((0.7, 5, 1e-9), (3.1, 4, 1e-7)):
        bulk_loss = t * err / (1 / 64)**4
        root = exp(-(C + bulk_loss) / 64)
        assert abs(root - exp(-C / 64 - 64**3 * t * err)) < 1e-14
        assert root - exp(-t) > 0
        assert root < exp(-C / 64 - t * err)
    print("two-penalty normalization and entropy mutant passed")


def averages():
    for n in (4, 16, 64, 256):
        # Sum over ordered stride pairs, including the diagonal.
        lhs = sum(Q(n - k, (1 + k)**2) * (1 if k == 0 else 2)
                  for k in range(n)) / n**2
        assert lhs <= Q(3, n)
    assert exp(-1 / 1000)**20 > 10 / 21**2
    print("summable time lags and collapsing reset control passed")


if __name__ == "__main__":
    conditional_components()
    face_count()
    penalties()
    averages()

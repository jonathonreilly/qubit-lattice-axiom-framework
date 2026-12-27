"""Exact finite checks for BS218. Run python3 -I shares218.py."""
from fractions import Fraction as Q
from itertools import product


def inner(a, b):
    return sum(x * y for x, y in zip(a, b))


def check_shares():
    # Orthogonal rational columns supported on unequal-mass atoms.
    # Point values are rescaled so both L2 columns have unit norm.
    w = [Q(1, 10), Q(1, 10), Q(2, 5), Q(2, 5)]
    columns = [[1, -1, 1, -1], [2, 2, -Q(1, 2), -Q(1, 2)]]
    for i, f in enumerate(columns):
        for j, g in enumerate(columns):
            assert sum(a*b*c for a, b, c in zip(f, g, w)) == (i == j)
    # Evaluate all Bessel squares in Q using 1/r = z/sqrt(5).
    inv = [1, 1, 2, 2]
    features = [[a*b*c for a, b, c in zip(f, g, inv)]
                for f in columns for g in columns]
    assert sum(sum(t*x*x for t, x in zip(w, h)) for h in features)/5 == 2
    failed_raw = False
    for v in product(range(-1, 2), repeat=4):
        norm = sum(t*x*x for t, x in zip(w, v))
        weighted = [t*x for t, x in zip(w, v)]
        assert sum(inner(weighted, h)**2 for h in features)/5 <= norm
        raw = sum(inner(weighted, [a*b for a, b in zip(f, g)])**2
                  for f in columns for g in columns)
        failed_raw |= raw > norm
    assert failed_raw


def radial():
    def matrix(a, r):
        return [x*y/r if r else 0 for x in a for y in a]
    rows = [((0, 0), Q(0)), ((3, 4), Q(5)), ((-5, 12), Q(13)),
            ((7, -24), Q(25)), ((-4, -3), Q(5))]
    for (a, r), (b, t) in product(rows, repeat=2):
        u, v = matrix(a, r), matrix(b, t)
        assert sum((x-y)**2 for x, y in zip(u, v)) <= (
            2*sum((x-y)**2 for x, y in zip(a, b)) - (r-t)**2)


def sectors():
    # Reversible random walk on a cycle. Half-turn even/odd charges.
    # Fourier ratios come from squaring a lazy nearest-neighbor step,
    # then mixing it with the identity. At size six all are rational.
    half_cos = [2, 1, -1, -2, -1, 1]
    for rise in [Q(1, 2), Q(1, 10), Q(1, 1000)]:
        step = [1-rise+rise*(Q(2+x, 4))**2 for x in half_cos]
        for wait in [1, 2, 7]:
            neutral, odd = [sorted([x**wait for x in step[start::2]], reverse=True)
                            for start in (0, 1)]
            for k in [1, 2, 3]:
                assert sum(1-x for x in neutral[:k]) <= 2*sum(1-x for x in odd[:k])
            for B in [1, 3, 15]:
                assert sum(max(4*x-3, 0)**B for x in odd[1:]) <= sum(
                    x**B for x in neutral[1:])
    # A two-point exchanged bit shows why the first mode must be deleted.
    assert max(4*Q(9, 10)-3, 0) > 0


if __name__ == "__main__":
    check_shares()
    radial()
    sectors()
    print("Normalized shares, adverse raw products, radial losses and sector sums pass.")

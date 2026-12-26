"""AC204b. Exact binary comparisons on finite words."""
from fractions import Fraction
from itertools import product
from math import log2


def phase(a, b):
    return (-1)**((a & b).bit_count())


for n in range(1, 6):
    q = 1 << n
    labels = range(q)
    rows = set()
    for u, v in product(labels, repeat=2):
        common = sum(phase(a, u) * phase(a, v) for a in labels)
        sep = sum(phase(a, u) for a in labels) * sum(phase(b, v) for b in labels)
        assert common == q*(u == v) and sep == q*q*(u == v == 0)
        if u != v:
            assert sum(phase(a, u ^ v)**2 for a in labels) == q != common
        rows.add(tuple(int(u == z) for z in labels))
    assert len(rows) == q and all(sum(row) == 1 for row in rows)
    norm = 0
    for a, b in product(labels, repeat=2):
        c = sum(phase(u, v) * phase(u, a) * phase(v, b)
                for u, v in product(labels, repeat=2))
        assert abs(c) == q
        norm += Fraction(abs(c), q*q)
    assert norm == q
assert 2.40 < 1/log2(4/3) < 2.41
print("Finite binary code, replica bias and large Fourier norm controls passed")

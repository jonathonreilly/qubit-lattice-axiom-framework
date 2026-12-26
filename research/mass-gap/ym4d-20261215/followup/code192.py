"""CP192. Finite enumeration only, no Wilson measurements."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, log, prod, sinh

bits = (-1, 1)


def cmi(counts):
    """Weights indexed by (conditioning record, first record, second record)."""
    x, xy, xz = Counter(), Counter(), Counter()
    for (a, b, c), w in counts.items():
        x[a] += w
        xy[a, b] += w
        xz[a, c] += w
    total = sum(x.values())
    return fsum(float(w / total) * log(w * x[a] / (xy[a, b] * xz[a, c]))
                for (a, b, c), w in counts.items() if w)


def multiply(a, b):
    return [[sum(u*v for u, v in zip(row, col)) for col in zip(*b)]
            for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def component(axis):
    # Small 6 by 2 torus with integer edge weights for equal spins.
    # The length-two axis has both periodic bonds.
    strong = 2**16
    t, x = (2, strong) if axis == 0 else (strong, 2)
    rows = list(product(bits, repeat=2))
    full, good, short = Counter(), Counter(), Counter()
    for length in (6, 2):
        for r in product(rows, repeat=length):
            equal_t = sum(a == b for i in range(length)
                          for a, b in zip(r[i-1], r[i]))
            equal_x = 2 * sum(a == b for a, b in r)
            w = t**equal_t * x**equal_x
            if length == 2:
                short[r] = w
                continue
            key = (r[0], r[1], r[3])
            full[key] += w
            if (equal_x if axis == 0 else equal_t) == 12:
                good[key] += w
    def half(r):
        return x**int(r[0] == r[1])
    transfer = [[half(i)*half(j)*t**sum(a == b for a, b in zip(i, j))
                 for j in rows] for i in rows]
    two = multiply(transfer, transfer)
    assert trace(multiply(multiply(two, two), two)) == sum(full.values())
    assert trace(two) == sum(short.values())
    assert Q(trace(two), transfer[0][0]**2) <= 2**2 + Q(2**4, strong)
    p = 1-Q(sum(good.values()), sum(full.values()))
    assert 0 < p <= Q(2**12, strong)
    entropy = -float(p)*log(p)-float(1-p)*log(1-p)
    assert cmi(full) <= entropy+float(p)*log(len(rows))+cmi(good)+1e-14
    if axis == 0:
        q = Q(t**2-1, t**2+1)
        assert len(good) == 8
        for (i, j, k), w in good.items():
            a, b, c = i[0], j[0], k[0]
            joint = (1+q*a*b)*(1+q**2*b*c)*(1+q**3*c*a)/(8*(1+q**6))
            assert Q(w, sum(good.values())) == joint
        assert cmi(good) > 0
    else:
        assert all(a == b == c for a, b, c in good)
        assert cmi(good) == 0
        # Without the pin, these repeated records have positive information.
        assert cmi({(None, b, c): w for (_, b, c), w in good.items()}) > 0
    print(f"string axis {axis}, exact folds and cut counts, conditional information {cmi(good):.9g}")


def code():
    # A pin x and one coded bit d give every mean. Neither alone suffices.
    n = 5
    joint = {}
    by_prefix, weighted, unpinned = Counter(), Counter(), Counter()
    for x, d in product(bits, repeat=2):
        mean = Q(3*x*d, 4)
        for signs in product(bits, repeat=n):
            w = prod((1+v*mean)/2 for v in signs)/4
            joint[x, d, signs] = w
            unpinned[None, d, signs] += w
            for i in range(n):
                key = x, signs[:i]
                by_prefix[key] += w
                weighted[key] += w*signs[i]
    assert sum(joint.values()) == 1
    averaged = Counter()
    raw = Q(0)
    for (x, d, signs), w in joint.items():
        for i in range(n):
            key = x, signs[:i]
            prediction = weighted[key]/by_prefix[key]
            averaged[x, d, i] += 4*w*prediction
            raw += w*(Q(3*x*d, 4)-prediction)**2/n
    err = sum((Q(3*x*d, 4)-v)**2 for (x, d, _), v in averaged.items())/(4*n)
    assert 0 < err <= raw <= 2*cmi(joint)/n <= 2*log(2)/n
    assert cmi(unpinned) == 0
    assert Q(9, 16) > 2*log(2)/n  # Empty prefix reused at each site fails.
    print(f"code error {float(err):.9g}, bound {2*cmi(joint)/n:.9g}, deleting pin or prefix fails")


def diagonal():
    def kernel(d):
        return exp(-1)*sinh(2.0**(-d))
    points = [(i+1, i) for i in range(3)]
    coeff = (1, -2, 1)
    def test(reflect):
        return fsum(a*b*kernel(sum(abs(x-y) for x, y in zip(p, reflect(q))))
                    for p, a in zip(points, coeff) for q, b in zip(points, coeff))
    bad = test(lambda q: q[::-1])
    assert abs(bad - 2*(kernel(4)-kernel(2))) < 1e-14
    assert bad < 0 < test(lambda q: (-q[0], q[1]))
    print(f"diagonal quadratic form {bad:.9g}, axial control positive")


if __name__ == "__main__":
    component(0)
    component(1)
    code()
    diagonal()

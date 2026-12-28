"""Finite algebraic controls for WM238. Exact arithmetic, no Wilson sampler."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def geometry():
    zero = (0,) * 4
    labels = (1, -1, 2, -2, 3, -3)
    steps = {i: tuple((1 if i >= 0 else -1)*int(j == abs(i)) for j in range(4))
             for i in (0,)+labels}

    def face(base, i, j):
        return frozenset(tuple(v+s*x+t*y for v, x, y in zip(base, steps[i], steps[j]))
                         for s, t in product(range(2), repeat=2))

    incident = {face(zero, 0, a) for a in labels}
    pairs = [(a, b) for a, b in combinations(labels, 2) if a != -b]
    extra = []
    for a, b in pairs:
        axes = [0, a, b]
        cube = {face(base, i, j)
                for i, j in combinations(axes, 2)
                for base in (zero, steps[next(k for k in axes if k not in (i, j))])}
        assert len(cube & incident) == 2
        extra.extend(cube - incident)
    assert len(extra) == len(set(extra)) == 48
    assert len(set(extra) | incident) == 54

    equality = False
    for values in product((-1, 0, 1), repeat=6):
        x = dict(zip(labels, values))
        s = sum((x[a] - x[b])**2 for a, b in pairs)
        d = sum((v - F(sum(values), 6))**2 for v in values)
        assert s >= 4*d
        equality |= d > 0 and s == 4*d and s < 5*d
    assert equality


def projection():
    # Uniform reference on two points per slot. The independent tilted
    # densities are 1+b*s relative to this reference.
    biases = (F(1, 3), F(-2, 5), F(3, 4), F(1, 6))
    n = len(biases)
    rows = list(product((-1, 1), repeat=n))
    prob = [prod((1+b*s)/2 for b, s in zip(biases, x)) for x in rows]
    r = [tuple((1-b*b)/(1+b*s) for b, s in zip(biases, x)) for x in rows]
    for i in range(n):
        assert sum(row[i]-1 for row in r) == 0
    for k in range(n+1):
        estimate = []
        for row in r:
            p = [F(1)]
            for z in row:
                p = [(1-z)*u+z*v for u, v in zip(p+[F(0)], [F(0)]+p)]
            estimate.append(sum(p[:k+1]))
        # The residual must be orthogonal to every allowed reference character.
        for slots in range(n-k, n+1):
            for used in combinations(range(n), slots):
                assert sum(mu*(1-val)*prod(x[i] for i in used)
                           for mu, val, x in zip(prob, estimate, rows)) == 0
        norm = sum(mu*val**2 for mu, val in zip(prob, estimate))
        assert norm == sum(mu*val for mu, val in zip(prob, estimate))
        tail = sum(prod((1-b*b) if bit else b*b for bit, b in zip(bits, biases))
                   for bits in product((0, 1), repeat=n) if sum(bits) > k)
        assert sum(mu*(1-val)**2 for mu, val in zip(prob, estimate)) == tail
        assert norm + tail == 1
        if k == 0:
            assert sum(estimate) == 0 and norm > 0
            # Ordinary subtraction of the true mean spoils reference centering.
            assert sum(val-norm for val in estimate) != 0
    # An arbitrary exterior weight can defeat raw closeness from the mean alone.
    rare = F(1, 10**12)
    p = (F(1), F(1, 10**12))
    assert rare*p[0] + (1-rare)*p[1] < F(1, 10**10)
    assert rare*(10**6)**2*p[0] == 1


def recurrence():
    # Aliased sample frequencies in a finite field. Only tests the identity.
    prime = 101
    roots = (2, 2, 7, 46, 51, 100)
    coeffs = (1, 5, 3, 4, 9, 11)
    a = [sum(c*pow(r, j, prime) for c, r in zip(coeffs, roots)) % prime
         for j in range(64)]
    for r in roots:
        a = [(u-r*v) % prime for u, v in zip(a, [0]+a)]
    assert any(a[:len(roots)]) and not any(a[len(roots):])


if __name__ == "__main__":
    geometry()
    projection()
    recurrence()
    print("WM238: geometry, projector, rare weight and generating identity passed")


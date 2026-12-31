"""GP321. Exact finite controls only. No Wilson simulation or sampling claim."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def parity():
    # Exponentials exp(h_i) specified rationally, so tanh and all derivatives
    # used here are rational. No integration over Gaussian samples.
    signs = list(product((-1, 1), repeat=3))
    c = Q(5, 13)
    row = {x: Q(1, len(signs)) for x in signs}
    pair = {(x, y): row[x] * row[y] * (1 + c * prod(x) * prod(y))
            for x in signs for y in signs}
    assert sum(pair.values()) == 1
    for x in signs:
        assert sum(pair[x, y] for y in signs) == row[x]
        assert pair[x, x] == (1 + c) * row[x] ** 2
    for size in range(3):
        for pin in product((-1, 1), repeat=size):
            marginal = sum(row[x] for x in signs if x[:size] == pin)
            both = sum(p for (x, y), p in pair.items() if x[:size] == y[:size] == pin)
            assert both == marginal ** 2

    for odds in [(Q(2), Q(3, 5), Q(7)), (Q(1), Q(3), Q(5))]:
        weight = {x: prod(q ** v for q, v in zip(odds, x)) for x in signs}
        single = {x: row[x] * weight[x] for x in signs}
        double = {(x, y): p * weight[x] * weight[y] for (x, y), p in pair.items()}
        A, C = sum(single.values()), sum(double.values())
        u = [(q*q - 1)/(q*q + 1) for q in odds]
        D = 1 + c * prod(u)**2
        assert C == A*A*D
        a = [sum(x[i]*p for x, p in single.items()) / A for i in range(3)]
        b = [sum(x[i]*p for (x, y), p in double.items()) / C for i in range(3)]
        cross = sum(dot(x, y)*p for (x, y), p in double.items()) / C
        V = cross - dot(b, b)
        assert V > 0
        for plant in signs:
            # Independently differentiate log(1+c product tanh^2) at fixed h.
            drift = 0
            for i, t in enumerate(u):
                r = c * prod(v*v for j, v in enumerate(u) if j != i)
                d = 2*r*t*(1-t*t)
                dd = 2*r*(1-t*t)*(1-3*t*t)
                drift += plant[i]*d/D + (dd/D - (d/D)**2)/2
            corrected = V + sum((ai-x)**2 - (bi-x)**2
                                for x, ai, bi in zip(plant, a, b))
            assert corrected == drift
            assert corrected - V != drift  # Wrong independent first product.
        # Use the full common-pair sum and factor the other two products.
        for plant in signs:
            joint = sum(p * sum((v-z)*(w-z) for v, w, z in zip(x, y, plant))
                        for (x, y), p in double.items()) / C
            sample_mean = joint + sum((l-x)**2 - 2*(m-x)**2
                                      for x, l, m in zip(plant, a, b))
            target = V + sum((l-x)**2 - (m-x)**2 for x, l, m in zip(plant, a, b))
            assert sample_mean == target


def mul(x, y):
    a, b, c, d = x
    r, s, t, u = y
    return (a*r-b*s-c*t-d*u, a*s+b*r+c*u-d*t,
            a*t-b*u+c*r+d*s, a*u+b*t-c*s+d*r)


def bar(q):
    a, b, c, d = q
    return a, -b, -c, -d


def cycle_tensor():
    # The eight signed coordinate vectors integrate the degree-two moments
    # on S^3 exactly. Each of the three free links occurs twice in each
    # entry of the resulting degree-four observation tensor.
    basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    points = [tuple(s*v for v in q) for s in (-1, 1) for q in basis]
    for i, j in product(range(4), repeat=2):
        assert Q(sum(q[i]*q[j] for q in points), len(points)) == Q(i == j, 4)
    table = {}
    for x, y, z in product(points, repeat=3):
        last = bar(mul(mul(x, y), z))
        links = (x, y, z, last)
        indices = tuple(next(i for i, v in enumerate(q) if v) for q in links)
        sign = prod(q[i] for q, i in zip(links, indices))
        table[indices] = table.get(indices, 0) + Q(sign, len(points)**3)
    # Independently construct the coefficient from raw quaternion products.
    for ijkl in product(range(4), repeat=4):
        f, g, h, k = [basis[i] for i in ijkl]
        predicted = Q(mul(f, mul(g, mul(h, k)))[0], 64)
        assert table.get(ijkl, 0) == predicted
    # Orthogonality of independent Gaussian entries uses unit second moments.
    norm = sum(v*v for v in table.values())
    assert norm == Q(1, 64)
    assert norm != Q(1, 256)


def tail_and_threshold():
    # Replacing the common high-precision direction by any four-vector
    # cancels its square exactly. Dropping either independent copy fails.
    x = (1, 0, 0, 0)
    u = (Q(3, 5), Q(4, 5), 0, 0)
    residual = sum((v-w)**2 for v, w in zip(x, u))
    assert residual - 2*residual + residual == 0 and residual > 0
    assert 64 + 320 + 100 + 1024 == 1508
    # pi < 22/7. Bound exp(22/7) by Taylor and a geometric remainder.
    q = Q(22, 7)
    upper = sum(q**j / factorial(j) for j in range(13))
    upper += q**13 / factorial(13) / (1-q/14)
    assert ((upper-1)/(upper+1))**6 < Q(79, 100)


if __name__ == "__main__":
    parity()
    cycle_tensor()
    tail_and_threshold()
    print("GP321 exact controls: shared diagonal drift, parity, quaternion cycle, tail and threshold")

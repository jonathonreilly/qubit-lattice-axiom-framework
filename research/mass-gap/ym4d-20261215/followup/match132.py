"""Finite exact controls for SC132. No Wilson sampling or large-size inference."""
from fractions import Fraction as F
from itertools import product


def conditional(values, weights, labels):
    """Group conditional mean on a finite probability space."""
    total, mass = {}, {}
    for x, p, a in zip(values, weights, labels):
        total[a] = total.get(a, 0) + p * x
        mass[a] = mass.get(a, 0) + p
    return [total[a] / mass[a] for a in labels]


def martingale_and_levels():
    states = list(product(range(2), repeat=6))
    weights = [1 + sum((j + 1) * bit for j, bit in enumerate(v)) for v in states]
    weights = [F(w, sum(weights)) for w in weights]
    signal = [F(80 * v[0] + sum(v[1:]), 85) for v in states]

    def mean(values):
        return sum(p * y for p, y in zip(weights, values))

    surfaces = [conditional(signal, weights, [v[:k] for v in states])
                for k in range(5, 0, -1)]
    assert all(conditional(prev, weights, [v[:k] for v in states]) == nxt
               for k, prev, nxt in zip(range(4, 0, -1), surfaces, surfaces[1:]))
    losses = [mean([(s - t)**2 for s, t in zip(signal, layer)]) for layer in surfaces]
    assert all(x < y for x, y in zip(losses, losses[1:]))
    worst = [max(abs(s - t) for t in row) for s, row in zip(signal, zip(*surfaces))]
    assert mean([d*d for d in worst]) <= 9 * losses[-1]
    assert mean([d*d for d in worst]) > losses[-1]  # maximum costs something

    def clip(x):
        return min(F(2, 5), max(F(), x - F(1, 50))) + max(F(), x - F(1, 2))

    columns = [[clip(t) for t in y] for y in [signal] + surfaces]
    rows = list(zip(*columns))
    widths = mean([max(row)**2 - min(row)**2 for row in rows])
    cuts = sorted({F()} | {x for row in rows for x in row})
    sweep = F()
    for a, b in zip(cuts, cuts[1:]):
        mismatch = [len({x > a for x in row}) > 1 for row in rows]
        sweep += (b*b - a*a) * mean(mismatch)
    assert widths == sweep and widths > 0
    assert widths > mean([abs(row[0]**2 - row[-1]**2) for row in rows])
    # Each separate disagreement can be arbitrarily small with a large union.
    for n in (4, 8, 32):
        copies = [[i != j for i in range(n)] for j in range(n)]
        assert max(row.count(False) for row in copies) == 1
        assert sum(not all(column) for column in zip(*copies)) == n


def refresh_price(p, r):
    """Conditional *escape given the bit* after redrawing from two side pins."""
    def R(x, y):
        return r * (x == y) + (1-r) * (p if y else 1-p)
    price = F()
    for left, right in product(range(2), repeat=2):
        pin_given_one = R(1, left) * R(1, right)
        if not pin_given_one:
            continue
        middle = [R(left, x) * R(x, right) for x in range(2)]
        price += pin_given_one * middle[0] / sum(middle)
    # A one-sided calculation overstates escape for a genuine two-sided bridge.
    if 0 < r < 1:
        assert 0 < price < (1-p)*(1-r*r)
    return price


def enlarged_average():
    # One-dimensional instance of the cancellation in (5), in rational arithmetic.
    for M in (2, 5, 11):
        J = range(-4*M, 4*M+1)
        inputs = {v: F(1000+((17*v+3) % 13)**2) for v in J}
        d = sum(inputs.values()) / len(J)
        deficit = sum(x*x for x in inputs.values()) / len(J) - d*d
        assert deficit == sum((x-d)**2 for x in inputs.values()) / len(J)
        def k(j):
            return F(max(0, 2*M-abs(j)), (2*M)**2)
        for z in range(-M, M+1):
            delta = {v: k(v-z)-k(v) for v in J}
            bound = max(map(abs, delta.values())) * len(J)
            diff = sum(delta[v]*inputs[v] for v in J)
            assert diff == sum(delta[v]*(inputs[v]-d) for v in J)
            assert diff*diff <= deficit*bound*bound
            assert bound <= F(3*abs(z), M)
        # Deliberate truncation of the enlarged support breaks cancellation.
        assert sum(k(v-M)-k(v) for v in range(-2*M, 2*M+1)) != 0


def exhaustive_pin_pairs():
    # Within each binary pin, the two indicators have equal marginals.
    # A table in the order 00,01,10,11 must have equal off-diagonals.
    tables = [(a, b, b, d) for a, b, d in product(range(4), repeat=3)]
    worst = F()
    for pin0, pin1 in product(tables, repeat=2):
        exits = pin0[2] + pin1[2]
        mismatch = pin0[2] + pin0[3] + pin1[0] + pin1[1]
        assert exits <= mismatch
        if mismatch:
            worst = max(worst, F(exits, mismatch))
    assert worst == 1


def controls():
    for k in (5, 10, 20, 40):
        p = F(1, 2**k)
        # r is physical persistence at the given distance in either direction.
        assert F(1, 2) < refresh_price(p, F(1, 2)) < F(7, 12)
        assert refresh_price(p, 1) == 0
        assert refresh_price(p, 1-p) <= 2*p
        # A hidden independent bit summed out of all three visible marginals.
        q = F(1, 7)
        obs = refresh_price(p, F(1, 2))
        hidden = sum(w * obs for w in (q, 1-q))
        assert hidden == obs and refresh_price(q, 1-p) < obs
    # Arbitrarily light but positive species. No common lower escape.
    for j in range(2, 25):
        assert refresh_price(F(1, 17), 1-F(1, j)) < F(2, j)


if __name__ == "__main__":
    enlarged_average()
    exhaustive_pin_pairs()
    martingale_and_levels()
    controls()
    print("SC132 exact finite controls passed")

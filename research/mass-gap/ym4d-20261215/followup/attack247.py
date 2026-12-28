"""CP247 finite checks, no Wilson simulation or fitted constants."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import exp

# Sparse cubical cochains. Three spatial directions, time axis 3.
N, T = 13, 12


def move(x, axis, step):
    y = list(x)
    y[axis] += step
    if axis != 3:
        y[axis] %= N
    return tuple(y)


def boundary(cell):
    x, axes = cell
    for i in axes:
        rest = tuple(j for j in axes if i != j)
        yield x, rest
        yield move(x, i, 1), rest


def cofaces(cell, lo=0, hi=T):
    x, axes = cell
    for i in range(4):
        if i not in axes:
            new = tuple(sorted((*axes, i)))
            for y in (x, move(x, i, -1)):
                if lo <= y[3] <= hi - (3 in new):
                    yield y, new


def cob(chain, lo=0, hi=T):
    support = set()
    for c in chain:
        support.symmetric_difference_update(cofaces(c, lo, hi))
    return support


def cut(chain, lo, hi):
    return {c for c in chain if lo <= c[0][3] <= hi - (3 in c[1])}


def parts(support, lo=0, hi=T):
    unseen = set(support)
    while unseen:
        part = {unseen.pop()}
        todo = list(part)
        while todo:
            for cube in cofaces(todo.pop(), lo, hi):
                for face in boundary(cube):
                    if face in unseen:
                        unseen.remove(face)
                        part.add(face)
                        todo.append(face)
        yield part


def flat(i):
    return {(x, (i,)) for x in product(range(N), range(N), range(N), range(T+1))
            if x[i] == N-1}


def raw(chain, t):
    out = []
    for i in range(3):
        line = {(tuple(j if axis == i else 0 for axis in range(3)) + (t,), (i,))
                for j in range(N)}
        out.append(len(line & chain) % 2)
    return tuple(out)


def primitive(faces, lo=0, hi=T):
    assert not cob(faces, lo, hi)
    times = [t for x, a in faces for t in (x[3], x[3] + (3 in a))]
    assert min(times) > lo or max(times) < hi
    step = 1 if min(times) > lo else -1
    start, end = (lo, hi) if step == 1 else (hi, lo)
    current, links = set(), set()
    for t in range(start, end, step):
        current ^= {(x[:3], a[0]) for x, a in faces
                    if a[-1] == 3 and x[3] == min(t, t+step)}
        links.update((y + (t+step,), (i,)) for y, i in current)
    if min(times) > lo and max(times) < hi:
        # Integrate a wall gradient from a vertex outside the small box.
        values = {(6, 6, 6): 0}
        todo = list(values)
        while todo:
            x = todo.pop()
            for axis in range(3):
                y = move(x, axis, 1)
                val = values[x] ^ ((x, axis) in current)
                if y in values:
                    assert values[y] == val
                else:
                    values[y] = val
                    todo.append(y)
        potential = {(x + (end,), ()) for x, v in values.items() if v}
        links ^= cob(potential, lo, hi)
        assert not cut(links, end, end)
    assert cob(links, lo, hi) == faces
    assert not cut(links, start, start)
    return links


def repair(chain, lo=0, hi=T):
    result = set(chain)
    for faces in parts(cob(chain, lo, hi), lo, hi):
        result ^= primitive(faces, lo, hi)
    assert not cob(result, lo, hi)
    assert raw(result, lo) == raw(result, hi)
    return raw(result, lo)


def exchange():
    # Equal corrected periods, different bare signs and unequal defects.
    common = flat(0) ^ flat(2)
    u = common ^ {((0, 0, 0, 0), (0,)), ((0, 1, 0, 5), (3,))}
    v = common ^ {((2, 0, 0, T), (0,)), ((0, 1, 0, 6), (1,))}
    assert raw(u, 0) != raw(v, 0)
    assert repair(u) == repair(v) == (1, 0, 1)
    assert repair(u ^ flat(1)) != repair(v)
    gauge = cob({((2, 2, 1, 0), ()), ((0, 0, 0, 0), ())})
    assert repair(u ^ gauge) == repair(u)
    for lo, hi in [(0, 7), (4, T), (1, 9), (5, 10)]:
        for chain in (u, v, u ^ v):
            assert repair(cut(chain, lo, hi), lo, hi) == repair(chain)
    assert repair(u ^ v) == tuple(a ^ b for a, b in zip(repair(u), repair(v)))

    def swap(a, b):
        da, db = cob(a), cob(b)
        selected = set().union(*(c for c in parts(da | db) if min(x[3] for x, _ in c) == 0))
        q = set()
        for ds in (da, db):
            for part in parts(ds & selected):
                q ^= primitive(part)
        # In this example no further vertex correction is required.
        assert cut(q, 0, 0) == cut(a ^ b, 0, 0)
        assert not cut(q, T, T)
        ap, bp = a ^ q, b ^ q
        assert repair(ap) == repair(a) and repair(bp) == repair(b)
        assert cut(ap, 0, 0) == cut(b, 0, 0)
        assert cut(bp, 0, 0) == cut(a, 0, 0)
        assert Counter(da) + Counter(db) == Counter(cob(ap)) + Counter(cob(bp))
        return ap, bp
    assert swap(*swap(u, v)) == (u, v)
    # A changed period defeats exact wall matching even without face defects.
    shifted = common ^ flat(1)
    assert not cob(common ^ shifted)
    assert raw(common ^ shifted, 0) == (0, 1, 0)


def signed_controls():
    # Exhaust all assignments to one displayed increment per band, lag 3.
    for r in (Q(1, 3), Q(4, 5), Q(999, 1000)):
        joint = defaultdict(Q)
        for bits in product((-1, 1), repeat=4):
            prob = Q(1)
            for y in bits:
                prob *= (1 + r * y) / 2
            key = bits[0], bits[3], bits[0] * bits[1] * bits[2]
            joint[key] += prob
        assert sum(joint.values()) == 1
        costs = []
        for labels in product((-1, 1), repeat=2):
            a = dict(zip((-1, 1), labels))
            costs.append(sum(p for (x, y, z), p in joint.items() if a[x] * a[y] != z))
        assert (1-r**2)/2 <= min(costs) == (1-r**3)/2
        unrestricted = sum(min(joint[x, y, -1], joint[x, y, 1])
                           for x in (-1, 1) for y in (-1, 1))
        assert unrestricted == (1-r**2)/2 < min(costs)
    for m in (100, 1000, 10000):
        for j in (1, 2, 3):
            gap_loss = (1-exp(-j*(m-1)/m))/2
            collapsing_loss = (1-exp(-j/m))/2
            assert gap_loss > 0.30 and collapsing_loss < 1.6/m


def rare_projection():
    for p in (Q(1, 5), Q(1, 10**24)):
        mu = {0: 1-p, 1: p}
        e = Q(1, 71)
        joint = {(i, j): mu[i]*mu[j]*(1+e*(i-p)*(j-p))
                 for i, j in product(mu, repeat=2)}
        assert all(sum(joint[i, j] for j in mu) == mu[i] for i in mu)
        assert abs(joint[1, 1]/p - p) <= e*p
        # Divide the joint law by the first marginal to get its transition.
        # The product measure gives a rank-one transition. Check the cycle
        # directly against the exact second eigenvalue e*p*(1-p).
        for n in (2, 4):
            trace = Q(0)
            for xs in product(mu, repeat=n):
                value = Q(1)
                for i, x in enumerate(xs):
                    value *= joint[x, xs[(i+1) % n]] / mu[x]
                trace += value
            assert trace == 1 + (e*p*(1-p))**n
            assert (1-e)**n <= trace <= (1+e)**n
        # Bare total variation permits perfect normalized rare return.
        diagonal = {(i, j): mu[i]*(i == j) for i, j in joint}
        assert sum(abs(diagonal[i, j]-mu[i]*mu[j]) for i, j in joint) <= 4*p
        assert diagonal[1, 1]/p == 1


if __name__ == "__main__":
    exchange()
    signed_controls()
    rare_projection()
    print("CP247 finite cochains, exchange, sign losses and rare projection passed")


def multiplicity_price():
    # Extreme points of the cost bound on a shared and a private support.
    for ell in range(1, 61):
        for shared in range(ell+1):
            budget = Q(ell, 2)
            repeat = min(budget, 2*shared)
            price = 2*(ell+shared-budget-repeat)
            assert price >= Q(ell, 2)
    # Perfect rare retention passes a one-period scalar rejection bound,
    # but fails the repeated mass bound used to infer the norm.
    p = Q(1, 10**8)
    assert p > p**2
    for r in (Q(1, 3), Q(9, 10)):
        q = (1+r**3)/2
        assert q*(1-q)==(1-r**6)/4


if __name__ == "__main__":
    multiplicity_price()
    print("CP247 replicated rejection and shared cost controls passed")

"""Exact controls for WS275. Python 3, no dependencies."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def step(x, j, a=1):
    return tuple(w + a*(i == j) for i, w in enumerate(x))


def pl(x, i, j):
    return (((x, i), 1), ((step(x, i), j), 1),
            ((step(x, j), i), -1), ((x, j), -1))


def stage(old, c):
    # Multiply by six throughout. For an updated edge replace it by
    # the six oriented 3-link staple paths from its base to its tip.
    new = defaultdict(int)
    for (x, i), w in old.items():
        if (2*i + sum(x) % 2) != c:
            new[x, i] += 6*w
            continue
        for j in range(4):
            if j == i:
                continue
            for d in (-1, 1):
                z = x if d > 0 else step(x, j, -1)
                new[z, j] += d*w
                new[step(x, j, d), i] += w
                new[step(z, i), j] -= d*w
    return {p: w for p, w in new.items() if w}


def subtraction(old, c):
    new = defaultdict(int, {e: 6*w for e, w in old.items()})
    for (x, i), w in old.items():
        if 2*i + sum(x) % 2 != c:
            continue
        for j in range(4):
            if i == j:
                continue
            for y, sign in ((x, 1), (step(x, j, -1), -1)):
                for e, a in pl(y, i, j):
                    new[e] -= w*sign*a
    return {e: v for e, v in new.items() if v}


def divergence(a):
    d = defaultdict(int)
    for (x, i), w in a.items():
        d[x] += w
        d[step(x, i)] -= w
    return {x: v for x, v in d.items() if v}


def tally(a):
    return tuple(sum(abs(w) for (_, i), w in a.items() if j == i)
                 for j in range(4))


def check_sweep():
    origin = (0, 0, 0, 0)
    initial = dict(pl(origin, 0, 1))
    a = initial
    assert sum(map(abs, initial.values())) == 4
    rows = []
    for c in reversed(range(4)):
        direct = stage(a, c)
        assert direct == subtraction(a, c)
        assert not divergence(direct)  # gauge perturbations vanish
        assert all(2*i + sum(x) % 2 != c for x, i in direct)
        a = direct
        rows.append(tally(a))
    assert rows == [(12, 10, 4, 4), (88, 42, 56, 56),
                    (392, 386, 280, 280), (1656, 2854, 1736, 1736)]
    assert F(sum(rows[-1]), 6**4) == F(3991, 648) > 6
    assert len({(tuple(t % 16 for t in x), i) for x, i in a}) == len(a)
    full = initial
    for c in reversed(range(8)):
        full = stage(full, c)
    assert full == {e: 6**4*w for e, w in a.items()}
    # Every distinguished staple yields the same absolute-price distribution.
    for c in range(4):
        one = stage(initial, c)
        assert sorted(map(abs, one.values())) == [1]*15 + [5]*3
        bad = one.copy()
        e = next(iter(bad))
        bad[e] *= -1
        assert divergence(bad)
    print("WS275 gauge-closed backward rows", rows)


def check_coupling():
    # Reference uniform, target biased according to its own previous sign.
    # Keep the full joint law and independently check both marginals.
    joint = {((), ()): F(1)}
    length = 5
    def target_plus(y):
        return F(1, 4) if sum(y) > 0 else F(2, 3)
    for _ in range(length):
        nxt = defaultdict(F)
        for (x, y), mass in joint.items():
            p = target_plus(y)
            for i, j in product((-1, 1), repeat=2):
                if i == j:
                    w = min(F(1, 2), p if i == 1 else 1-p)
                else:
                    w = max(0, (p-F(1, 2))*j)
                nxt[x+(i,), y+(j,)] += mass*w
        joint = nxt
    all_bits = tuple(product((-1, 1), repeat=length))
    for x in all_bits:
        assert sum(joint[x, y] for y in all_bits) == F(1, 2**length)
        m = F(1)
        for k, a in enumerate(x):
            p = target_plus(x[:k])
            m *= p if a == 1 else 1-p
        assert sum(joint[y, x] for y in all_bits) == m
    lhs = rhs = 0
    for x in all_bits:
        for i in range(length):
            mismatch = sum(joint[x, y] for y in all_bits if x[i] != y[i])
            lhs += mismatch**2 * 2**length
            for y in all_bits:
                p = target_plus(y[:i])
                q = 2*(p if x[i] == 1 else 1-p)
                rhs += joint[x, y]*max(0, 1-q)**2
    assert 0 < lhs < rhs  # Jensen is strict for this history-dependent target
    print("WS275 conditional mismatch", lhs, rhs)


if __name__ == '__main__':
    check_coupling()
    check_sweep()

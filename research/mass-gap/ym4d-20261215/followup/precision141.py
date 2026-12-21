"""Exact ladder tests of the two-copy involution in precision141.md."""
from fractions import Fraction as Q
from math import prod

# The toy cycles on a ladder have the componentwise parity property used here.
edges = [(i, i+1) for i in range(4)] + [(5+i, 6+i) for i in range(4)]
edges += [(i, i+5) for i in range(5)]
n = len(edges)
domain = frozenset(range(n))
inc = [{i for i, e in enumerate(edges) if v in e} for v in range(10)]
words = [frozenset(i for i in domain if t >> i & 1) for t in range(2**n)]
words = [w for w in words if all(len(w & v) % 2 == 0 for v in inc)]
assert len(words) == 16
weight = {w: Q(1, 2**sum(1+i % 3 for i in w)) for w in words}


def grow(s, allowed):
    return s | {j for i in s for j in allowed if set(edges[i]) & set(edges[j])}


def component(i, w):
    c = {i} & w
    while grow(c, w) != c:
        c = grow(c, w)
    return c


def mass(ws):
    return sum(weight[w] for w in ws)


long = overlap = remote_effect = 0
for order in (list(domain), sorted(domain, reverse=True), sorted(domain, key=lambda i: i % 3)):
    frozen = set()
    exact, full = Q(1), Q(1)
    for i in order:
        allowed = [w for w in words if not w & frozen]
        p = mass([w for w in allowed if i not in w])/mass(allowed)
        exact /= p
        ball = {i}
        for radius in range(n):
            other = [w for w in allowed if w <= ball]
            phat = mass([w for w in other if i not in w])/mass(other)
            residual = Q(0)
            for a in allowed:
                for b in other:
                    w = a | b
                    c = component(i, w)
                    if c <= ball:
                        aa, bb = (a-c) | (b & c), (b-c) | (a & c)
                        assert aa in allowed and bb in other
                        assert weight[aa]*weight[bb] == weight[a]*weight[b]
                        assert component(i, aa | bb) == c
                        assert (i in a) == (i in bb) and (i in b) == (i in aa)
                        overlap += bool(a & b & c)
                    else:
                        long += 1
                        assert a-c in allowed and b-c in other
                        assert weight[a]*weight[b]*2**len(c) <= weight[a-c]*weight[b-c]
                        residual += weight[a]*weight[b]
            assert abs(p-phat)*mass(allowed)*mass(other) <= residual
            remote_effect += (p != phat and radius >= 2)
            if ball == domain:
                full /= phat
                break
            ball = grow(ball, domain)
        frozen.add(i)
    assert full == exact == mass(words)
assert min(remote_effect, long, overlap) > 0
for volume_power in (4, 5, 18):
    for target in (2, 17, 93):
        J = 12*(volume_power + target)+1
        assert Q(4000, 2226)*J/20 > volume_power + target
print("Two-copy freezing, overlaps, remote influence, exact products and powers passed")

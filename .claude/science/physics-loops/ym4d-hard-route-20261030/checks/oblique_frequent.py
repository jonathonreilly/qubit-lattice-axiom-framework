"""Exact control for ignoring rare events. This is a four-state
probability model of two observations, outside the Wilson family.

There is a rare signal almost common to the two observations. Ordinary
signs have independent fair coins. The joint law has full support.
Enumerate every event allowed by sign reversal on either observation.
"""
from fractions import Fraction as F
from itertools import product


def check(k):
    n = 512
    delta = F(1, 524288 * 1024**(2*(k+1)))
    rare = delta/4
    noise = F(1, 4*n*n)
    states = (-2, -1, 1, 2)
    pairs = list(product(states, repeat=2))
    mass = {i: (rare if abs(i) == 2 else 1-rare)/2 for i in states}

    def transition(i, j):
        if abs(i) == 2:
            copy = F(i == j)
        else:
            copy = F(abs(j) == 1, 2)
        return (1-noise)*copy + noise*mass[j]

    joint = {(i, j): mass[i]*transition(i, j) for i, j in pairs}
    assert min(joint.values()) > 0 and sum(joint.values()) == 1
    for i, j in pairs:
        assert joint[i, j] == joint[j, i] == joint[-i, -j]

    def expect(f):
        return sum(joint[i, j]*f(i, j) for i, j in pairs)

    events = [set(s) - {0} for s in product((-1, 0, 1), (-2, 0, 2))]
    failures = []
    for a, b in product(events, repeat=2):
        pa = expect(lambda i, j: i in a)
        error = expect(lambda i, j: (i in a) != (j in b))
        if 384*pa > n*error:
            failures.append((a, b))
            assert pa < delta
    assert ({2}, {2}) in failures

    # Conditional means computed from the joint table in each direction.
    mark = {i: F(i, 2) if abs(i) == 2 else F() for i in states}
    h = {j: sum(mark[i]*joint[i, j] for i in states)/mass[j] for j in states}
    g = {i: sum(h[j]*joint[i, j] for j in states)/mass[i] for i in states}
    v = expect(lambda i, j: mark[i]**2)
    fourth = expect(lambda i, j: mark[i]**4)
    p = expect(lambda i, j: h[j]**2)
    assert p == expect(lambda i, j: mark[i]*g[i])
    assert max(expect(lambda i, j: g[i]**2), n*n*expect(lambda i, j: (g[i]-h[j])**2)) <= p
    assert p > v/1024
    assert 524288*delta*v*v < p*p <= 524288*delta*fourth

    # Evaluate clipping without rounding the height. Both observables are
    # supported on the rare signs and saturate on their supports.
    t2 = p/(65536*delta)
    assert 0 < t2 < min(g[2]**2, h[2]**2)
    assert t2*rare <= p/8192
    print("k", k, "event pairs", len(events)**2, "failures below cutoff", len(failures),
          "fourth / squared second", fourth/(v*v))


if __name__ == "__main__":
    for scale in (0, 1, 7):
        check(scale)

"""Exact controls for the four-circle conditional midpoint table.
Run with python3. No sampling and no Wilson margin assumed.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def orientations():
    # Raw marginalized half-period matrix. Row norms need not agree.
    k = [[5, 1, 2], [1, 4, 1], [2, 1, 3]]
    k2 = multiply(k, k)
    k4 = multiply(k2, k2)
    k8 = multiply(k4, k4)
    u = trace(k2)
    p = Q(trace(k4), u**2)
    total = 0
    biased = False
    for x in product(range(3), repeat=4):
        expected = prod(k2[x[i]][x[(i+1)%4]] for i in range(4))
        means = [Q(0), Q(0)]
        for z in product(range(3), repeat=4):
            direct = prod(k[x[i]][z[i]] for i in range(4))
            for j, direction in enumerate((1, -1)):
                alternate = prod(k[x[(i+direction)%4]][z[i]] for i in range(4))
                means[j] += direct**2 * Q(2*direct*alternate, direct**2+alternate**2)
        # Multiplied by all four unnormalized pin weights K^2(x_i,x_i).
        assert sum(means) == 2*expected
        biased |= means[0] != expected
        total += sum(means)/2
    assert biased, "one orientation was accidentally exact at every fixed tuple"
    assert total == trace(k8)
    assert (total/u**4)/p**2 == Q(trace(k8), trace(k4)**2)


def merged(shared, signs, equal, one_color=False):
    # shared is the set of common groups of two tuples.
    # equal records which components of the two checksums agree.
    def vertex(i, group):
        return (group, 0 if group in shared else i)
    vertices = {vertex(i, j) for i in range(2) for j in range(4)}
    edges = []
    for j in range(4):
        targets = [vertex(i, (j+signs[i])%4) for i in range(2)]
        if j in shared and equal[0 if one_color else j%2]:
            if targets[0] != targets[1]:
                edges.append(tuple(targets))
        else:
            edges.extend((vertex(i, j), targets[i]) for i in range(2))
    assert all(v != w for v, w in edges)
    degree = Counter(v for edge in edges for v in edge)
    assert all(degree[v] == 2 for v in vertices if v[0] not in shared)
    assert all(degree[v] in (0, 2, 4) for v in vertices)
    return vertices, edges, len(vertices)-len(degree)


def tensor_check(vertices, edges, lost):
    # K=[[3,1],[1,3]] gives uniform pins and c=3/5 on distinct labels.
    p = Q(17, 25)
    value = Q(0)
    for bits in product(range(2), repeat=len(vertices)):
        values = dict(zip(vertices, bits))
        value += Q(3,5)**sum(values[v] != values[w] for v,w in edges)
    value /= 2**len(vertices)
    assert value**2 <= p**(len(vertices)-lost)


def overlaps():
    # Differences in each unshared group are independent nonzero labels.
    for q in (2, 3, 4):
        n = q*q
        shifts = list(product(range(q), repeat=2))[1:]
        for mask in range(1, 15):
            shared = {i for i in range(4) if (mask >> i) & 1}
            d = len(shared)
            counts = Counter(tuple(sum(c)%q == 0 for c in zip(*delta))
                             for delta in product(shifts, repeat=4-d))
            assert sum(counts.values()) == (n-1)**(4-d)
            for signs in product((1, -1), repeat=2):
                lost_cases = 0
                for equal, m in counts.items():
                    vs, es, lost = merged(shared, signs, equal)
                    if q == 2:
                        tensor_check(vs, es, lost)
                    if lost:
                        assert d == 2 and lost == 1 and all(equal)
                        assert signs[0] == signs[1]
                        lost_cases += m
                assert (n-1)*lost_cases <= sum(counts.values())
                adjacent = d == 2 and any((i+1)%4 in shared for i in shared)
                assert bool(lost_cases) == (adjacent and signs[0] == signs[1])
        # One checksum component reused everywhere can isolate two vertices
        # at overlap three, for a nonzero change in the other component.
        vs, es, lost = merged({0,1,2}, (1,1), (True,False), one_color=True)
        assert lost == 2


if __name__ == "__main__":
    orientations()
    overlaps()
    print("Passed: conditional orientations, trace ratio, checksum overlaps, tensor bounds")


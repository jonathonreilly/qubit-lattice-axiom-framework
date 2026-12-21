"""DS138 proof diagnostics on exact finite kernels, with deliberate failure cases."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod


def matrix(states, entry):
    return {(i, j): entry(i, j) for i in states for j in states}


def multiply(states, left, right):
    return matrix(states, lambda i, j: sum(left[i, k]*right[k, j] for k in states))


def rank_at_most_one(states, weight):
    masses = {i: sum(weight[i, j] for j in states) for i in states}
    reverse = {j: sum(weight[i, j] for i in states) for j in states}
    total = sum(weight.values())
    return all(weight[i, j]*total == masses[i]*reverse[j] for i in states for j in states)


def factor_strip():
    """Two end bits, two interior bits and two radii. The exponents enter as ratios."""
    states = list(product(range(2), repeat=2))
    nil = (0, 0)
    a, b, c = Q(1, 3), Q(1, 5), Q(1, 9)

    def transition(u, v):
        x, y = ((-1)**(u[i]+v[i]) for i in range(2))
        return (1+a*x+b*y+c*x*y)/4

    T = matrix(states, transition)
    K = multiply(states, T, T)
    assert min(T.values()) > 0 and a*b != c
    assert all(sum(T[u, v] for v in states) == 1 for u in states)

    def exp_A(i, radius, u, v):
        def inside(x):
            return x if radius else tuple(x[j] if j == i else 0 for j in range(2))

        def integral(x, y):
            return sum(T[inside(x), z]*T[z, inside(y)] for z in states if inside(z) == z)

        current = u[:i+1]+nil[i+1:]
        past = u[:i]+nil[i:]
        return integral(current, v)*integral(past, nil)/(integral(current, nil)*integral(past, v))

    floors = {}
    ratios = {}
    labels = list(product(range(2), repeat=2))
    for i, r in labels:
        ratios[i, r] = matrix(states, lambda u, v:
                              exp_A(i, r, u, v)/(exp_A(i, 0, u, v) if r else 1))
        floors[i, r] = Q(2, 3)*min(ratios[i, r].values())
    for u, v in product(states, repeat=2):
        assert prod(ratios[t][u, v] for t in labels) == K[u, v]*K[nil, nil]/(K[u, nil]*K[nil, v])

    blocks = {}
    marks_fail = truncated_fail = False
    for marks in product(range(2), repeat=4):
        def marked(u, v):
            inactive = [floors[t]/ratios[t][u, v] for t in labels]
            return K[u, v]*prod(1-q if m else q for m, q in zip(marks, inactive))

        W = matrix(states, marked)
        if not rank_at_most_one(states, W):
            marks_fail = True
        patch = sorted({j for (i, r), m in zip(labels, marks) if m
                        for j in range(2) if i == j or r})
        if len(patch) == 2 and any(m and r for (i, r), m in zip(labels, marks)):
            reduced = matrix(states, lambda u, v: W[u, v] if v[0] == 0 else Q(0))
            truncated_fail |= not rank_at_most_one(states, reduced)
        for values in product(range(2), repeat=len(patch)):
            block = matrix(states, lambda u, v:
                           W[u, v] if tuple(v[j] for j in patch) == values else Q(0))
            assert rank_at_most_one(states, block)
            blocks[marks, values] = block
    assert marks_fail and truncated_fail
    assert all(sum(block[pair] for block in blocks.values()) == K[pair] for pair in K)

    # Stationary law. The flat average removes the second bit and its product character.
    p = 2
    centered = matrix(states, lambda u, v: (K[u, v]+K[u, (v[0], 1-v[1])])/2-Q(1, 4))
    margins = {l: sum(w.values())/4 for l, w in blocks.items()}
    ends = {l: [sum(w[i, j] for i in states) for j in states] for l, w in blocks.items()}
    starts = {l: [sum(w[i, j] for j in states) for i in states] for l, w in blocks.items()}
    assert sum(margins.values()) == 1
    chi = Q(0)
    for left, right in product(blocks, repeat=2):
        delta = sum(ends[left][i]*centered[u, v]*starts[right][j]
                    for i, u in enumerate(states) for j, v in enumerate(states))/4
        chi += delta**2/(margins[left]*margins[right])
    assert a**(2*(p+4)) <= chi <= a**(2*p)
    # Sharing a nuisance fair sign would add a unit singular value.
    assert 2*(1+chi)-1 > a**(2*p)
    return len(blocks), chi


def discrepancy(p, q):
    return sum((x-y)**2/(2*(x+y)) for x, y in zip(p, q) if x+y)


def clipped(joint):
    """First coordinate revealed in full. Last tuple revealed one letter at a time."""
    assert sum(joint.values()) == 1
    joint_mass, marginal = defaultdict(Q), defaultdict(Q)
    letters = set()
    for (x, y), prob in joint.items():
        letters.update(y)
        for i in range(len(y)+1):
            joint_mass[x, y[:i]] += prob
            marginal[y[:i]] += prob
    answer, D = Q(0), Q(0)
    for (x, y), prob in joint.items():
        cost = Q(0)
        for i in range(len(y)):
            z = y[:i]
            f = [joint_mass[x, z+(l,)]/joint_mass[x, z] for l in letters]
            h = [marginal[z+(l,)]/marginal[z] for l in letters]
            cost += discrepancy(f, h)
        answer += prob*min(1, cost)
        other = marginal[y]*joint_mass[x, ()]
        D += (prob-other)**2/(2*(prob+other))
    assert answer <= 6*D and D <= 5*answer
    return answer, D


def projected_circle():
    """A binary transfer, with an optional independently projected sign already removed."""
    vals = [0, 1]
    r = Q(2, 3)
    T = matrix(vals, lambda i, j: (1+r*(-1)**(i+j))/2)
    weights = [matrix(vals, lambda i, j: min(T.values()))]
    for k in vals:
        weights.append(matrix(vals, lambda i, j: T[i, j]-min(T.values()) if j == k else Q(0)))
    assert all(rank_at_most_one(vals, w) for w in weights)
    # Two adjacent strips at each antipode and a two-step gap on each side.
    gap = multiply(vals, T, T)
    records, rows, full = defaultdict(Q), defaultdict(Q), defaultdict(Q)
    normalizer = 1+r**8
    for a, b, c, d in product(range(3), repeat=4):
        left = multiply(vals, multiply(vals, weights[b], gap), weights[c])
        right = multiply(vals, multiply(vals, weights[d], gap), weights[a])
        for x, y in product(vals, repeat=2):
            mass = left[x, y]*right[y, x]/normalizer
            if mass:
                records[(a, b), (c, d)] += mass
                rows[x, (y,)] += mass
                full[(a, b), (c, d), x, y] += mass
    assert sum(full.values()) == 1
    for (u, v), prob in records.items():
        for x, y in product(vals, repeat=2):
            joint_x = sum(w for (l, _, i, _), w in full.items() if u == l and i == x)
            joint_y = sum(w for (_, k, _, j), w in full.items() if v == k and j == y)
            pu = sum(w for (l, _), w in records.items() if l == u)
            pv = sum(w for (_, k), w in records.items() if k == v)
            assert full[u, v, x, y]*pu*pv == prob*joint_x*joint_y
    CB, DB = clipped(records)
    CX, DX = clipped(rows)
    assert DX <= DB and CX <= 30*CB and CB <= 72*r**4
    # The second moment of a conditional expectation uses independent continuations.
    x = 0
    weights_x = defaultdict(Q)
    pred = defaultdict(Q)
    for (_, v, i, j), w in full.items():
        if i == x:
            weights_x[v] += w
            pred[v] += j*w
    mean = sum(pred.values())/sum(weights_x.values())
    duplicated = sum(pred[v]**2/q for v, q in weights_x.items() if q)/sum(weights_x.values())
    assert duplicated > mean**2
    return CB, CX


def loss_checks():
    for j in range(1, 81):
        z = Q(j, 16)
        k = 4*min(z*z, z)/(1+z)**2
        b = (z-1)**2/(2*(1+z))
        assert 2*k+4*b >= 1
    # Dropping the cost-dependent slope fails at this actual conditional step.
    z = Q(1, 10)
    f, h = (Q(1, 2),)*2, (Q(1, 4), Q(3, 4))
    potential = lambda x: (x-1)**2/(2*(1+x))
    gain = sum(x*potential(z*y/x) for x, y in zip(f, h))-potential(z)
    assert 2*gain < discrepancy(f, h) <= 2*gain+4*potential(z)*discrepancy(f, h)
    for m in (16, 32):
        for rate in [1-Q(1, m*m), 1-Q(1, m)]:
            u, d = 4*m, 3
            for wait in (0, 20*m):
                norm = Q(1, 10**20)*rate**wait
                assert (norm*rate**u)/norm == rate**u
                assert (rate**u > Q(1, 4)) == (rate == 1-Q(1, m*m))
                assert (1-Q(d, u))*(1-rate**u) <= 1-rate**(u-d)
                assert 1-rate**(u+d) <= (1+Q(d, u))*(1-rate**u)
    # A hidden neutral bit independent of all readings violates the lower trace.
    assert 0 < (1-Q(1, 32**2))**128


if __name__ == "__main__":
    count, chi2 = factor_strip()
    CB, CX = projected_circle()
    loss_checks()
    print("DS138 rational check. Blocks", count, "stationary chi squared", chi2)
    print("Projected circle clipped records and rows", CB, CX)
    print("Caught omitted and truncated patches, shared sign, shared draw and missing slope.")

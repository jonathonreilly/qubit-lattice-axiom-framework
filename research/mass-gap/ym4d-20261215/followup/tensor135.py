"""CT135. Rational finite controls, not a Wilson simulation. Use -B -W error."""
from fractions import Fraction as F
from itertools import accumulate, product

if not __debug__:
    raise RuntimeError("enable assertions")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def square(m):
    return [[dot(r, c) for c in zip(*m, strict=True)] for r in m]


def normalize(x):
    return [v / sum(x) for v in x]


def tree(nu, q):
    """Product and untruncated cost, by binary leaf, for arbitrary reference."""
    if len(q) == 1:
        return [(F(1), F(0))]
    mid = len(q) // 2
    halves = (slice(0, mid), slice(mid, len(q)))
    ratio = sum(sum(q[a])**2 / sum(nu[a]) for a in halves) * sum(nu) / sum(q)**2
    assert ratio >= 1
    result = []
    for a in halves:
        for w, cost in tree(nu[a], q[a]):
            w, cost = w / ratio, cost + ratio - 1
            assert min(1, cost) / 2 <= cost/(1+cost) <= 1-w <= min(1, cost)
            result.append((w, cost))
    return result


# Construct a rational, nonuniform Perron vector and positive semidefinite
# symmetric transfer. Two conditional expectations use overlapping blocks.
states = range(4)
psi = [F(v, 5) for v in (1, 2, 2, 4)]
assert dot(psi, psi) == 1


def projection(labels, i, j):
    if labels[i] != labels[j]:
        return F(0)
    return psi[i]*psi[j] / sum(psi[k]**2 for k in states if labels[k] == labels[i])


groups = [[0]*4, list(states), [0, 0, 1, 1], [0, 1, 0, 0]]
R = [[sum(w*projection(g, i, j) for w, g in enumerate(groups, 1))/10
      for i in states] for j in states]
assert all(dot(row, psi) == psi[i] and min(row) > 0 for i, row in enumerate(R))
K = square(square(R))
K2 = square(K)
D = [K2[i][i] for i in states]
Z = sum(D)
Z2 = sum(row[i] for i, row in enumerate(square(K2)))
assert Z > Z2 > 1
stationary = ordinary = wrong_history = reused = F(0)
for x in states:
    px = [v*v / D[x] for v in K[x]]
    for b in [None, *states]:
        h = psi if b is None else K[b]
        nu = normalize([v*v for v in h])
        q = normalize([r*t for r, t in zip(K[x], h, strict=True)])
        A = dot(K[x], h)**2 / (D[x]*dot(h, h))
        assert px == [A*v*v/u for u, v in zip(nu, q, strict=True)]
        w = [pair[0] for pair in tree(nu, q)]
        assert dot(px, w) == A
        if b is None:
            stationary += D[x] / Z * dot(px, w)
            wrong_history += psi[x]**2 * dot(q, w)
        else:
            ordinary += D[x]*D[b] / Z**2 * dot(px, w)
            if x == b:
                reused += D[x] / Z * dot(px, w)
assert stationary == 1/Z and ordinary == Z2/Z**2
assert reused == 1 and wrong_history != stationary and ordinary < stationary


def table(nu, q, shift, bins):
    """Joint mass of raw cell and rotated dyadic bin, under q."""
    out = []
    for p, length, start in zip(q, nu, accumulate(nu, initial=shift)):
        row = []
        for i in range(bins):
            overlap = sum(max(F(0), min(start+length, off+F(i+1, bins))
                              - max(start, off+F(i, bins))) for off in [0, 1])
            row.append(p * overlap / length)
        assert sum(row) == p
        out.append(row)
    return out


def bin_masses(nu, q, shift, bins):
    return list(map(sum, zip(*table(nu, q, shift, bins), strict=True)))


# A very small reference interval carries substantial forecast mass.
eps = F(1, 4096)
nu = [F(1, 2)-eps, eps, F(1, 2)]
q = [F(1, 4), F(1, 2), F(1, 4)]
px = normalize([v*v/u for u, v in zip(nu, q, strict=True)])
A = 1 / sum(v*v/u for u, v in zip(nu, q, strict=True))
bins, shift = 16, F(1, 19)
a, b, p = [table(nu, h, shift, bins) for h in (nu, q, px)]
un, qb, pb = [list(map(sum, zip(*h, strict=True))) for h in (a, b, p)]
assert set(un) == {F(1, bins)}
w = [pair[0] for pair in tree(un, qb)]
full, bad = [], []
for j in range(bins):
    live = [i for i in range(len(nu)) if a[i][j]]
    if len(live) > 1:
        bad.append(j)
    c = sum(b[i][j]**2 / a[i][j] for i in live) * un[j] / qb[j]**2
    full.append(w[j] / c)
    assert pb[j]*full[j] == A * qb[j]**2 * w[j] / un[j]
assert dot(pb, full) == A
assert dot(pb, w) > 10*A  # omitting the raw residual can change the result
assert sum(pb[j] for j in bad) > F(99, 100)
for mask in (bad, [1, 4, 11], [12, 13]):
    loss = sum(pb[j]*full[j] for j in mask)
    assert loss**6 <= sum(un[j] for j in mask)
    assert loss**3 <= sum(qb[j] for j in mask)
for degree, price in [(4, 6), (3, 3)]:
    assert sum(u*(v/u)**degree * y**price for u, v, y in zip(un, qb, w, strict=True)) <= 1

# Moving the short interval just past a dyadic boundary costs order one at
# shift zero. Integrate exactly by splitting at all endpoint crossings.
nu2 = [F(1, 2), eps, F(1, 2)-eps]
cuts = sorted({F(0), F(1)} | {(F(i, bins)-c) % 1 for i in range(bins)
                              for weights in (nu, nu2) for c in accumulate(weights)})


def error(r):
    return sum(abs(x-y) for x, y in zip(bin_masses(nu, q, r, bins),
                                        bin_masses(nu2, q, r, bins), strict=True))


# The trapezoid bounds the integral above by convexity between crossings.
upper = sum((y-x)*(error(x)+error(y))/2 for x, y in zip(cuts, cuts[1:]))
assert error(0) > F(9, 10)
assert 0 < upper <= 4*bins*eps
assert F(43, 1000) + F(1, 10000) < 2 * F(1, 44) / (1 + F(1, 44))**2 == F(88, 2025)
for i in range(33):
    d = F(i - 16, 16)
    c = 1 + d*d
    p_agree = ((1+d)/2)**2 + ((1-d)/2)**2
    assert 1/(2*p_agree) == 1/c and (2-p_agree)/(4*p_agree**2) <= F(3, 2)
    assert 1+3*d*d <= c**3 and 1+6*d*d+d**4 <= c**6

# The convolution K(x,y)=v[x XOR y] has uniform heated marginals but
# dependent bits. Bound logs by the odd series after a fractional change.
def log_interval(x):
    assert x > 0
    w = (x-1)/(x+1)
    partial = 2*sum(w**k / k for k in range(1, 24, 2))
    tail = 2*abs(w)**25 / (25*(1-w*w))
    return partial-tail, partial+tail


v = [F(i, 16) for i in (8, 4, 2, 2)]
assert v[0]*v[3] != v[1]*v[2]
assert all(sum(v[x]*(-1)**((x & j).bit_count()) for x in states) > 0 for j in states)
nu = [F(1, 4)]*4
actual = normalize([a*a for a in v])
paths = tree(nu, v)
g_upper = log_interval(4*dot(v, v))[1]
i_lower = sum(y*log_interval(4*y)[0] for y in actual)
mean_u = dot(actual, [cost for _, cost in paths])
assert dot(actual, [survival for survival, _ in paths]) == 1/(4*dot(v, v))
assert g_upper <= mean_u <= 6*i_lower-2*g_upper
print("CT135 exact stationary and mixed-bridge products, stopping, rotation and log test agree.")
print("Reused pin, replaced history, skipped residual and unrotated boundary detected.")

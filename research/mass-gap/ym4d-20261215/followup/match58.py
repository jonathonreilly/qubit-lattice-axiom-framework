"""MA58. Finite falsification tests. Python 3, standard library."""
from itertools import combinations, permutations, product
from collections import Counter
from fractions import Fraction as F
from math import exp, fsum, log


def radius(v):
    return max(map(abs, v))


def step(v, i):
    return tuple(x + (k == i) for k, x in enumerate(v))


def rounded(v, r):
    return tuple(round(F(r * a, radius(v))) for a in v)


def boundary_path(x, y, r):
    shared = [k for k in range(4) if x[k] == y[k] and abs(y[k]) == r]
    pivot = next(k for k in range(4) if abs(y[k]) == r)
    axes = list(range(4))
    if not shared:
        axes.remove(pivot)
        axes.insert(0, pivot)
    q = list(x)
    p = [x]
    for k in axes:
        while q[k] != y[k]:
            q[k] += 1 if q[k] < y[k] else -1
            p.append(tuple(q))
    assert p[-1] == y and all(radius(v) == r for v in p)
    return p


# At one lattice shell inspect every square, including mixed corners.
# Also test short steps across ridges. Naive coordinate order can leave the surface.
r = 4
pairs, failures, faces = set(), 0, 0
for x in product(range(-r, r + 1), repeat=4):
    for i, j in combinations(range(4), 2):
        square = [x, step(x, i), step(step(x, i), j), step(x, j)]
        if any(radius(v) > r for v in square):
            continue
        if all(radius(v) == r for v in square):
            faces += 1
            assert any(all(v[k] == x[k] for v in square) and abs(x[k]) == r
                       for k in range(4))
        if min(map(radius, square)) < r - 1:
            continue
        q = [rounded(v, r) for v in square]
        pairs.update(zip(q, q[1:] + q[:1]))
for i, j in permutations(range(4), 2):
    for signs in product((-1, 1), repeat=2):
        u, v = [0]*4, [0]*4
        u[i], u[j] = signs[0]*r, signs[1]*(r-1)
        v[i], v[j] = signs[0]*(r-1), signs[1]*r
        pairs.add((tuple(u), tuple(v)))
maximum = 0
for x, y in sorted(pairs):
    p = boundary_path(x, y, r)
    maximum = max(maximum, len(p) - 1)
    if any(radius(y[:k] + x[k:]) < r for k in range(1, 4)):
        failures += 1
assert failures > 0 and maximum <= 8
print(f"surface squares {faces}, projected and ridge pairs {len(pairs)}, "
      f"longest boundary path {maximum}, naive failures {failures}")

# A radial fan straddling a four-face corner. The face count in the
# inverse estimate is tried directly by comparing every target per sample.
r, R = 32, 8
x = (r,) * 4
targets = [z for z in product(range(r - R // 2, r + 1), repeat=4)
           if radius(z) == r]
counts = []
for k in range(1, R + 1):
    samples = Counter(rounded(tuple((R - k) * a + k * b
                                    for a, b in zip(x, z)), r)
                      for z in targets)
    counts.append(max(samples.values()))
    assert counts[-1] * k**3 <= 8 * (3 * R)**3
    assert all(radius(v) == r for v in samples)
assert counts[-1] == 1 < counts[0]
print("fan maximum target multiplicity", counts)

# Rational SU(2) holonomies around a pure-gauge square. A fractional
# power need not preserve its zero curvature, so the fourth term matters.
def multiply(a, b):
    w, x, y, z = a
    t, i, j, k = b
    return (w*t-x*i-y*j-z*k, w*i+x*t+y*k-z*j,
            w*j-x*k+y*t+z*i, w*k+x*j-y*i+z*t)


one = (1, 0, 0, 0)


def holonomy(path):
    result = one
    for a in path:
        result = multiply(result, a)
    return result


# i*j*(-k) = 1. For three purely imaginary links, all three
# half powers have denominator sqrt(2), which cancels in the norm test.
unit = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, -1), one]
assert holonomy(unit) == one
half_num = holonomy([(1,) + q[1:] for q in unit[:3]])
assert sum(v*v for v in half_num) == 8 and half_num[0]**2 < 8
print("flat square half-power quaternion numerator", half_num, "over sqrt(8)")

# A rare event can be invisible to bounded readings, even at simple
# finite-cutoff vacuum. Use exact stationary data, never sample the event.
for n in (10, 100, 1000):
    p, rho = F(1, n*n), (1 - F(1, n*n)) ** n
    cov = p*(rho+(1-rho)*p) - p*p
    assert cov < p and cov/(p*(1-p)) >= 1 - F(1, n)
print(f"rare-event covariance {float(cov):.7g}, normalized {float(rho):.7g}")


def ratio(t, gap):
    indices = range(1, 2 if gap else 4097)
    logs = [-(j - 1) * log(2) - t/j for j in indices]
    m = max(logs)
    weights = [exp(w-m) for w in logs]
    return fsum(x*exp(-1/j) for j,x in enumerate(weights, 1)) / fsum(weights)


times = (0, 100, 10000, 1000000)
late = [ratio(t, False) for t in times]
assert all(a < b for a, b in zip(late, late[1:])) and late[-1] > .999
assert all(abs(ratio(t, True) - exp(-1)) < 1e-14 for t in times)
print("unit wait ratios with tiny slow components", *(f"{q:.7f}" for q in late))

# Common refresh of two bits. On mean-zero readings the same one-step
# eigenvalue applies to every direction. Test (10) on a mixed direction.
def mixed(p):
    from math import sqrt
    rows = [(0.5 * w, (u + (y - p) / sqrt(p*(1-p))) / sqrt(2))
            for u in [-1, 1] for y, w in [(0, 1-p), (1, p)]]
    s = [1 if v >= 0 else -1 for _, v in rows]
    mean = fsum(w*z for (w,_),z in zip(rows,s))
    first = fsum(w * abs(v) for w, v in rows)
    tail = fsum(w * v*v for w, v in rows if abs(v) > 100)
    a = 0.8
    # Compute the one-step centered sign pairing via the full jump law.
    corr = fsum(w * (a * (i==j) + (1-a)*u) * (s[i]-mean)*(s[j]-mean)
                for i, (w,_) in enumerate(rows) for j, (u,_) in enumerate(rows))
    assert corr + 1e-14 >= a*first*first
    return first, tail, corr


for p in (1e-6, 1e-9, 1e-12):
    first, tail, corr = mixed(p)
    assert first > 0.7 and tail > 0.49
print(f"mixed direction L1 {first:.6f}, square tail {tail:.6f}, sign pairing {corr:.6f}")

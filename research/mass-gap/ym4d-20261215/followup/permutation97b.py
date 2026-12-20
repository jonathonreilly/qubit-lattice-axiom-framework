"""Exact finite controls for the common-period permutation obstruction.
All counts are algebraic. No draws or Wilson approximation are made.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod

m, B, n = 3, 4, 41
r, q = Q(4, 5), Q(9, 10)
# Counting orthonormal basis. The original step is r I + (1-r) 11*/n.
# Adding a stationary reset replaces r by qr, without changing the top.
ps = tuple(permutations(range(m)))
sign = tuple((-1)**sum(p[i] > p[j] for i, j in combinations(range(m), 2))
             for p in ps)
cases = {"identity": (1, 0, 0, 0, 0, 0), "permanent": (1,)*6,
         "determinant": sign, "signed": (3, -1, -2, 1, -3, 2),
         "positive": (2, 0, 1, 3, 0, 2)}
Z = 1 + (n-1)*r**B
t = q**(-B)
D = 2*m*(t-1)/Z
assert (m-1)*t/(Z+t-1) <= Q(1, 4) and D < 1 and 2*m < Z


def partitions(k, pattern=(), classes=0):
    """Canonical equality patterns and exact number of distinct assignments."""
    if len(pattern) == k:
        yield pattern, prod(range(n-classes+1, n+1))
        return
    for x in range(classes+1):
        yield from partitions(k, pattern+(x,), max(classes, x+1))


def entries(top):
    # top is the rescaled top eigenvalue of the half-arc. All other
    # half-arc eigenvalues are unchanged. top=0 deletes the Perron vector.
    off = (top-r**(B//2))/n
    return tuple((pattern, count,
                  tuple(prod(off+r**(B//2)*(pattern[i] == pattern[m+p[i]])
                             for i in range(m)) for p in ps))
                 for pattern, count in partitions(2*m))


def amplitude(table, coefficients):
    return tuple(sum(b*v for b, v in zip(coefficients, vals))
                 for _, _, vals in table)


def inner(xs, ys):
    return sum(x*y*c for x, y, c in zip(xs, ys, weights))


def tv(xs, ys):
    a, b = inner(xs, xs), inner(ys, ys)
    return sum(c*abs(x*x/a-y*y/b) for x, y, c in zip(xs, ys, weights))/2


def words(coefficients):
    # Full direct enumeration in the spectral basis. No endpoint patterns
    # or label multiplicity formula are used along this path.
    counts = [0]*(m+1)
    for word in product(range(n), repeat=m):
        outputs = {}
        for b, p in zip(coefficients, ps):
            v = (word[p[0]], word[p[1]], word[p[2]])
            outputs[v] = outputs.get(v, 0)+b
        counts[word.count(0)] += sum(c*c for c in outputs.values())
    return [a*r**(B*(m-i)) for i, a in enumerate(counts)]


original, raised, deleted = (entries(v) for v in (Q(1), q**(-B//2), Q(0)))
weights = tuple(c for _, c, _ in original)
assert sum(weights) == n**(2*m)
ratios = {}
amplitudes = {}
for label, coeff in cases.items():
    F, G, H = (amplitude(table, coeff) for table in (original, raised, deleted))
    amplitudes[label] = (F, G)
    w = words(coeff)
    boosted = [a*t**i for i, a in enumerate(w)]
    assert sum(w) == inner(F, F)
    assert sum(boosted) == inner(G, G)
    assert sum(a*q**(-i*B//2) for i, a in enumerate(w)) == inner(F, G)
    assert w[0] == inner(H, H) == inner(F, H)
    for masses, factor in ((w, Q(1)), (boosted, t)):
        vac = sum(i*a for i, a in enumerate(masses))/sum(masses)
        assert vac <= 2*m*factor/(Z-1+factor)
        assert (m-vac)/(n-1) <= 2*m*r**B/(Z-1+factor)
    J = ratios[label] = inner(G, G)/inner(F, F)
    cost = 1-1/J
    assert 0 < cost <= D
    assert tv(F, G)**2 <= 1-inner(F, G)**2/(sum(w)*sum(boosted)) <= cost
    assert tv(F, H)**2 <= 1-w[0]/sum(w) <= 2*m/Z
    if min(coeff) >= 0:
        assert all(0 <= x <= y for x, y in zip(F, G))
        assert tv(F, G) <= cost
    print(label, "norm ratio", J, "bounded by", 1/(1-D))

# AL27 ratio checked by direct averaging under the squared permanent.
F0, F1 = amplitudes["determinant"]
A0, A1 = amplitudes["permanent"]
reads = []
for F, A in ((F0, A0), (F1, A1)):
    posterior = [x/y for x, y in zip(F, A)]
    assert all(abs(a) <= 1 for a in posterior)
    reads.append(sum(c*y*y*a*a for c, y, a in zip(weights, A, posterior))
                 / inner(A, A))
    assert reads[-1] == inner(F, F)/inner(A, A)
    # Copying the first matching's sign would give identically one.
    assert reads[-1] < 1
assert 1-D <= reads[1]/reads[0] == ratios["determinant"]/ratios["permanent"] <= 1/(1-D)
# Dropping cross terms gives the same ratio for every choice. The exact
# norms distinguish the signs. Normalizing boosted amplitudes at old mass
# would also give a non-probability.
assert ratios["determinant"] != ratios["permanent"]
assert inner(A1, A1)/inner(A0, A0) > 1
print("determinant/permanent means", *reads)
print("Exact controls reject copied signs, missing cross terms and old normalization.")

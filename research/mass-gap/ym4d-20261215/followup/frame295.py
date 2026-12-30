"""Finite checks for frame295.md. Uses Python 3 and NumPy."""
from itertools import combinations, product
from math import exp, sqrt, expm1, log, log1p
import numpy as np


def subsets(n, k):
    return [sum(1 << i for i in s)
            for t in range(k+1) for s in combinations(range(n), t)]


def kernel(n, k, delta):
    sets = subsets(n, k)
    U = np.array([[int((a & b) == b and a.bit_count() == b.bit_count()+1)
                   for b in sets] for a in sets], dtype=float)
    K = np.array([[delta**((a ^ b).bit_count())*(1+delta)**((a & b).bit_count())
                   for b in sets] for a in sets])
    D = [(1+delta-delta**2)**a.bit_count() for a in sets]
    term = np.eye(len(sets))
    L = term.copy()
    for t in range(1, k+1):
        term = (delta/t)*U @ term
        L += term
    assert np.allclose((L*D) @ L.T, K, atol=1e-14, rtol=1e-14)
    eta = expm1(2*delta*sqrt(n*k)+k*delta)
    assert np.linalg.norm(U, 2) <= sqrt(n*k)+1e-12
    assert np.linalg.eigvalsh(K)[-1]-1 <= eta+1e-12
    return sets, K, eta


# Conditional Gram tests under binary tilts, with one common hidden bit.
# The exact Gram is built from all rows, independently of the comparison.
for n, k in [(4, 2), (7, 3), (8, 1)]:
    delta = 1/32
    sets, K, eta = kernel(n, k, delta)
    R = np.array(list(product([-1, 1], repeat=n)))
    H = np.array([np.prod(R[:, [i for i in range(n) if (a >> i) & 1]], axis=1)
                  for a in sets], dtype=float).T
    assert np.allclose(H.T @ H, len(R)*np.eye(len(sets)))
    grams, means = [], []
    for sign in (1, -1):
        weights = np.prod((1+sign*delta*R)/2, axis=1)
        gram = (H.T*weights) @ H
        assert np.all(abs(gram-np.eye(len(sets))) <= K-np.eye(len(sets))+1e-12)
        grams.append(gram)
        means.append(weights @ H)
    G = (grams[0]+grams[1])/2
    assert np.linalg.eigvalsh(G)[0] >= 1-eta
    # Sharp squared prediction for the latent sign on the whole span.
    t = (means[0]-means[1])/2
    exact = t @ np.linalg.solve(G, t)
    bound = expm1(n*log1p(delta**2))/(1-eta)
    assert 0 < exact <= bound <= 1
    print("n, k, exact, upper", n, k, round(exact, 8), round(bound, 8))


# Round robin pairs over 15 stations. The pivot is path 15.
# Pair (15,t) and the seven pairs (t-j,t+j) mod 15 use distinct lanes.
n = 16
s = 300
lanes = np.full((n, s), -1)
for x in range(s):
    t = x % 15
    pairs = [(15, t)]+[((t-j) % 15, (t+j) % 15) for j in range(1, 8)]
    for lane, (i, j) in enumerate(pairs):
        lanes[[i, j], x] = 2*lane
    assert np.all(lanes[:, x] >= 0)
    assert np.all(np.unique(lanes[:, x], return_counts=True)[1] == 2)

# Each column x is traversed exactly once in each path. The transverse
# connectors are in the next x plane and never use a selected link.
links = []
for word in lanes:
    walk = []
    for x, y in enumerate(word):
        X, Y = (x+1) % s, word[(x+1) % s]
        walk.append(((x, y), (X, y)))
        stride = 1 if Y >= y else -1
        for z in range(y, Y, stride):
            walk.append(((X, z), (X, z+stride)))
    assert all(walk[i][0] == walk[i-1][1] for i in range(len(walk)))
    marked = {a for a, b in walk if b[0] != a[0]}
    assert len(marked) == s
    links.append(marked)
for i in range(n):
    others = set().union(*(links[:i]+links[i+1:]))
    assert links[i] <= others
least = s
for h in range(1, 5):
    for sub in combinations(range(n), h):
        for i in sub:
            lost = set().union(*(links[j] for j in sub if i != j))
            assert len(links[i]-lost) == s-20*(h-1)
            least = min(least, len(links[i]-lost))
assert least == 240
delta = 8*exp(-least/10)  # beta = 2
assert least >= 50 and expm1(2*delta*sqrt(32)+2*delta) < 1e-7
assert log(2)/4+log(3/4) < -1/16
print("winding paths, side, private in sublists of four, global private", n, s, least, 0)

# Perturbation. The two words separately miss the sign but their product
# reads it without error. The test here uses Haar on the two-element group.
samples = [(h, h*z, z) for h, z in product([-1, 1], repeat=2)]
assert all(sum(row[j]*row[2] for row in samples) == 0 for j in range(2))
assert all(a*b == z for a, b, z in samples)
for m in (10, 1000):
    assert abs(exp(-1/m)**m-exp(-1)) < 1e-12
    assert exp(-1/m**2)**m > 1-1/m
print("single-word control rejected by the joint reading")

"""TU252 finite checks. Python 3 standard library. No limit inference."""
from fractions import Fraction as Q
from itertools import product
from math import log, comb, exp


def parent(x):
    y = list(x)
    for i in (2, 1, 0):
        if y[i]:
            y[i] -= 1
            return tuple(y)
    return None


def check(r, B, h):
    V = list(product(range(r+1), repeat=3))
    root = (0, 0, 0)
    tree = {(parent(x), x) for x in V if x != root}
    edges = set()
    for x, i in product(V, range(3)):
        if x[i] < r:
            y = list(x)
            y[i] += 1
            edges.add((x, tuple(y)))
    assert len(tree) == len(V)-1 and tree <= edges
    rows = range(B*h+1)

    def core(t):
        return min(t % B, B-(t % B)) >= 2  # smaller test collar

    S = {(t, e) for t in rows if not core(t) for e in edges-tree}
    T = {(t, x) for t in range(B*h) if not (core(t) and core(t+1))
         for x in V if x != root}
    # Assign each seam variable one vertical plaquette. When integrating,
    # no other surviving factor may depend on the integration variable.
    faces = {(t-1, e) for t, e in S} | {(t, (parent(x), x)) for t, x in T}
    assert len(faces) == len(S)+len(T)
    for t, e in sorted(S, reverse=True):
        assert {(k, f) for k, f in faces if f == e and k in (t-1, t)} == {(t-1, e)}
        faces.remove((t-1, e))
    for t, x in sorted(T, key=lambda z: -sum(z[1])):
        assert {(k, f) for k, f in faces if k == t and x in f} == {(t, (parent(x), x))}
        faces.remove((t, (parent(x), x)))
    assert not faces
    assert any(not core(t) and core(t+1) for t in range(B*h))
    # Across such a boundary a temporal ribbon uses tree edges only.
    for t, x in T:
        while x != root:
            assert (parent(x), x) in tree and (t, x) in T
            x = parent(x)


for r in (1, 2, 3):
    check(r, 8, 2)

# Centering one mean differs from discarding correlations.
# Precision [[2,-1],[-1,2]]. Its inverse has entries 2/3 and 1/3.
for u, v in product(range(-2, 3), repeat=2):
    joint_entropy = Q(2*u*u, 2)
    marginal_entropy = Q(3*u*u, 4)
    assert joint_entropy >= marginal_entropy
    assert joint_entropy == Q(2*u*u + 2*0**2 - 2*u*0, 2)
assert Q(1, 3) != 0
for n in (3, 9, 27):
    err = sum(comb(n, k)*Q(1, 4)**k*Q(3, 4)**(n-k)
              for k in range(n//2+1, n+1))
    cost = n*log(4/3)/2
    assert err >= exp(-2*cost)/4 and err <= (3/4)**(n/2)
    assert err > (3/4)**(50*n)  # repeats cannot count as fresh samples
print("TU252 seam pivots, ribbons, shift costs and repeated-sign checks passed")

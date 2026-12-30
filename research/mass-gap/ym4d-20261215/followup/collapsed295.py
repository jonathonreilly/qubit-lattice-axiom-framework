"""Finite checks for collapsed295.md. Run with Python 3 and NumPy."""
from itertools import product
from math import exp, log
import numpy as np

# Period two keeps both positive links between each neighboring pair.
V = range(4)
E = [(i, i ^ d) for i in V for d in (1, 2)]
spins = np.array(list(product((1, -1), repeat=4)), dtype=int)
broken = sum((spins[:, i] != spins[:, j]).astype(int) for i, j in E)
assert sorted(broken) == [0]*2 + [4]*12 + [8]*2
d = (spins[:, None, :] != spins[None, :, :]).sum(axis=2)
powers = (broken[:, None]+broken[None, :])//2 + d
B = broken == 0
assert sorted(powers[B][:, B].ravel()) == [0, 0, 4, 4]
assert powers[B][:, ~B].min() == 3 and powers[~B][:, ~B].min() == 4

# A bit set means a negative gauge link. Build all gauge orbits by hand.
def gauge(g):
    return sum((((g >> i) ^ (g >> j)) & 1) << e for e, (i, j) in enumerate(E))


def read(r, links):
    return sum((r >> j) & 1 for j in links) % 2


def area(r):
    return sum(read(r, [2*i, 2*(i ^ 1)+1, 2*(i ^ 2), 2*i+1]) for i in V)


def winding(r):
    return read(r, [0, 2]), read(r, [1, 5])


G = {gauge(g) for g in range(16)}
O = sorted({min(r ^ g for g in G) for r in range(256)})
assert len(G) == 8 and len(O) == 32
for r, g in product(O, G):
    assert (area(r), winding(r)) == (area(r ^ g), winding(r ^ g))
a = np.array([area(r) for r in O])
F = a == 0
assert F.sum() == 4 and a[~F].min() == 2
W = [winding(r) for r in O if area(r) == 0]
assert len(set(W)) == 4
adj = np.array([[sum(i != j for i, j in zip(x, y)) == 1 for y in W] for x in W])
p = np.array([[[(area(r)+area(s))//2+(r ^ s ^ g).bit_count()
                for g in G] for s in O] for r in O])
pp = p[F][:, F]
assert np.array_equal((pp == 0).sum(axis=2), np.eye(4))
assert not (pp == 1).any()
assert np.array_equal((pp == 2).sum(axis=2), 2*adj)
assert p[F][:, ~F].min() == p[~F][:, ~F].min() == 2

# Check powers using the actual stationary laws. The two factors are small.
def scan(r):
    z = 1.0/r
    T = z**powers
    H = (z**p).sum(axis=2)
    assert np.allclose(H, H.T)
    s, U = np.linalg.eigh(T)
    b = np.linalg.eigvalsh(H)
    assert min(s[0], b[0]) > 0
    s, b = s/s[-1], b/b[-1]
    assert s[-3] < 4*z**4 and b[-2] < s[-2]
    full = np.sort(np.outer(s, b).ravel())
    assert full[-2] == s[-2] and full[-3] == b[-2]
    psi = abs(U[:, -1])
    x = psi*spins[:, 0]
    delta = x - psi*spins[:, 1]
    odd = U[:, -2]*np.sign(U[:, -2] @ x)
    assert np.linalg.norm(odd-x) < 8*z**3
    assert np.linalg.norm(U[:, -2:].T @ delta) < 1e-11
    weights = (U[:, :-2].T @ delta)**2
    price = weights @ ((1+s[:-2])/(1-s[:-2]))
    h = r**3
    # Check the resolvent majorant against the exact finite sum.
    v = s[:-2]
    total = weights @ ((1+v)/(1-v) - 2*v*(1-v**h)/(h*(1-v)**2))
    assert 0 < total < price
    energy = (U.T @ x)**2 @ (1-s)
    # m = z^-4 and M/m = 1/8. Both k = M^2 costs use the true energy.
    M = r**4//8
    assert s[-2]**(2*M) > 0.5 and h <= M
    row_cost = h*energy + M*M*price/h
    avg_cost = M*price
    return np.array([(1-s[-2])/z**4, (1-b[-2])/z**2,
                     psi[~B] @ psi[~B]/z**6, price/z**6,
                     row_cost, avg_cost, -r**4*log(s[-2]), -r**3*log(s[-2])])


rows = np.array([scan(r) for r in (8, 16, 32, 64)])
assert np.allclose(rows[-1, :4], [2, 4, 4, 8], rtol=0.003)
assert np.all(np.diff(rows[:, [4, 5, 7]], axis=0) < 0)
assert abs(rows[-1, 6] - 2) < 0.003 and rows[-1, 7] < 0.04
print("r, scaled spin and gauge gaps, defect, price, two costs, gapped and collapsing energies")
for r, row in zip((8, 16, 32, 64), rows):
    print(r, np.round(row, 7))

# Delete all spatial Ising couplings. Each spin is now an independent
# two-state Markov chain and the disagreement keeps a slow component.
for r in (8, 16, 32):
    z = 1.0/r
    T = z**d
    v = (spins[:, 0]-spins[:, 1])/4
    rho = (1-z)/(1+z)
    assert np.allclose(T @ v / T[0].sum(), rho*v)
    price = (v @ v) * (1+rho)/(1-rho)
    assert abs(price-2*r) < 1e-10
    assert price > 100*z**6
    assert abs(r*log(rho)+2) < 0.02
    assert exp(2*r*log(rho)) < 0.02
print("Independent-spin perturbation rejects the small disagreement cost.")

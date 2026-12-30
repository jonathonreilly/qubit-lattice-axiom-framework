"""Finite diagnostics for CS281. Python 3 with NumPy. No Wilson heat inferred."""
import itertools
from fractions import Fraction as F
import numpy as np

# Rigorous sign of the threshold with 3.14159 < pi < 22/7.
lo, hi = F(314159, 100000), F(22, 7)
x = lo / 10
gamma_lo = 10 * (x*x/2 - x**4/24)
assert (8 + 2*gamma_lo)*11 > F(333, 100)*3*hi**2
assert 8*11 < 9*lo**2

# Exhaust the two-step prism signs. Flipping one row endpoint
# changes the two spatial halves and the outgoing twist together.
for signs in itertools.product((-1, 1), repeat=4):
    if np.prod(signs) == 1:
        continue
    for samples in (0, 1, 2, 3):
        rng = np.random.default_rng(samples)
        rows = rng.normal(size=(3, 4, 4))
        rows /= np.linalg.norm(rows, axis=-1, keepdims=True)

        def mul(q, r):
            a, u = q[0], q[1:]
            b, v = r[0], r[1:]
            return np.r_[a*b - u@v, a*v+b*u+np.cross(u, v)]

        def angle(t):
            return np.arccos(np.clip(t, -1, 1))

        def loop(row):
            return mul(mul(row[0], row[1]), mul(row[2], row[3]))[0]

        lower = (rows[0]*rows[1]).sum(axis=1)
        upper = np.array(signs)*(rows[1]*rows[2]).sum(axis=1)
        cosines = np.r_[lower, upper, loop(rows[0]), loop(rows[2])]
        assert angle(cosines).sum() >= np.pi-1e-12
        assert (1-cosines).sum() >= 10*(1-np.cos(np.pi/10))-1e-12
        assert abs(loop(rows[1])+loop(rows[1]*np.array(signs)[:, None])) < 1e-12

# Positive matrix with sign-invariant crossing and asymmetric row weights.
# These checks would fail if one moved a projection inside the half period.
n, a = 8, 4
U = [np.eye(n)[np.arange(n) ^ i] for i in range(n)]
C = sum(0.4**i.bit_count()*u for i, u in enumerate(U))
D = np.diag([0.2, 0.9, 0.8, 0.3, 0.7, 0.6, 0.4, 1.0])
T = D@C@D
T /= np.linalg.norm(T, 2)
half = np.linalg.matrix_power(T, a//2)
G = half@half
Z = np.trace(G@G)
B = [half@u@half for u in U]
H = range(4)  # One residual bit
errors, wrong, reads = [], [], []
for k in H:
    P = sum((-1)**((k & i).bit_count())*U[i] for i in H)/len(H)
    A = len(H)*half@P@half
    L = P@G@P
    np.testing.assert_allclose(np.linalg.eigvalsh(A),
                               len(H)*np.linalg.eigvalsh(L), atol=1e-12)
    error = np.linalg.norm(A-G)**2
    read = np.linalg.norm(L, 2)**2/np.trace(L@L)
    assert abs(read-1/Z) <= 4*np.sqrt(error/Z)+1e-12
    errors.append(error)
    wrong.append(np.linalg.norm(L-np.linalg.matrix_power(P@T@P, a)))
    reads.append(read)
assert max(wrong) > 1e-3 and np.ptp(reads) > 1e-3
np.testing.assert_allclose(np.mean(errors), sum(np.linalg.norm(B[i])**2 for i in H if i))
for i in H:
    np.testing.assert_allclose(np.linalg.norm(B[i])**2, np.trace(G@U[i]@G@U[i]))
# Inverse heat of an appended sector is stationary-mass independent.
for p in (1e-9, 0.5):
    v = np.sqrt([p, 1-p])
    for d in (1, np.exp(-1e-6), np.exp(-1)):
        S = d*np.eye(2)+(1-d)*np.outer(v, v)
        W = np.kron(L, np.linalg.matrix_power(S, a))
        np.testing.assert_allclose(np.linalg.norm(W, 2)**2/np.trace(W@W),
                                   read/(1+d**(2*a)))
print("CS281 finite diagnostics passed")

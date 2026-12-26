"""Finite diagnostics for DG193. Python 3, NumPy. No Wilson limit."""
from itertools import product
import numpy as np

power = np.linalg.matrix_power
H, r, g = 64, 8, 16
# Two spins per row. A time crossing and a shared spatial potential.
rows = np.array(list(product([-1, 1], repeat=2)), dtype=float)
half = 0.17 * rows.prod(axis=1)
T = np.exp(1.85 * rows @ rows.T + half[:, None] + half[None, :])
T /= np.linalg.eigvalsh(T)[-1]
Z = np.trace(power(T, H))
f = 0.71 * rows.T
pinrow = power(T, r) * power(T, H-r).T / Z
p1 = (pinrow @ f[0]) / pinrow.sum(1)
P = [p1[:, None] * np.ones((1, len(rows)))]
p2 = np.zeros_like(pinrow)
for s in (-1, 1):
    likelihood = (1 + s * f[0]) / 2
    post = pinrow * likelihood
    p2 += ((post @ f[1]) / post.sum(1))[:, None] * likelihood
P.append(p2)
triple = np.einsum("xy,yz,zx->xyz", power(T, r), power(T, g),
                   power(T, H-r-g)) / Z
ind = triple.sum(2)[:, :, None] * triple.sum(1)[:, None, :]
ind /= triple.sum((1, 2))[:, None, None]
Q = np.sum(triple * np.log(triple / ind))
q = min(1.0, 2 * Q / len(P))
assert 0 < q < 1 and np.max(abs(p2 - p2[:, :1])) > 1e-5

def ret(M, U, span, gap):
    return np.trace(M @ power(U, gap) @ M.T @ power(U, H-2*span-gap)) / np.trace(power(U, H))

def residual(t):
    law = np.einsum("xy,yz,zx->xyz", power(T, r), power(T, t),
                    power(T, H-r-t)) / Z
    for direction in (0, 1):
        mixed, square = 0.0, 0.0
        for i in range(len(P)):
            D = f[i][None, :] - P[i]
            mixed += np.einsum("xyz,xy,z->", law, D, f[i ^ direction]) / 2
            square += ret(D * power(T, r), T, r, 2*t) / 2
        assert mixed**2 <= square + 1e-12
        assert square <= q**(t/g) + 1e-12
for t in range(1, g+1):
    residual(t)

A, N, w = 8, 4, 2
def delta(M, U):
    return ret(M, U, w, 2*A-w) - ret(M, U, w, 3*A-w)
U = np.kron(T, T)
B = power(T, w)
X, Y = np.diag(f[0]), np.diag(f[1])
insertions = [(X @ B - B @ X) / 2, (Y @ B + B @ Y) / 2, X @ B @ X]
for M in insertions:
    for J in insertions:
        W = (np.kron(M, M) + np.kron(J, J)) / 2
        assert delta(W, U) + 1e-13 >= delta(M, T)**2 / 4
# A minus sign instead of a plus can cancel exactly.
M = insertions[1]
bad = (np.kron(M, M) - np.kron(M, M)) / 2
assert delta(bad, U) < delta(M, T)**2 / 4 - 1e-8
M = X @ B
even, odd = (M + M.T) / 2, (M - M.T) / 2
assert delta(M, T) <= 4*(delta(even, T) + delta(odd, T)) + A/(H-3*A-w)

def gram(C):
    b = 2*A//N
    def K(d):
        return (C(A+d,A-d) + C(A-d,A+d)) / 2
    entries = [[K((i-k)*b) for k in range(N+1)] for i in range(N+1)]
    eps = max(0., -np.linalg.eigvalsh(entries)[0])
    J = K(0)-K(b)
    drop = C(2*A, 0) - C(3*A, 0)
    assert K(0)+eps-K(2*A) <= N*N*(J+eps)+1e-12
    assert drop <= 2*N*N*(J+eps)+1e-12
    return eps, J, drop
# Physical lattice Green function on an unequal two-dimensional torus.
p = 2*np.pi*np.arange(H)[:, None]/H
k = 2*np.pi*np.arange(96)[None, :]/96
G = np.fft.ifft2(1/(.01 + 4 - 2*np.cos(p) - 2*np.cos(k))).real
gram(lambda t, x: G[t % H, x % 96] / G[0, 0])
# Same axial rate in both directions. Omitting the diagonal cost fails.
eps, J, drop = gram(lambda t, x: np.exp(-.04*(abs(t)+abs(x))))
assert eps > 0 and drop > 2*N*N*J+1e-4
eps, J, drop = gram(lambda t, x: np.exp(-.04*abs(t)-.10*abs(x)))
assert J < -1e-4 and eps > 0
assert gram(lambda t, x: 1.)[-1] == 0
print("DG193 finite residual, paired transfer and diagonal controls passed")

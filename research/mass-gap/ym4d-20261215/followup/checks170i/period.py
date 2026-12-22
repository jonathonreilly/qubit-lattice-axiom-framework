"""PC/SK controls on a finite projected transfer, without Wilson claims."""
from itertools import product
from resource import RUSAGE_SELF, getrusage
import numpy as np

rng = np.random.default_rng(17003)
x = np.array(list(product((-1., 1.), repeat=6)))
n = len(x)
C = np.exp(0.39 * x @ x.T)
D = np.exp(0.27 * np.sum(x * np.roll(x, 1, axis=1), axis=1))
T0 = D[:, None] * C * D
P = (np.eye(n) + np.eye(n)[::-1])/2
T = T0 @ P
T /= np.linalg.eigvalsh(T)[-1]
assert np.linalg.matrix_rank(T) == n//2
errs = []


def check(a, b):
    err = np.max(np.abs(a-b))/max(1., np.max(np.abs(b)))
    errs.append(err)
    assert err < 2.e-11, err


def K(j):
    return np.linalg.matrix_power(T, j)


def Z(j):
    return np.trace(K(j))


def kl(p, q):
    return np.sum(p*np.log(p/q))


a, b = 4, 6
A, B = K(a), K(b)
Q, minus, plus = A*B/Z(a+b), A*A/Z(2*a), B*B/Z(2*b)
curvature = np.log(Z(2*a)*Z(2*b)/Z(a+b)**2)
dm, dp = kl(Q, minus), kl(Q, plus)
check(dm+dp, curvature)
check(np.sum(np.sqrt(minus*plus)), np.exp(-curvature/2))
assert 0 < min(dm, dp) < curvature

# Two-link test. A common reversal of all six spins is projected out.
H = rng.normal(size=(4, 4))/5
p = np.array(list(product((-1., 1.), repeat=2)))
small = np.exp(.39*p@p.T)
J = np.linalg.solve(small, H @ small)


def local(m, i):
    idx = (x[:, i] > 0)*2+(x[:, i+1] > 0)
    ids = np.delete(x, [i, i+1], axis=1)
    lift = m[idx[:, None], idx]*(ids[:, None, :]==ids).all(axis=2)
    return (lift+lift[::-1, ::-1])/2


def operators(i):
    U = D[:, None]*local(H, i)/D
    W = local(J, i)*D/D[:, None]
    check(U @ T, T @ W)
    L = W-U
    check(T @ L.T, T @ W.T-W.T @ T)
    return U, L


ops = [operators(0), operators(3)]


def skew(M, i):
    U, L = ops[i]
    return (U @ M @ L.T - U.T @ M @ L)/2


U, L = ops[0]
W = U+L
wrong = np.linalg.norm(T @ L.T - (U.T @ T-T @ U.T))
assert wrong > 0.01
F = -2*np.sum(B*skew(A, 0))/Z(a+b)
check(2*np.sum(A*skew(B, 1))/Z(a+b), F)


def c(t):
    return np.trace(L @ K(t) @ L.T @ K(a+b-t))/Z(a+b)


check(F, c(a)+c(a+1))
assert F >= c(a) > 1.e-12
assert c(4)**2 <= c(3)*c(5)*(1+1.e-12)
values, basis = np.linalg.eigh(T)
r = values > 1.e-12
ev = values[r]
M = basis[:, r].T @ L @ basis[:, r]
check(F, np.sum(M**2*ev[:, None]**b*ev**a*(1+ev/ev[:, None]))/Z(a+b))
for k in range(3):
    check(c(2+k), np.trace((L@T)@K(k)@(T@L.T)@K(a+b-2-k))/Z(a+b))

# Hold the seam choices and interior rows fixed, retaining both endpoint
# half weights. The two changed pairs have at least one idle spin between.
h = .02
g = np.outer(T0[:, 5], T0[21, :])
first = g+h*skew(g, 0)
full = first+h*skew(first, 1)
check(full, first*(1+h*skew(g, 1)/g))
# Projection of the whole interior first generally loses the factorization.
ma = A+h*skew(A, 0)
miss = np.max(np.abs(ma+h*skew(ma, 1)-ma*(1+h*skew(A, 1)/A)))
assert miss > 1.e-12
print("D minus/plus, curvature", dm, dp, curvature)
print("F, c(a), c(a+1)", F, c(a), c(a+1))
print("wrong adjoint norm, premature averaging error", wrong, miss)
print("checks, largest scaled error", len(errs), max(errs))
print("maxrss (platform units)", getrusage(RUSAGE_SELF).ru_maxrss)

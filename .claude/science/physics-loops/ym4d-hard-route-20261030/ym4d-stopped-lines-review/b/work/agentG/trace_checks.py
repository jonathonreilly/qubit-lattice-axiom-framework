# Sanity checks on random small matrices of the trace inequalities
# (472) max-placement bound, product over slots, (544) left and right, and the
# factor-16 pressure argument of Theorem 212 is not tested here.
import numpy as np
rng = np.random.default_rng(539)

def fpow(w, V, s):
    return (V * (w ** s)) @ V.conj().T

def schatten_pow(A, p):
    return np.sum(np.linalg.svd(A, compute_uv=False) ** p)

def rand_pos_kernel(n):
    # positive semidefinite AND entrywise nonnegative, like a transfer kernel
    A = rng.random((n, n)) ** rng.integers(1, 6)
    T = A @ A.T
    w, V = np.linalg.eigh(T)
    w = np.clip(w, 0, None)
    T = T / w.max()
    return T

worst472 = 0.0; worst_prod = 0.0; worst544a = 0.0; worst544b = 0.0
for trial in range(4000):
    n = int(rng.integers(2, 7))
    T = rand_pos_kernel(n)
    w, V = np.linalg.eigh(T); w = np.clip(w, 1e-14, None)
    # slab kernel of width v with a test in [0,1] : T^{v1} diag(h1) T^{v2} diag(h2) T^{v3}
    def slab(v):
        cuts = sorted(rng.integers(1, v, size=2)) if v > 2 else [1, 1]
        h1 = rng.random(n) ** 3; h2 = rng.random(n) ** 3
        return fpow(w, V, cuts[0]) @ np.diag(h1) @ fpow(w, V, cuts[1] - cuts[0]) @ np.diag(h2) @ fpow(w, V, v - cuts[1])
    v = int(rng.integers(3, 6))
    p = 2 * int(rng.integers(1, 4))
    L = p * v + int(rng.integers(1, 3 * p))
    u = L / p - v
    Z = np.sum(w ** L)
    def Hp(B):
        BB = B @ B.conj().T; Bb = B.conj().T @ B
        a = np.trace(fpow(w, V, L - p * v) @ np.linalg.matrix_power(BB, p // 2)).real
        b = np.trace(fpow(w, V, L - p * v) @ np.linalg.matrix_power(Bb, p // 2)).real
        return (max(a, b) / Z) ** (1 / p)
    Bs = [slab(v) if rng.random() < 0.7 else fpow(w, V, v) for _ in range(p)]
    rs = rng.random(p) * u
    prod = np.eye(n); bound = 1.0
    for B, r in zip(Bs, rs):
        K = fpow(w, V, r) @ B @ fpow(w, V, u - r)
        lhs = (schatten_pow(K, p) / Z) ** (1 / p)
        h = Hp(B)
        worst472 = max(worst472, lhs / h)
        prod = prod @ K; bound *= h
    worst_prod = max(worst_prod, (np.trace(prod).real / Z) / bound)
    # (544)
    a = v; L2 = 2 * a * int(rng.integers(1, 4)) + int(rng.integers(0, 2 * a))
    m = L2 // (2 * a); r = L2 - 2 * m * a
    W = slab(a); WW = W.conj().T @ W
    Z2 = np.sum(w ** L2)
    left = (np.trace(W @ fpow(w, V, L2 - a)).real / Z2) ** (2 * m)
    mid = np.trace(np.linalg.matrix_power(WW, m) @ fpow(w, V, r)).real
    right = np.trace(WW).real ** m * w.max() ** r
    worst544a = max(worst544a, left / (mid / Z2))
    worst544b = max(worst544b, mid / right)
print("max ratio (472) lhs/rhs      :", worst472)
print("max ratio slot product/bound :", worst_prod)
print("max ratio (544) left         :", worst544a)
print("max ratio (544) right        :", worst544b)

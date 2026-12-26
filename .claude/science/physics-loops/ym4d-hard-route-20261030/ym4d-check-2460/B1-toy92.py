# Guide only (not a proof step): 1D analogue of (92).
# Ring of length r, reflection-positive nearest-neighbour model with PSD symmetric transfer T.
# H0 = product of site functions h_j(s_j), j=0..w, w=n/2, values in [0,1].
# Claim analogue: E_r H0 <= exp(A(n)) * (E_n H0)^(1/2),  A(n) = log Z(n) - n log lambda_0.
import numpy as np
rng = np.random.default_rng(12345)
worst = -1e9
ntest = 0
for trial in range(4000):
    q = rng.integers(2, 6)
    B = rng.random((q, q)) + 0.05
    T = B @ B.T                      # PSD, entrywise positive, symmetric
    n = 2 * rng.integers(1, 5)       # even reference length
    w = n // 2
    r = int(n + 2 * rng.integers(0, 9))   # even, >= n
    hs = [rng.random(q) ** rng.integers(1, 6) for _ in range(w + 1)]
    def expect(length):
        # insert diag(h_j) at sites 0..w on a ring of the given length
        M = np.eye(q)
        for j in range(w + 1):
            M = M @ np.diag(hs[j])
            if j < w:
                M = M @ T
        M = M @ np.linalg.matrix_power(T, length - w)
        Z = np.trace(np.linalg.matrix_power(T, length))
        return np.trace(M) / Z
    lam0 = np.linalg.eigvalsh(T)[-1]
    A = np.log(np.trace(np.linalg.matrix_power(T, n))) - n * np.log(lam0)
    lhs = expect(r)
    rhs = np.exp(A) * expect(n) ** 0.5
    worst = max(worst, np.log(lhs) - np.log(rhs))
    ntest += 1
print("tests", ntest, "max log(lhs/rhs) =", worst, "(claim: <= 0)")

"""ST43 deterministic checks of spectral algebra, including indefinite kernels."""
import numpy as np
from numpy.linalg import eigvalsh, matrix_power, svd

def norm(a, p):
    return np.linalg.norm(svd(a, compute_uv=False), ord=p)

rng = np.random.default_rng(23983013)
max_ratio = [0.0] * 3
cases = 0
for n in [2, 3, 6, 11]:
    for _ in range(4):
        raw = rng.uniform(size=(n, n))
        k = (raw + raw.T) / (2*n)
        h = rng.uniform(size=(n, n))
        h -= h.T.copy()
        for u in [0.01, 0.18, 0.6]:
            a = k * np.exp(u*h)
            b = k * np.sinh(u*h)
            e = k * (np.cosh(u*h)-1)
            s = k @ k
            l = k @ b + b @ k
            dil = np.block([[s, -l], [l, -s]])
            assert np.allclose(eigvalsh(dil)[n:], np.sort(svd(s+l, compute_uv=False)))
            for N in [4, 6, 8, 10, 12]:
                p = N//2
                z = norm(k, N)
                v, w = norm(b, N)/z, norm(e, N)/z
                factor = 1 + 8*v*v + 2*w + (v+w)**2
                rn = norm(s+l, p)
                assert rn**2 <= rn*norm(s, p)+2*norm(l, p)**2+1e-12
                pair = norm(a @ a, p)/(factor*z*z)
                hs = norm(matrix_power(a, p), 2)/(z**p * factor**(p//2) * np.exp(u*(p%2)))
                tr = max(np.trace(matrix_power(a, m) @ matrix_power(k, N-m)) /
                         (z**N * factor**(m//2) * np.exp(u*(m%2))) for m in range(1,N+1))
                for i, val in enumerate((pair, hs, tr)):
                    max_ratio[i] = max(max_ratio[i], val)
                    assert val <= 1+1e-10
                cases += 1
print("cases", cases, "largest pair, HS and trace ratios", *(f"{v:.10f}" for v in max_ratio))
u, N = 0.01, 1000
a = np.array([[0, np.exp(u)], [np.exp(-u), 0]])
assert np.allclose(a @ a, np.eye(2))
ratio = norm(a, N)/(2**(1/N))
assert np.isclose(ratio, np.cosh(N*u)**(1/N))
assert ratio > np.exp(10*u*u)
print("bipartite single ratio", f"{ratio:.10f}", "paired identity residual",
      f"{np.max(np.abs(a @ a - np.eye(2))):.1e}")

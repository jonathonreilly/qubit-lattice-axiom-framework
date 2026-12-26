# GUIDE ONLY (floating point). Tests the decomposition (i)-(iv) and bound (1) of the centered trace estimate
# on random positive transfers with repeated eigenvalues and random complex non-diagonal slab operators.
import numpy as np, sys
rng = np.random.default_rng(2274)
worst = {"(iii)":0, "(iv)":0, "(1)":0, "id":0}
trials = 0
for t in range(4000):
    dim = rng.integers(2, 9)
    # spectrum: top 1, excited in [0, smax], with forced multiplicities
    smax = rng.uniform(0.05, 0.98)
    base = rng.uniform(0, smax, size=rng.integers(1, dim))
    ex = np.concatenate([base, rng.choice(base, size=dim-1-len(base))]) if dim-1 > len(base) else base[:dim-1]
    r = np.concatenate([[1.0], ex])
    U, _ = np.linalg.qr(rng.normal(size=(dim,dim)) + 1j*rng.normal(size=(dim,dim)))
    T = lambda s: (U * r**s) @ U.conj().T
    Om = U[:,0]; Pperp = np.eye(dim) - np.outer(Om, Om.conj())
    w = int(rng.integers(1,4)); g0 = int(rng.integers(1,5)); j = int(rng.integers(0,6)); h0 = int(rng.integers(1,5)); hp = int(rng.integers(1,5))
    g = g0 + j; n = 4*w + 2*g + h0 + hp; gp = n - 2*w - g
    Z = np.trace(T(n)).real; S = Z - 1; theta = S/Z
    rho = r[1:].max()
    BW = rng.normal(size=(dim,dim)) + 1j*rng.normal(size=(dim,dim))
    M = np.trace(BW @ T(n-w)) / Z
    B = BW - M*T(w)
    Q = B.conj().T @ T(g) @ B
    F = np.trace(Q @ T(gp)).real / Z
    Q0 = B.conj().T @ T(g0) @ B
    R0 = np.trace(Q0 @ T(n-2*w-g0)).real / Z
    F4 = np.trace(Q @ T(h0) @ Q @ T(hp)).real / Z
    L = np.trace(Q @ T(gp) @ Pperp).real
    x = Om.conj() @ B @ Om
    # identity check: Z F = <Om,Q Om> + L
    worst["id"] = max(worst["id"], abs(Z*F - ((Om.conj() @ Q @ Om).real + L)))
    worst["(iii)"] = max(worst["(iii)"], L / np.sqrt(S*Z*F4) if S*Z*F4 > 0 else 0)
    worst["(iv)"] = max(worst["(iv)"], abs(x)**2 / (L*S) if L*S > 0 else 0)
    rhs = rho**j * R0 + (1+S)*np.sqrt(theta)*np.sqrt(F4)
    worst["(1)"] = max(worst["(1)"], F / rhs)
    trials += 1
print("trials", trials)
for k,v in worst.items(): print(k, "worst ratio (must be <= 1; id = abs error)", v)

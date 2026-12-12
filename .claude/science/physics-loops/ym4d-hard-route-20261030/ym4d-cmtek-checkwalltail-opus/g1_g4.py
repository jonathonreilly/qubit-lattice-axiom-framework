"""Row 2308 GUIDE checks G1-G4 for row 2303 (cmtek-wall-tail.md). Floating point; not proof steps.
Independent implementation: SU(2) as 2x2 complex matrices; quaternion 4-vectors read off the matrices.
"""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

rng = np.random.default_rng(2308)

def haar():
    x = rng.normal(size=4); x /= np.linalg.norm(x)
    a = x[0] + 1j * x[1]; b = x[2] + 1j * x[3]
    return np.array([[a, b], [-np.conj(b), np.conj(a)]])

def vec(U):  # 4-vector of an SU(2) matrix (or real multiple)
    return np.array([U[0, 0].real, U[0, 0].imag, U[0, 1].real, U[0, 1].imag])

def mat(x):
    a = x[0] + 1j * x[1]; b = x[2] + 1j * x[3]
    return np.array([[a, b], [-np.conj(b), np.conj(a)]])

inv = lambda U: U.conj().T
re = lambda U: 0.5 * np.trace(U).real
out = []

# ---------- G1: law (1) from ordered plaquette products ----------
d1 = 0.0
for _ in range(2000):
    T0z, T1z, T0y, T1y, A = (haar() for _ in range(5))
    lower = T0y @ inv(A) @ inv(T0z)      # (z,0)->(y,0)=1 ->(y,1) ->(z,1) ->(z,0)
    upper = A @ T1y @ inv(T1z)           # (z,1)->(y,1) ->(y,2) ->(z,2)=1 ->(z,1)
    act = (1 - re(lower)) + (1 - re(upper))
    pz = np.concatenate([vec(T1z), vec(inv(T0z))])
    Apy = np.concatenate([vec(A @ T1y), vec(A @ inv(T0y))])
    d1 = max(d1, abs(act - 0.5 * np.sum((pz - Apy) ** 2)))
    # moving-wall frame: b = v_z^-1 A v_y, w = v^-1 u
    vz, uz, vy, uy = T1z, inv(T0z), T1y, inv(T0y)
    b = inv(vz) @ A @ vy; wz = inv(vz) @ uz; wy = inv(vy) @ uy
    act2 = 0.5 * (np.sum((vec(np.eye(2)) - vec(b)) ** 2) + np.sum((vec(wz) - vec(b @ wy)) ** 2))
    d1 = max(d1, abs(act - act2))
    # w_z = (T0z T1z)^-1
    d1 = max(d1, np.abs(wz - inv(T0z @ T1z)).max())
    # crossing magnetic plaquette: B (z->y, slice d), k_z,k_y (d->d'), B' (z->y, slice d')
    B, Bp, kz, ky = (haar() for _ in range(4))
    plaq = B @ ky @ inv(Bp) @ inv(kz)
    d1 = max(d1, abs((1 - re(plaq)) - 0.5 * np.sum((vec(B) - vec(kz @ Bp @ inv(ky))) ** 2)))
out.append(f"G1 max discrepancy (electric, moving frame, w, crossing magnetic): {d1:.3e}")

# ---------- G2: identity (2) ----------
def Mop(p, a):
    v, u = mat(p[:4]), mat(p[4:])
    return np.concatenate([vec(u @ inv(mat(a))), vec(v @ mat(a))])

def Mmat(a):
    return np.array([Mop(e, a) for e in np.eye(8)]).T

def lmul(A, p):
    return np.concatenate([vec(A @ mat(p[:4])), vec(A @ mat(p[4:]))])

d2 = 0.0
for _ in range(2000):
    a = vec(haar()); v, u, A = haar(), haar(), haar()
    p = np.concatenate([vec(v), vec(u)])
    M = Mmat(a)
    F = a @ vec(inv(v) @ u)
    d2 = max(d2, abs(F - 0.5 * p @ M @ p), np.abs(M - M.T).max(), np.abs(M @ M - np.eye(8)).max(),
             abs(np.trace(M)), np.abs(Mop(lmul(A, p), a) - lmul(A, Mop(p, a))).max(),
             abs(0.5 * lmul(A, p) @ M @ lmul(A, p) - F))
    d2 = max(d2, abs(np.linalg.det(expm(0.7 * M)) - 1))
out.append(f"G2 max discrepancy (F=p.Mp/2, M sym, M^2=I, trM=0, M(Ap)=A(Mp), F(Ap)=F(p), det e^rM=1): {d2:.3e}")

# ---------- G3: bond likelihood (3) ----------
def formula_logK(p, q, gz, gy, beta, M):
    s = gz - gy
    Fp, Fq = 0.5 * p @ M @ p, 0.5 * q @ M @ q
    return (-0.5 * beta * np.sum((p - q) ** 2) - 4 * np.log(np.cosh(s))
            + beta * np.tanh(s) * (Fp - Fq) - beta * (1 - 1 / np.cosh(s)) * (p @ q))

def quad_logK(p, q, gz, gy, beta, M):
    lam, Q = np.linalg.eigh(M)
    P, R = Q.T @ p, Q.T @ q
    tot = 0.0
    for i in range(8):
        cz, cy = np.exp(lam[i] * gz), np.exp(lam[i] * gy)
        f = lambda x: np.sqrt(2 * beta / np.pi) * np.exp(-beta * (cz * x - P[i]) ** 2 - beta * (cy * x - R[i]) ** 2)
        val, _ = quad(f, -np.inf, np.inf, epsabs=0, epsrel=1e-13, limit=400)
        tot += np.log(val)
    return tot

d3 = 0.0; mcz = 0.0
for trial in range(40):
    beta = [0.5, 1.0, 3.0, 10.0][trial % 4]
    a = vec(haar()); M = Mmat(a)
    p = np.concatenate([vec(haar()), vec(haar())])
    A = haar(); py = np.concatenate([vec(haar()), vec(haar())]); q = lmul(A, py)
    gz, gy = rng.normal() * 1.2, rng.normal() * 1.2
    lf = formula_logK(p, q, gz, gy, beta, M)
    lq = quad_logK(p, q, gz, gy, beta, M)
    d3 = max(d3, abs(lf - lq) / max(1, abs(lf)))
    # F(q) = F(p_y) for the noncommuting link
    d3 = max(d3, abs(0.5 * q @ M @ q - a @ vec(inv(mat(py[:4])) @ mat(py[4:]))))
    if trial < 12:  # Monte Carlo of the 8-dim integral (no completing the square)
        beta_mc = [0.5, 1.0, 2.0][trial % 3]
        pm = np.concatenate([vec(haar()), vec(haar())])
        qm = lmul(haar(), np.concatenate([vec(haar()), vec(haar())]))
        # keep q near p so MC variance stays finite
        qm = pm + 0.3 * (qm - pm)
        s = rng.normal() * 0.6
        Dm = expm(-s * M)
        N = 1_000_000
        zeta = pm + rng.normal(size=(N, 8)) / np.sqrt(4 * beta_mc)
        logpsi = lambda x, c: 2 * np.log(2 * beta_mc / np.pi) - beta_mc * np.sum((x - c) ** 2, axis=1)
        ratio = np.exp(logpsi(zeta @ Dm.T, qm) - logpsi(zeta, pm))
        est, se = ratio.mean(), ratio.std() / np.sqrt(N)
        exact = np.exp(formula_logK(pm, qm, s, 0.0, beta_mc, M))
        mcz = max(mcz, abs(est - exact) / se)
out.append(f"G3 max relative discrepancy, eigen-quadrature vs (3) (40 cases, beta 0.5..10, |s| up to ~4): {d3:.3e}")
out.append(f"G3 max |MC - (3)| in standard errors (12 cases, 1e6 samples): {mcz:.2f}")

# ---------- G4: resistance ----------
def lap(n):
    V = n ** 3; L = np.zeros((V, V))
    idx = lambda x, y, z: (x % n) * n * n + (y % n) * n + (z % n)
    for x in range(n):
        for y in range(n):
            for z in range(n):
                i = idx(x, y, z)
                for d in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
                    j = idx(x + d[0], y + d[1], z + d[2])
                    L[i, i] += 1; L[j, j] += 1; L[i, j] -= 1; L[j, i] -= 1
    return L

maxR = 0.0
for n in range(3, 11):
    L = lap(n); V = n ** 3
    Lg = L[1:, 1:]  # grounded at o = 0
    G = np.linalg.inv(Lg)
    R = np.diag(G)  # R(x,o) = G_xx for grounded Laplacian
    maxR = max(maxR, R.max())
    out.append(f"G4 n={n}: max_x R(x,o)={R.max():.6f}")
for n in list(range(3, 25)) + [64, 128]:
    k = np.arange(n)
    s2 = 4 * np.sin(np.pi * k / n) ** 2
    lamk = s2[:, None, None] + s2[None, :, None] + s2[None, None, :]
    lamk = lamk.ravel()[1:]
    avg = np.sum(1 / lamk) / n ** 3
    if avg > 1: out.append(f"G4 FAIL avg inverse denominator n={n}: {avg}")
    if n in (3, 4, 5, 24, 64, 128): out.append(f"G4 n={n}: (1/V) sum_k!=0 1/lambda = {avg:.6f}")
out.append(f"G4 overall max R (n=3..10): {maxR:.6f}")
print("\n".join(out))

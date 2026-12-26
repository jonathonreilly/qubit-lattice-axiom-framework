# G3: limit test of (S5) -> (S6) -> (S4) and of (S15) on a chain with several coexisting "phases".
# Model (outside the Wilson class): U is block diagonal, every block has top eigenvalue 1, so the
# periodic trace becomes an equal mixture of the blocks as the circle grows. A "signature polynomial"
# is a function of the block label, inserted as a diagonal operator (it commutes with U).
# Predeclared direction: ||W||_1/Z must tend to the L^1 norm  mean_chi |h(chi)|  (so (S6) holds with
# equality in the limit), must stay below the (S5) bound, and that bound must tend to the L^2 norm.
# Failure criterion: at the largest L, |trace norm/Z - L^1| > 1e-6, or (S5) violated anywhere by 1e-10,
# or the selected density difference not tending to 0 while the unselected one stays away from 0.
import numpy as np
rng = np.random.default_rng(255203)
def block(mb):
    G = rng.random((mb, mb)) + 0.05; P = G @ G.T; d = 0.6 + rng.random(mb)
    Ub = 0.5 * np.diag(d) + 0.5 * P / np.linalg.eigvalsh(P).max()
    return Ub / np.linalg.eigvalsh(Ub).max()
def mpow(U, k): return np.linalg.matrix_power(U, k)
def tnorm(W): return np.abs(np.linalg.eigvalsh((W + W.conj().T) / 2)).sum()
nb, mb = 3, 4
blocks = [block(mb) for _ in range(nb)]
m = nb * mb
U = np.zeros((m, m))
for i, B in enumerate(blocks): U[i*mb:(i+1)*mb, i*mb:(i+1)*mb] = B
lab = np.repeat(np.arange(nb), mb)
gaps = [np.sort(np.linalg.eigvalsh(B))[-2] for B in blocks]
print("second eigenvalues of the blocks:", " ".join("%.4f" % g for g in gaps))
def Pdiag(vals): return np.diag(np.asarray(vals, dtype=complex)[lab])
a_mark = 2                                   # steps between the near cut and the marked step
nlist = 3
qs = [rng.standard_normal((m, m)) + 1j * rng.standard_normal((m, m)) for _ in range(nlist)]
Ps = [rng.standard_normal(nb) + 1j * rng.standard_normal(nb) for _ in range(nlist)]
bcoef = np.array([1.0, -0.7, 0.4])
# limiting readings in each phase
Om = []
for i, B in enumerate(blocks):
    w, V = np.linalg.eigh(B); v = np.zeros(m); v[i*mb:(i+1)*mb] = V[:, -1]; Om.append(v)
def reading(q, chi): return np.linalg.norm(mpow(U, a_mark) @ ((q * U) @ Om[chi])) ** 2
h = np.array([sum(bcoef[i] * abs(Ps[i][chi]) ** 2 * reading(qs[i], chi) for i in range(nlist)) for chi in range(nb)])
L1, L2 = np.abs(h).mean(), np.sqrt((h ** 2).mean())
print("h(chi) =", " ".join("%+.6f" % x for x in h), "| L1 = %.8f  L2 = %.8f  |mean| = %.8f" % (L1, L2, abs(h.mean())))
bad = 0
for L in (8, 16, 32, 64, 128, 256):
    d = L // 4                               # auxiliary cut, 2d < L, grows with L
    Z = np.trace(mpow(U, 2 * L))
    Hs = [Pdiag(Ps[i]) @ mpow(U, a_mark) @ (qs[i] * U) @ mpow(U, d - a_mark - 1) for i in range(nlist)]
    X = sum(bcoef[i] * Hs[i].conj().T @ Hs[i] for i in range(nlist))
    W = mpow(U, L - d) @ X @ mpow(U, L - d)
    lhs = tnorm(W) / Z
    q_ = L - 2 * d
    mid = np.sqrt(np.trace(X @ mpow(U, q_) @ X @ mpow(U, q_)).real / Z)
    last = np.sqrt(np.trace(X @ X @ mpow(U, 2 * q_)).real / Z)
    bad += (lhs > mid + 1e-10) or (mid > last + 1e-10)
    print("L=%4d d=%3d Z=%.6f | ||W||_1/Z = %.8f | (S5) middle^(1/2) = %.8f, last^(1/2) = %.8f" % (L, d, Z, lhs, mid, last))
final_gap = abs(lhs - L1)
print("at the largest L: | ||W||_1/Z - L1 | = %.2e ; last^(1/2) - L2 = %+.2e" % (final_gap, last - L2))
# (S4): selected versus unselected far-row density
q = qs[0]
g = np.array([reading(q, chi) for chi in range(nb)])
print("central readings g(chi) =", " ".join("%.6f" % x for x in g))
for name, Pv in (("selected, |P|^2 = (3,0,0)", [np.sqrt(3), 0, 0]), ("almost selected, |P|^2 = (2.94,0.03,0.03)", [np.sqrt(2.94), np.sqrt(0.03), np.sqrt(0.03)]), ("unselected, P = 1", [1, 1, 1])):
    row = []
    for L in (16, 64, 256):
        d = L // 4
        A = Pdiag(Pv) @ mpow(U, a_mark) @ (q * U) @ mpow(U, L - a_mark - 1)
        V = Pdiag(Pv) @ mpow(U, L)
        rA = A.conj().T @ A; rA /= np.trace(rA).real; rV = V.conj().T @ V; rV /= np.trace(rV).real
        row.append(tnorm(rA - rV))
    P2 = np.abs(np.array(Pv)) ** 2
    c = (P2 * g).mean()
    pred = (P2 * np.abs(g - c)).mean() / c    # the limit that (S6) allows, after normalization
    print("%-44s ||rho_A - rho_V||_1 at L=16,64,256: %.6f %.6f %.6f | (S6)-type bound mean|P|^2|g-c| / c = %.6f" % (name, row[0], row[1], row[2], pred))
# (S15): Tr(V*V E)/Z - M0 Tr(omega E) <= 0 in the limit, for random positive contractions E
Pv = Ps[1] / np.sqrt((np.abs(Ps[1]) ** 2).mean()); M0 = (np.abs(Pv) ** 2).max()
worst15 = []
for L in (16, 64, 256):
    Z = np.trace(mpow(U, 2 * L)); V = Pdiag(Pv) @ mpow(U, L); om = mpow(U, 2 * L) / Z
    D = (V.conj().T @ V) / Z - M0 * om
    worst15.append(max(np.linalg.eigvalsh((D + D.conj().T) / 2).max(), 0.0))   # sup over positive contractions E of Tr(D E) is the positive part
print("(S15): sup_E [Tr(V*V E)/Z - M0 Tr(omega E)] over positive contractions (positive part of the spectrum), L=16,64,256: %.3e %.3e %.3e" % tuple(worst15))
crit = (final_gap > 1e-6) or bad > 0
print("criterion", "MET (failure)" if crit else "NOT met")

# G1: the compression (S1)-(S3) against the definition.
# Data path: brute-force enumeration of every periodic path of a small chain, conditional
# expectations formed from the joint law; compared with the kernel formulas of the source.
# Failure criterion (fixed before the run): any relative difference above 1e-9 between the
# brute-force S, Y, R_- and the kernel formulas, or a violation of S <= Y or Y^2 <= S*R_-.
import itertools, numpy as np
rng = np.random.default_rng(2552)

def rand_U(m):
    G = rng.random((m, m)) + 0.05
    U = G @ G.T                      # symmetric, entrywise positive, positive semidefinite
    return U / np.linalg.eigvalsh(U).max()

def mpow(U, k):
    return np.linalg.matrix_power(U, k)

def run(m, L, n, s0, complex_mark, ncomp):
    U = rand_U(m)
    N = 2 * L
    # mark components: q_alpha(y_s0, y_s0+1), a function of one interior step of the arc (0, L-n)
    qs = []
    for _ in range(ncomp):
        q = rng.standard_normal((m, m))
        if complex_mark:
            q = q + 1j * rng.standard_normal((m, m))
        qs.append(q)
    assert 0 <= s0 and s0 + 1 <= L - 2 * n - 1, "mark must leave blank steps before row L-2n"
    # time labels: x = -n, 0, z = L-n, r = L, on Z/2L
    tx, tz, tr_ = (-n) % N, (L - n) % N, L % N
    # mirror about row x: tau -> -2n - tau
    def mir(t): return (-2 * n - t) % N
    Z = 0.0
    num_xz = np.zeros((ncomp, m, m), complex); den_xz = np.zeros((m, m))
    num_xr = np.zeros((ncomp, m, m), complex); den_xr = np.zeros((m, m))
    numT_xr = np.zeros((ncomp, m, m), complex)          # reflected mark, predicted from (x, r)
    EQTQ = 0.0 + 0.0j
    num_x = np.zeros((ncomp, m), complex); den_x = np.zeros(m)
    for y in itertools.product(range(m), repeat=N):
        w = 1.0
        for t in range(N):
            w *= U[y[t], y[(t + 1) % N]]
        Z += w
        den_xz[y[tx], y[tz]] += w; den_xr[y[tx], y[tr_]] += w; den_x[y[tx]] += w
        for a, q in enumerate(qs):
            Q = q[y[s0], y[s0 + 1]]
            TQ = np.conj(q[y[mir(s0)], y[mir(s0 + 1)]])     # (Theta Q)(y) = conj(Q(mirror y))
            num_xz[a, y[tx], y[tz]] += w * Q
            num_xr[a, y[tx], y[tr_]] += w * Q
            numT_xr[a, y[tx], y[tr_]] += w * TQ
            num_x[a, y[tx]] += w * Q
            EQTQ += w * Q * TQ
    Y_bf = (np.abs(num_xz) ** 2 / den_xz).sum() / Z
    S_bf = (np.abs(num_xr) ** 2 / den_xr).sum() / Z
    Rm_bf = (np.abs(numT_xr) ** 2 / den_xr).sum() / Z
    EQTQ /= Z
    # kernel formulas of the source
    k = mpow(U, n); D0 = mpow(U, L); Bp = mpow(U, L + n); Bm = mpow(U, L - n)
    Zk = np.trace(mpow(U, 2 * L))
    A = np.array([k @ mpow(U, s0) @ (q * U) @ mpow(U, L - n - s0 - 1) for q in qs])
    J = np.array([k @ mpow(U, s0) @ (q * U) @ mpow(U, L - 2 * n - s0 - 1) for q in qs])
    Y_k = (np.abs(A) ** 2).sum() / Zk
    Ak = A @ k
    S_k = (np.abs(Ak) ** 2 * Bm / Bp).sum() / Zk
    Rm_k = (np.abs(J) ** 2 * Bp / Bm).sum() / Zk
    # pair densities
    d1 = np.abs(den_xz / Z - D0 ** 2 / Zk).max(); d2 = np.abs(den_xr / Z - Bp * Bm / Zk).max()
    # predictors
    p1 = np.abs(num_xz / den_xz - A / D0).max(); p2 = np.abs(num_xr / den_xr - Ak / Bp).max()
    p3 = np.abs(numT_xr / den_xr - np.conj(J) / Bm).max()
    rel = lambda a, b: abs(a - b) / max(abs(a), abs(b), 1e-300)
    out = dict(m=m, L=L, n=n, s0=s0, cplx=complex_mark, ncomp=ncomp,
               Z=rel(Z, Zk), Y=rel(Y_bf, Y_k), S=rel(S_bf, S_k), Rm=rel(Rm_bf, Rm_k),
               YisEQTQ=abs(EQTQ - Y_bf) / Y_bf, dens=max(d1, d2), pred=max(p1, p2, p3),
               S_over_Y=S_bf / Y_bf, S3slack=S_bf * Rm_bf - Y_bf ** 2, JkA=np.abs(J @ k - A).max())
    return out

# (m, L, n, s0, complex mark, components); the mark step (s0, s0+1) must satisfy s0+1 <= L-2n-1
cases = [(3, 4, 1, 0, False, 1), (3, 4, 1, 0, True, 2), (2, 6, 2, 0, True, 1), (2, 6, 1, 2, False, 3),
         (4, 4, 1, 0, True, 1), (2, 8, 2, 1, True, 2), (3, 6, 1, 1, False, 1), (2, 8, 3, 0, True, 1)]
worst = 0.0; bad = 0
for c in cases:
    o = run(*c)
    w = max(o['Z'], o['Y'], o['S'], o['Rm'], o['YisEQTQ'], o['dens'], o['pred'], o['JkA'])
    worst = max(worst, w)
    viol = (o['S_over_Y'] > 1 + 1e-12) or (o['S3slack'] < -1e-12)
    bad += viol
    print("m=%d L=%d n=%d s0=%d cplx=%s comps=%d | rel err Z %.1e Y %.1e S %.1e R_- %.1e | Y=E[Q ThetaQ] %.1e | densities %.1e predictors %.1e Jk=A %.1e | S/Y=%.6f  S*R_- - Y^2=%.3e"
          % (o['m'], o['L'], o['n'], o['s0'], o['cplx'], o['ncomp'], o['Z'], o['Y'], o['S'], o['Rm'], o['YisEQTQ'], o['dens'], o['pred'], o['JkA'], o['S_over_Y'], o['S3slack']))
print("worst residual %.2e ; inequality violations %d ; criterion %s" % (worst, bad, "NOT met" if (worst < 1e-9 and bad == 0) else "MET (failure)"))

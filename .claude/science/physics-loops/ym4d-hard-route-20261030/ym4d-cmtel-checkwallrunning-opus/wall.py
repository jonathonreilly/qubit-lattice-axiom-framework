"""Row 2317 check of row 2312: generic Wilson-slab Hessian from SU(2) matrix products.

Independent of the row-2212/2312 code. Frame: temporal gauge from the moving (top) wall; temporal
links at t >= 1 are the identity; the temporal link V(0,x) = w_x (far wall) is free; interior
spatial links U_i(t,x), t = 1..s-1, are free; bottom spatial links are 1; top direction-1 links are
exp(alpha T3 / s).  Coordinates: left perturbation exp(xi) B with B the harmonic lift
B_1(t) = exp(t alpha T3 / s^2).  Action S = sum_p (1 - Re tr U_p / 2), T_a = i sigma_a.
GUIDE code only.
"""
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"
import itertools
import numpy as np

I2 = np.eye(2, dtype=complex)
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex),
       np.array([[1, 0], [0, -1]], complex)]
T = np.array([1j * m for m in SIG])  # unit imaginary quaternions


def expT3(phi):
    return np.cos(phi) * I2 + np.sin(phi) * T[2]


class Slab:
    """Spatial torus of side n, time height s (lift uses s for the angle profile)."""

    def __init__(self, n, s, alpha, root=False):
        self.n, self.s, self.alpha, self.root = n, s, alpha, root
        n3 = n ** 3
        self.n3 = n3
        self.nint = (s - 1) * n3 * 3  # interior spatial links
        self.nw = n3
        self.nlinks = self.nint + self.nw

    def site(self, x):
        n = self.n
        return ((x[0] % n) * n + (x[1] % n)) * n + (x[2] % n)

    def U(self, t, x, i):
        """returns (var id or -1, background matrix) for spatial link U_i(t,x), i in 0..2"""
        s = self.s
        if t == 0:
            return -1, I2
        if t == s:
            return -1, expT3(self.alpha / s) if i == 0 else I2
        lid = ((t - 1) * self.n3 + self.site(x)) * 3 + i
        return lid, expT3(t * self.alpha / s ** 2) if i == 0 else I2

    def V(self, t, x):
        if t == 0:
            lid = self.nint + self.site(x)
            if self.root and self.site(x) == 0:
                return -1, I2
            return lid, I2
        return -1, I2

    def plaquettes(self):
        n, s = self.n, self.s
        out = []
        e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        for x in itertools.product(range(n), repeat=3):
            for i in range(3):
                xi = tuple(a + b for a, b in zip(x, e[i]))
                for t in range(s):
                    out.append([(self.U(t, x, i), 1), (self.V(t, xi), 1),
                                (self.U(t + 1, x, i), -1), (self.V(t, x), -1)])
                for j in range(i + 1, 3):
                    xj = tuple(a + b for a, b in zip(x, e[j]))
                    for t in range(1, s):
                        out.append([(self.U(t, x, i), 1), (self.U(t, xi, j), 1),
                                    (self.U(t, xj, i), -1), (self.U(t, x, j), -1)])
        return out


def assemble(slab):
    """Return action value, gradient (dense) and Hessian (COO lists) in link-colour coordinates."""
    plaq = slab.plaquettes()
    Np = len(plaq)
    L0 = np.zeros((Np, 4, 2, 2), complex)
    D = np.zeros((Np, 4, 3, 2, 2), complex)
    var = np.full((Np, 4), -1, int)
    for p, fac in enumerate(plaq):
        for k, ((lid, B), o) in enumerate(fac):
            var[p, k] = lid
            if o == 1:
                L0[p, k] = B
                D[p, k] = T @ B
            else:
                Bi = B.conj().T
                L0[p, k] = Bi
                D[p, k] = -(Bi @ T)
    # prefix/suffix products
    def prod(p0, a, b):  # product L0[a..b-1]
        M = np.broadcast_to(I2, (Np, 2, 2)).copy()
        for k in range(a, b):
            M = M @ L0[:, k]
        return M
    full = prod(None, 0, 4)
    Sval = np.sum(1 - full.trace(axis1=1, axis2=2).real / 2)
    ndof = 3 * slab.nlinks
    grad = np.zeros(ndof)
    rows, cols, vals = [], [], []
    pre = [prod(None, 0, k) for k in range(5)]
    for k in range(4):
        suf = prod(None, k + 1, 4)
        # gradient
        g = -np.einsum('pij,pajk,pki->pa', pre[k], D[:, k], suf).real / 2
        m = var[:, k] >= 0
        for a in range(3):
            np.add.at(grad, 3 * var[m, k] + a, g[m, a])
        # diagonal-in-link Hessian: delta_ab Re tr(full)/2
        h = full.trace(axis1=1, axis2=2).real / 2
        for a in range(3):
            idx = 3 * var[m, k] + a
            rows.append(idx); cols.append(idx); vals.append(h[m])
        for l in range(k + 1, 4):
            mid = prod(None, k + 1, l)
            sufl = prod(None, l + 1, 4)
            X = np.einsum('pij,pajk,pkl->pail', pre[k], D[:, k], mid)
            Hkl = -np.einsum('pail,pblm,pmi->pab', X, D[:, l], sufl).real / 2
            mm = (var[:, k] >= 0) & (var[:, l] >= 0)
            for a in range(3):
                for b in range(3):
                    r = 3 * var[mm, k] + a
                    c = 3 * var[mm, l] + b
                    rows += [r, c]; cols += [c, r]; vals += [Hkl[mm, a, b], Hkl[mm, a, b]]
    rows = np.concatenate(rows); cols = np.concatenate(cols); vals = np.concatenate(vals)
    return Sval, grad, rows, cols, vals


def local_index(slab, dof):
    """site and local index of a colour dof (link id*3+a)."""
    lid, a = dof // 3, dof % 3
    if lid < slab.nint:
        t1, rest = divmod(lid, slab.n3 * 3)
        site, i = divmod(rest, 3)
        return site, (t1 * 3 + i) * 3 + a
    site = lid - slab.nint
    return site, 9 * (slab.s - 1) + a


def blocks(s, alpha):
    """Displacement blocks H_e (e in {-1,0,1}^3) for time height s, built on the n=3 torus."""
    slab = Slab(3, s, alpha)
    Sval, grad, r, c, v = assemble(slab)
    nl = 9 * (s - 1) + 3
    sr, lr = np.vectorize(lambda d: local_index(slab, d), otypes=[int, int])(r)
    sc, lc = np.vectorize(lambda d: local_index(slab, d), otypes=[int, int])(c)
    m = sr == 0
    coords = lambda st: np.stack([st // 9, (st // 3) % 3, st % 3], 1)
    disp = coords(sc[m])
    disp = np.where(disp == 2, -1, disp)
    H = {}
    for e, l1, l2, val in zip(map(tuple, disp), lr[m], lc[m], v[m]):
        H.setdefault(e, np.zeros((nl, nl)))[l1, l2] += val
    return Sval, grad, H, nl


def F_of_s(s, eps=None, ks=None, return_parts=False):
    """Gaussian curvature F(s) = (1/2) d^2/dalpha^2 log det A_alpha at alpha = 0."""
    eps = eps if eps is not None else 0.05 * s ** 2 / 16
    alphas = [-2 * eps, -eps, 0.0, eps, 2 * eps]
    Hs = [blocks(s, a)[2] for a in alphas]
    keys = list(Hs[2].keys())
    nl = Hs[2][keys[0]].shape[0]
    d1 = {e: (Hs[0].get(e, 0) - 8 * Hs[1].get(e, 0) + 8 * Hs[3].get(e, 0) - Hs[4].get(e, 0)) / (12 * eps) for e in keys}
    d2 = {e: (-Hs[0].get(e, 0) + 16 * Hs[1].get(e, 0) - 30 * Hs[2].get(e, 0) + 16 * Hs[3].get(e, 0) - Hs[4].get(e, 0)) / (12 * eps ** 2) for e in keys}
    E = np.array(keys)
    H0 = np.array([Hs[2][e] for e in keys]); H1 = np.array([d1[e] for e in keys]); H2 = np.array([d2[e] for e in keys])
    tot1 = tot2 = 0.0
    qj = 0.0
    wvar = 0.0
    wloc = np.arange(9 * (s - 1), nl)
    kgrid = itertools.product(range(s), repeat=3) if ks is None else ks
    for kk in kgrid:
        k = 2 * np.pi * np.array(kk) / s
        ph = np.exp(1j * E @ k)
        A = np.tensordot(ph, H0, 1); A1 = np.tensordot(ph, H1, 1); A2 = np.tensordot(ph, H2, 1)
        if not any(kk):
            keep = np.arange(9 * (s - 1))
            A = A[np.ix_(keep, keep)]; A1 = A1[np.ix_(keep, keep)]; A2 = A2[np.ix_(keep, keep)]
        G = np.linalg.inv(A)
        GA1 = G @ A1
        t1 = np.trace(G @ A2).real
        t2 = np.einsum('ij,ji->', GA1, GA1).real
        tot1 += t1; tot2 += t2
        if any(kk):
            # rooted far-wall colour-3 variance of phi_{e1}-phi_o (b = 1): (1/s^3) sum |e^{ik1}-1|^2 G_ww
            wvar += abs(np.exp(1j * k[0]) - 1) ** 2 * G[wloc[2], wloc[2]].real / s ** 3
    F = 0.5 * (tot1 - tot2)
    if return_parts:
        return F, 0.5 * tot1, 0.5 * tot2, wvar
    return F

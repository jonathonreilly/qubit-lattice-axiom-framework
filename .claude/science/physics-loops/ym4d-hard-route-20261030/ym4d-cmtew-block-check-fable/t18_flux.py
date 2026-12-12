"""Control 17: uniform flux on magnetic tori (the literal form of (U3) and (U4)).

Background: Landau links A_{(v, axis 1)} = t v_0 on every fine link of axis 1
(tree links included), all other links at the identity; every pin centred at
the polar image of the background.  This is a stationary point of the full
energy (uniform flux t on the fine (0,1) faces).  With t = 2 pi / b and b a
multiple of 6 the configuration is periodic, up to the central sign -1, under
a translation by n_c = b/6 coarse cells along axis 0.  In left-translated
coordinates U = exp(X) exp(A T) the Hessians are exactly periodic, so they
have a Bloch decomposition on the supercell of n_c cells.

Per coarse cell:  f_sys(t) = (1/n_c) < log det K_sys(t; k) >_k   for
  sys = tree (244 free links, tree links frozen at the background),
        full (324 links, H + G G^*),  ghost (G^* G on nonroot sites),
charged colours, as one complex field.

Tests (criteria written before the run):
  (a) at t != 0, for every k:  log det K_tree = log det K_full - 2 log det K_ghost
      to 1e-8 (the determinant identity at a stationary point with flux);
  (b) q_sys(t) = 2 [f_sys(t) - f_sys(0)] / (81 t^2) at t = 2 pi/60 and 2 pi/30,
      Richardson (4 q(t1) - q(t2))/3, must reproduce the Taylor-layer values
      J_perp = -1.316086 (tree), J_ell = -1.277575 (full), 2 x 0.019255 (ghost,
      so J_ghost = -0.038510) to about one percent (the O(t^4) term is not
      removed).
Floating point: a guide only.
usage: python3 t18_flux.py b L0p L     (b = 0 means t = 0 with n_c = 5)
"""
import sys, time, itertools
import numpy as np
import scipy.sparse as sp
import torch
from torch.func import hessian, vmap

import blk

torch.set_default_dtype(torch.float64)


def links_left(X, A):
    return blk.qmul(blk.qexp(X), blk.qexpT(A))


def rotT(X, th):
    c, s = torch.cos(2 * th), torch.sin(2 * th)
    return torch.stack([X[..., 0], c * X[..., 1] - s * X[..., 2], s * X[..., 1] + c * X[..., 2]], dim=-1)


def plaq_E(X, A):
    U = links_left(X, A)
    W = blk.qmul(blk.qmul(U[0], U[1]), blk.qmul(blk.qconj(U[2]), blk.qconj(U[3])))
    return 1 - W[0]


def pin_E(X, A):
    Aq = blk.pin_mean(links_left(X, A))
    A0 = blk.pin_mean(links_left(torch.zeros_like(X), A))
    V = A0 / torch.sqrt((A0 * A0).sum())
    return 1 - (Aq * V).sum() / torch.sqrt((Aq * Aq).sum())


def site_E(X, A):
    d = X[:4].sum(0) - rotT(X[4:], -A[4:]).sum(0)
    return 0.5 * (d * d).sum()


def glink_E(phi, A):
    d = phi[0] - rotT(phi[1], A[0])
    return 0.5 * (d * d).sum()


def batch_hess(E, S, Abatch):
    """charged complex Hessian blocks [B,S,S] at the given backgrounds."""
    f = lambda A: hessian(lambda X: E(X, A))(torch.zeros(S, 3))
    out = []
    for chunk in torch.split(torch.tensor(Abatch), 64):
        H = vmap(f)(chunk).numpy()
        out.append(H[:, :, 1, :, 1] + 1j * H[:, :, 2, :, 1])
    return np.concatenate(out)


def build(system, t, nc):
    """entries (row, col, delta, val) of the supercell Bloch matrix."""
    if system == 'tree':
        idx_of = lambda v, mu: blk.locate(v, mu)[1]; n = blk.NF
    elif system == 'full':
        idx_of = lambda v, mu: blk.locate(v, mu)[2]; n = 324
    else:
        sites = [r for r in blk.RES if r != (0, 0, 0, 0)]
        sidx = {r: i for i, r in enumerate(sites)}; n = 80
    kinds = {}

    def add(kind, var_cells, var_idx, A):
        kinds.setdefault(kind, []).append((np.array(var_cells), np.array(var_idx), np.array(A, dtype=float)))

    for c in range(nc):
        o = (3 * c, 0, 0, 0)
        shift = lambda v: tuple(a + b for a, b in zip(v, o))
        if system in ('tree', 'full'):
            link_terms = [('plaq', blk.plaquette_slots(r, mu, nu)) for r in blk.RES
                          for mu in range(4) for nu in range(mu + 1, 4)]
            link_terms += [('pin', blk.pin_slots(nu)) for nu in range(4)]
            if system == 'full':
                link_terms += [('site', [(r, j, 1) for j in range(4)] + [(blk.add(r, j, -1), j, 1) for j in range(4)])
                               for r in blk.RES if r != (0, 0, 0, 0)]
            for kind, slots in link_terms:
                cells, idx, A = [], [], []
                for (v, mu, s) in slots:
                    va = shift(v)
                    cells.append(blk.split(va)[0]); idx.append(idx_of(va, mu))
                    A.append(t * va[0] if mu == 1 else 0.0)
                add(kind, cells, idx, A)
        else:
            for r in blk.RES:
                for mu in range(4):
                    va = shift(r); vb = blk.add(va, mu)
                    ca, ra = blk.split(va); cb, rb = blk.split(vb)
                    add('glink', [ca, cb], [sidx.get(ra, -1), sidx.get(rb, -1)], [t * va[0] if mu == 1 else 0.0])
    spec = {'plaq': (plaq_E, 4), 'pin': (pin_E, 33), 'site': (site_E, 8), 'glink': (glink_E, 2)}
    R, C, D, V = [], [], [], []
    for kind, items in kinds.items():
        E, S = spec[kind]
        H = batch_hess(E, S, np.stack([it[2] for it in items]))
        for (cells, idx, _), Hb in zip(items, H):
            act = np.where(idx >= 0)[0]
            for s in act:
                for s2 in act:
                    v = Hb[s, s2]
                    if abs(v) > 1e-14:
                        R.append((cells[s][0] % nc) * n + idx[s]); C.append((cells[s2][0] % nc) * n + idx[s2])
                        D.append(cells[s2] - cells[s]); V.append(v)
    return nc * n, np.array(R), np.array(C), np.array(D, dtype=float), np.array(V)


def logdet_at(ent, k):
    N, R, C, D, V = ent
    M = sp.coo_matrix((V * np.exp(1j * (D @ k)), (R, C)), shape=(N, N)).toarray()
    herm = np.abs(M - M.conj().T).max()
    L = np.linalg.cholesky((M + M.conj().T) / 2)
    return 2 * np.log(np.real(np.diag(L))).sum(), herm


def main():
    b, L0p, L = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    nc = 5 if b == 0 else b // 6
    t = 0.0 if b == 0 else 2 * np.pi / b
    t0 = time.time()
    ents = {s: build(s, t, nc) for s in ('tree', 'full', 'ghost')}
    print('b', b, 't', t, 'n_c', nc, 'dims', {s: e[0] for s, e in ents.items()}, 'build secs', round(time.time() - t0, 1), flush=True)
    half = [(2 * np.pi * m / L, 1 if m in (0, L // 2) else 2) for m in range(L // 2 + 1)]
    acc = {s: 0.0 for s in ents}; wsum = 0; worst_id = 0.0; worst_h = 0.0; npts = 0
    for j0 in range(L0p):
        for j1 in range(L):
            for (k2, w2) in half:
                for (k3, w3) in half:
                    k = np.array([2 * np.pi * j0 / (nc * L0p), 2 * np.pi * j1 / L, k2, k3])
                    ld = {}
                    for s in ents:
                        ld[s], h = logdet_at(ents[s], k); worst_h = max(worst_h, h)
                    worst_id = max(worst_id, abs(ld['tree'] - (ld['full'] - 2 * ld['ghost'])))
                    w = w2 * w3
                    for s in ents: acc[s] += w * ld[s]
                    wsum += w; npts += 1
        print('  k0 slice', j0, 'secs', round(time.time() - t0, 1), flush=True)
    f = {s: acc[s] / wsum / nc for s in ents}
    print('RESULT b %d t %.10f L0eff %d L %d points %d : f_tree %.12f f_full %.12f f_ghost %.12f | max |identity defect| %.3e | max hermiticity defect %.1e'
          % (b, t, nc * L0p, L, npts, f['tree'], f['full'], f['ghost'], worst_id, worst_h), flush=True)


if __name__ == '__main__':
    main()

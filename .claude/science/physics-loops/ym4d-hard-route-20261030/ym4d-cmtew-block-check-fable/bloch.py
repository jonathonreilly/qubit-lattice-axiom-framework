"""Bloch assembly of the tree-slice Hessian and its background vertices.

All local derivative tensors come from torch automatic differentiation of the
exact quaternion energy terms in blk.py.  Floating point: guide only.
"""
import numpy as np
import scipy.sparse as sp
import torch
from torch.func import hessian, jacfwd

import blk
from blk import NF, FREE_TYPES

TERMS = blk.build_terms()
Z4 = torch.zeros(4)
Z34 = torch.zeros(34)


# ------------------------------------------------------------ local tensors
def hess_plaq(A):
    return hessian(lambda X: blk.plaq_energy(X, A))(torch.zeros(4, 3))


def hess_pin(P):
    return hessian(lambda X: blk.pin_energy(X, P[:33], P[33]))(torch.zeros(33, 3))


def hess_pin_matched(A):
    return hessian(lambda X: blk.pin_energy_matched(X, A))(torch.zeros(33, 3))


PL_H2 = hess_plaq(Z4).numpy()                               # [4,3,4,3]
PL_H3 = jacfwd(hess_plaq)(Z4).numpy()                       # [4,3,4,3,4]
PL_H4 = jacfwd(jacfwd(hess_plaq))(Z4).numpy()               # [4,3,4,3,4,4]
PL_P2 = hessian(lambda A: blk.plaq_energy(torch.zeros(4, 3), A))(Z4).numpy()
PIN_H2 = hess_pin(Z34).numpy()                              # [33,3,33,3]
PIN_P2 = hessian(lambda P: blk.pin_energy(torch.zeros(33, 3), P[:33], P[33]))(Z34).numpy()


def pin_directional(w, matched=False):
    """w complex [34] (33 slot angles + b), or [33] if matched.  Returns
    V = dK[w] (complex [33,3,33,3]) and U = d2K[w, conj w] (real)."""
    r = torch.tensor(np.real(w))
    m = torch.tensor(np.imag(w))
    if matched:
        f = lambda t: hess_pin_matched(t[0] * r + t[1] * m)
    else:
        f = lambda t: hess_pin(t[0] * r + t[1] * m)
    z = torch.zeros(2)
    J1 = jacfwd(f)(z).numpy()
    J2 = jacfwd(jacfwd(f))(z).numpy()
    return J1[..., 0] + 1j * J1[..., 1], J2[..., 0, 0] + J2[..., 1, 1]


def plaq_directional(w):
    """w complex [4]."""
    V = np.tensordot(PL_H3, w, axes=([4], [0]))
    U = np.einsum('abcdmn,m,n->abcd', PL_H4, w, np.conj(w)).real
    return V, U


# ----------------------------------------------------------------- stencils
class Stencil:
    """sum_d M_d e^{i k.d}: sparse triplets with integer displacement vectors."""

    def __init__(self, n):
        self.n = n
        self.acc = {}

    def add(self, i, j, d, val):
        key = (i, j, d)
        self.acc[key] = self.acc.get(key, 0.0) + val

    def finish(self, tol=1e-14):
        keys = [k for k, v in self.acc.items() if abs(v) > tol]
        self.rows = np.array([k[0] for k in keys], dtype=np.int64)
        self.cols = np.array([k[1] for k in keys], dtype=np.int64)
        self.d = np.array([k[2] for k in keys], dtype=np.float64).reshape(-1, 4)
        self.vals = np.array([self.acc[k] for k in keys])
        return self

    def at(self, k):
        ph = np.exp(1j * (self.d @ k))
        return sp.coo_matrix((self.vals * ph, (self.rows, self.cols)),
                             shape=(self.n, self.n)).toarray()


def free_pairs(term):
    fs = [s for s in range(len(term.free)) if term.free[s] >= 0]
    return fs


def build_K():
    """one-colour tree-slice Hessian stencil at zero background; also checks
    colour diagonality of the local Hessians."""
    for H in (PL_H2, PIN_H2):
        off = H.copy()
        for c in range(3):
            off[:, c, :, c] = 0
        assert np.abs(off).max() < 1e-13
        assert np.abs(H[:, 0, :, 0] - H[:, 1, :, 1]).max() < 1e-13
        assert np.abs(H[:, 0, :, 0] - H[:, 2, :, 2]).max() < 1e-13
    st = Stencil(NF)
    for t in TERMS:
        H = PL_H2 if t.kind == 'plaq' else PIN_H2
        fs = free_pairs(t)
        for s in fs:
            for s2 in fs:
                v = H[s, 0, s2, 0]
                if v != 0.0:
                    st.add(t.free[s], t.free[s2], tuple(t.cell[s2] - t.cell[s]), v)
    return st.finish()


def Qstar(p, axis=1):
    """Bloch amplitude of Q^* b for the unit coarse wave b_x = e^{i p x_0} on
    coarse links of the given axis (momentum along axis 0)."""
    t = TERMS[486 + axis]
    out = np.zeros(NF, dtype=complex)
    for s in free_pairs(t):
        out[t.free[s]] += -PIN_P2[s, 33] * np.exp(-1j * p * t.cell[s][0])
    return out


def wave_on_term(t, alpha, p, axis=1):
    """background wave values on the slots of a term anchored at cell 0:
    free slots carry alpha_i e^{i p d_0}; tree slots carry 0; a pin of the
    probed axis carries b = 1."""
    S = len(t.free)
    w = np.zeros(S + (1 if t.kind == 'pin' else 0), dtype=complex)
    for s in range(S):
        if t.free[s] >= 0:
            w[s] = alpha[t.free[s]] * np.exp(1j * p * t.cell[s][0])
    if t.kind == 'pin' and t.label == axis:
        w[S] = 1.0
    return w


def build_vertices(alpha, p, axis=1, colours=(0, 1, 2), wave_fn=None, matched=False):
    """V_+(k -> k+p) and U(k) stencils on the free coordinates x colours.
    Row phase convention: entry (i,j) of V carries e^{-i (k+p e0).d_s + i k.d_s'},
    stored as value * e^{-i p d_s0} with displacement d_s' - d_s."""
    nc = len(colours)
    n = NF * nc
    Vst, Ust = Stencil(n), Stencil(n)
    for t in TERMS:
        w = wave_fn(t) if wave_fn is not None else wave_on_term(t, alpha, p, axis)
        if not np.any(w):
            continue
        if t.kind == 'plaq':
            V, U = plaq_directional(w)
        else:
            V, U = pin_directional(w, matched=matched)
        fs = free_pairs(t)
        for s in fs:
            rowph = np.exp(-1j * p * t.cell[s][0])
            for s2 in fs:
                d = tuple(t.cell[s2] - t.cell[s])
                for a, c in enumerate(colours):
                    for a2, c2 in enumerate(colours):
                        v = V[s, c, s2, c2]
                        if abs(v) > 1e-15:
                            Vst.add(t.free[s] * nc + a, t.free[s2] * nc + a2, d, v * rowph)
                        u = U[s, c, s2, c2]
                        if abs(u) > 1e-15:
                            Ust.add(t.free[s] * nc + a, t.free[s2] * nc + a2, d, u)
    return Vst.finish(), Ust.finish()

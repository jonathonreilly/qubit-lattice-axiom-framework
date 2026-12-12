"""Row 2428: second code layer, in the submission's conventions, built by
automatic differentiation of exact quaternion words (no vertex tables).

  * midpoint coordinates U = exp(A T/2) exp(X) exp(A T/2);
  * smooth matched family: A_{v, axis 1} = t e^{i p v_0/3}/3 on every fine
    link of axis 1 (tree links included), each pin centred at the polar image
    of the background;
  * Bloch basis rephased by geometric midpoints (coarse units);
  * three systems: 'tree' (244 free links, tree links frozen), 'full'
    (324 links + squared covariant divergence at the 80 nonroot sites: the
    "elliptic" Hessian K' = H + G G^*), 'ghost' (G^* G on nonroot sites).

Axes are zero-based: probe links along axis 1, momentum along axis 0.
Floating point: guide only.
"""
import numpy as np
import scipy.sparse as sp
import torch
from torch.func import hessian, jacfwd, jvp

import blk

torch.set_default_dtype(torch.float64)


# ------------------------------------------------------------ local energies
def links_mid(X, A):
    h = blk.qexpT(A / 2)
    return blk.qmul(blk.qmul(h, blk.qexp(X)), h)


def plaq_E(X, A):
    U = links_mid(X, A)
    W = blk.qmul(blk.qmul(U[0], U[1]), blk.qmul(blk.qconj(U[2]), blk.qconj(U[3])))
    return 1 - W[0]


def pin_E(X, A):
    """matched pin: V = polar mean of the background itself."""
    U = links_mid(X, A)
    Aq = blk.pin_mean(U)
    A0 = blk.pin_mean(links_mid(torch.zeros_like(X), A))
    V = A0 / torch.sqrt((A0 * A0).sum())
    return 1 - (Aq * V).sum() / torch.sqrt((Aq * Aq).sum())


def rotT(X, th):
    """Ad(exp(th T)) on an imaginary quaternion: rotation by 2 th in the
    plane of the two charged colours."""
    c, s = torch.cos(2 * th), torch.sin(2 * th)
    return torch.stack([X[..., 0], c * X[..., 1] - s * X[..., 2],
                        s * X[..., 1] + c * X[..., 2]], dim=-1)


def site_E(X, A):
    """1/2 |(G^* X)_x|^2 at a nonroot site; slots 0..3 outgoing links (x,j),
    slots 4..7 incoming links (x - e_j, j)."""
    out = rotT(X[:4], A[:4] / 2).sum(0)
    inc = rotT(X[4:], -A[4:] / 2).sum(0)
    d = out - inc
    return 0.5 * (d * d).sum()


def glink_E(phi, A):
    """1/2 |(G phi)_l|^2 on a link; slots: base site, end site."""
    d = rotT(phi[0], -A[0] / 2) - rotT(phi[1], A[0] / 2)
    return 0.5 * (d * d).sum()


def local_tensors(E, S, P, chunk_h4=True):
    """H2 [S,3,S,3], H3 [...,P], H4 [...,P,P] at zero."""
    X0 = torch.zeros(S, 3)
    A0 = torch.zeros(P)
    hess = lambda A: hessian(lambda X: E(X, A))(X0)
    H2 = hess(A0).numpy()
    H3 = jacfwd(hess)(A0).numpy()
    H4 = np.zeros((S, 3, S, 3, P, P))
    for m in range(P):
        e = torch.zeros(P)
        e[m] = 1.0
        dm = lambda A: jvp(hess, (A,), (e,))[1]
        H4[..., m, :] = jacfwd(dm)(A0).numpy()
    return H2, H3, H4


def reduce_colour(H):
    """split a tensor [S,3,S,3,...] into neutral (real) and charged (complex)
    parts; checks the rotation structure about T."""
    n = H[:, 0, :, 0]
    a = H[:, 1, :, 1]
    b = H[:, 2, :, 1]
    assert np.abs(H[:, 1, :, 1] - H[:, 2, :, 2]).max() < 1e-11
    assert np.abs(H[:, 1, :, 2] + H[:, 2, :, 1]).max() < 1e-11
    assert np.abs(H[:, 0, :, 1]).max() < 1e-11 and np.abs(H[:, 0, :, 2]).max() < 1e-11
    return n, a + 1j * b


_CACHE = {}


def tensors(kind):
    if kind not in _CACHE:
        spec = {'plaq': (plaq_E, 4, 4), 'pin': (pin_E, 33, 33),
                'site': (site_E, 8, 8), 'glink': (glink_E, 2, 1)}[kind]
        H2, H3, H4 = local_tensors(*spec)
        out = {}
        for name, H in (('H2', H2), ('H3', H3), ('H4', H4)):
            n, c = reduce_colour(H)
            out[name + 'n'] = n
            out[name + 'c'] = c
        _CACHE[kind] = out
    return _CACHE[kind]


# ------------------------------------------------------------------ systems
def link_pos(v, mu):
    p = np.array(v, dtype=float)
    p[mu] += 0.5
    return p / 3.0


class LTerm:
    """a local term anchored in cell 0: variable slots and parameter slots."""

    def __init__(self, kind, var_idx, var_pos, par_x0, par_amp):
        self.kind = kind
        self.var_idx = np.array(var_idx, dtype=np.int64)
        self.var_pos = np.array(var_pos, dtype=float).reshape(-1, 4)
        self.par_x0 = np.array(par_x0, dtype=float)
        self.par_amp = np.array(par_amp, dtype=float)


def link_term(kind, slots, idx_of):
    var_idx, var_pos, x0, amp = [], [], [], []
    for (v, mu, s) in slots:
        var_idx.append(idx_of(v, mu))
        var_pos.append(link_pos(v, mu))
        x0.append(v[0] / 3.0)
        amp.append(1.0 / 3.0 if mu == 1 else 0.0)
    return LTerm(kind, var_idx, var_pos, x0, amp)


def make_system(name):
    terms = []
    if name in ('tree', 'full'):
        if name == 'tree':
            idx_of = lambda v, mu: blk.locate(v, mu)[1]
            nvar = blk.NF
        else:
            idx_of = lambda v, mu: blk.locate(v, mu)[2]
            nvar = 324
        for r in blk.RES:
            for mu in range(4):
                for nu in range(mu + 1, 4):
                    terms.append(link_term('plaq', blk.plaquette_slots(r, mu, nu), idx_of))
        for nu in range(4):
            terms.append(link_term('pin', blk.pin_slots(nu), idx_of))
        if name == 'full':
            for r in blk.RES:
                if r == (0, 0, 0, 0):
                    continue
                slots = [(r, j, +1) for j in range(4)] + [(blk.add(r, j, -1), j, +1) for j in range(4)]
                terms.append(link_term('site', slots, idx_of))
    elif name == 'ghost':
        sites = [r for r in blk.RES if r != (0, 0, 0, 0)]
        sidx = {r: i for i, r in enumerate(sites)}
        nvar = 80

        def site_idx(v):
            x, r = blk.split(v)
            return sidx.get(r, -1)
        for r in blk.RES:
            for mu in range(4):
                v2 = blk.add(r, mu)
                terms.append(LTerm('glink', [site_idx(r), site_idx(v2)],
                                   [np.array(r) / 3.0, np.array(v2) / 3.0],
                                   [r[0] / 3.0], [1.0 / 3.0 if mu == 1 else 0.0]))
    else:
        raise ValueError(name)
    return nvar, terms


class Entries:
    """weighted stencil entries (i, j, delta, Delta, val)."""

    def __init__(self, n):
        self.n = n
        self.I, self.J, self.d6, self.Dl, self.val = [], [], [], [], []

    def push(self, I, J, d6, Dl, val):
        keep = np.abs(val) > 1e-14
        if keep.any():
            self.I.append(I[keep]); self.J.append(J[keep]); self.d6.append(d6[keep])
            self.Dl.append(Dl[keep]); self.val.append(val[keep])

    def close(self):
        self.I = np.concatenate(self.I); self.J = np.concatenate(self.J)
        self.d6 = np.concatenate(self.d6); self.Dl = np.concatenate(self.Dl)
        self.val = np.concatenate(self.val)
        key = np.concatenate([self.I[:, None], self.J[:, None], self.d6], axis=1)
        uniq, inv = np.unique(key, axis=0, return_inverse=True)
        self.uI, self.uJ = uniq[:, 0], uniq[:, 1]
        self.ud = uniq[:, 2:].astype(float) / 6.0
        self.inv = inv.reshape(-1)
        self.nu = len(uniq)
        return self

    def collapse(self, weights):
        out = np.zeros(self.nu, dtype=complex)
        np.add.at(out, self.inv, self.val * weights)
        return out

    def taylor(self, n):
        """values of the n-th Taylor coefficient in v = i p."""
        f = 1.0
        for j in range(2, n + 1):
            f *= j
        return self.collapse(self.Dl ** n / f)

    def finite(self, p):
        return self.collapse(np.exp(1j * p * self.Dl))

    def dense(self, vals, k, dfac=None):
        ph = np.exp(1j * (self.ud @ k))
        v = vals * ph
        if dfac is not None:
            v = v * dfac
        return sp.coo_matrix((v, (self.uI, self.uJ)), shape=(self.n, self.n)).toarray()


class System:
    def __init__(self, name, colour='c'):
        self.name = name
        self.colour = colour
        self.n, self.terms = make_system(name)
        K, V, U = Entries(self.n), Entries(self.n), Entries(self.n)
        for t in self.terms:
            T = tensors(t.kind)
            H2, H3, H4 = T['H2' + colour], T['H3' + colour], T['H4' + colour]
            act = np.where(t.var_idx >= 0)[0]
            pact = np.where(t.par_amp != 0)[0]
            s, s2 = np.meshgrid(act, act, indexing='ij')
            s, s2 = s.ravel(), s2.ravel()
            I, J = t.var_idx[s], t.var_idx[s2]
            d6 = np.rint(6 * (t.var_pos[s2] - t.var_pos[s])).astype(np.int64)
            K.push(I, J, d6, np.zeros(len(s)), H2[s, s2].astype(complex))
            for m in pact:
                V.push(I, J, d6, t.par_x0[m] - t.var_pos[s, 0],
                       H3[s, s2, m].astype(complex) * t.par_amp[m])
                for n2 in pact:
                    U.push(I, J, d6, np.full(len(s), t.par_x0[m] - t.par_x0[n2]),
                           H4[s, s2, m, n2].astype(complex) * t.par_amp[m] * t.par_amp[n2])
        self.K, self.V, self.U = K.close(), V.close(), U.close()
        self.Kv = self.K.collapse(np.ones(len(self.K.val)))
        self.cache = {}

    # --- K and its real Bloch derivatives (axes zero-based)
    def Kmat(self, k, deriv=()):
        f = np.ones(self.K.nu, dtype=complex)
        for ax in deriv:
            f = f * (1j * self.K.ud[:, ax])
        return self.K.dense(self.Kv, k, f)

    def Vt(self, n):
        key = ('V', n)
        if key not in self.cache:
            self.cache[key] = self.V.taylor(n)
        return self.cache[key]

    def Ut(self, n):
        key = ('U', n)
        if key not in self.cache:
            self.cache[key] = self.U.taylor(n)
        return self.cache[key]

    def Vcal(self, n, k, deriv=()):
        """n-th coefficient in v = i p of V_+(k -> k + p e_0), midpoint basis."""
        f = np.ones(self.V.nu, dtype=complex)
        for ax in deriv:
            f = f * (1j * self.V.ud[:, ax])
        return self.V.dense(self.Vt(n), k, f)

    def Ucal(self, n, k):
        return self.U.dense(self.Ut(n), k)

    def Vfinite(self, k, p):
        """V_+(k -> k + p e_0) at finite p: row phase e^{-i (k+p).pos_s}."""
        key = ('Vf', p)
        if key not in self.cache:
            self.cache[key] = self.V.finite(p)
        return self.V.dense(self.cache[key], k)

    def Ufinite(self, k, p):
        key = ('Uf', p)
        if key not in self.cache:
            self.cache[key] = self.U.finite(p)
        return self.U.dense(self.cache[key], k)

    # --- integrands
    def f_finite(self, k, p):
        """tr{C(k) U - C(k) V^dag C(k+p) V} at finite p (complex charged rep.)
        or the same with the real neutral blocks."""
        e0 = np.array([1.0, 0, 0, 0])
        C = np.linalg.inv(self.Kmat(k))
        Cp = np.linalg.inv(self.Kmat(k + p * e0))
        V = self.Vfinite(k, p)
        U = self.Ufinite(k, p)
        return (np.trace(C @ U) - np.trace(C @ V.conj().T @ Cp @ V)).real

    def g_parts(self, k):
        """the four pieces of g(k) = -[v^2] f in the closed-square form
        (submission L359-L366), midpoint basis."""
        C = np.linalg.inv(self.Kmat(k))
        K1 = -1j * self.Kmat(k, (0,))
        K2 = -0.5 * self.Kmat(k, (0, 0))
        V0 = -1j * self.Vcal(0, k)
        V1 = -1j * self.Vcal(1, k)
        V2 = -1j * self.Vcal(2, k)
        U2 = self.Ucal(2, k)
        CV0 = C @ V0
        t1 = -np.trace(C @ U2).real
        t2 = 2 * np.trace(C @ V0.conj().T @ C @ V2).real
        t3 = -np.trace(C @ V0.conj().T @ C @ K2 @ CV0).real
        W = V1 - K1 @ CV0
        t4 = -np.trace(W.conj().T @ C @ W @ C).real
        return np.array([t1, t2, t3, t4])

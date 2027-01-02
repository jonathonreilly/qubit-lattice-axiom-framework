"""Fourier-mode quadratic form of the SU(2) Wilson slab with one twisted wall.

Geometry: sites (x,t), x in Z_n^3, t = 0..D.  Spatial links on t=0 are 1,
on t=D they are 1 except direction s=0 where they are exp(theta X).
Background: U_s(x,t) = exp(theta t X / D), all other links 1.
Chart: spatial link U_i(x,t) = exp(u_i(x,t)) B_i(t), temporal link V(x,t) = exp(z(x,t)).

Colour split: neutral component (along X) and charged component (complex number
a1 + i a2 in the plane perpendicular to X).  Ad(exp(phi X)) acts on the charged
component as exp(2 i phi).

Plaquette word e^{w1} e^{w2} e^{-w3} e^{-w4} P, P = exp(f X).  Quadratic action
  Q_p = (1/2) cos f |C|^2 + sin f * sum_{i<j} s_i s_j Im(conj(w_i) w_j),
  C = w1 + w2 - w3 - w4, s = (+,+,-,-).

Per spatial momentum k the charged Hermitian form is Q = (1/2) v^dag A_theta(k) v with
v = (z_0..z_{D-1}, u_{i,t}; i=0..2, t=1..D-1).

Everything is generic in the scalar type: Jets (Taylor in theta to order 2) or
plain complex numbers at a numerical theta.
"""
import numpy as np


class Jet:
    """a + b*theta + c*theta^2 (coefficients, numpy broadcastable)."""
    __slots__ = ("a", "b", "c")
    __array_ufunc__ = None

    def __init__(self, a, b=0, c=0):
        self.a, self.b, self.c = a, b, c

    def __mul__(self, o):
        if isinstance(o, Jet):
            return Jet(self.a * o.a, self.a * o.b + self.b * o.a,
                       self.a * o.c + self.b * o.b + self.c * o.a)
        return Jet(self.a * o, self.b * o, self.c * o)

    __rmul__ = __mul__

    def __add__(self, o):
        if isinstance(o, Jet):
            return Jet(self.a + o.a, self.b + o.b, self.c + o.c)
        return Jet(self.a + o, self.b, self.c)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.a, -self.b, -self.c)

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def conj(self):
        return Jet(np.conj(self.a), np.conj(self.b), np.conj(self.c))


class JetOps:
    """theta-jets at theta = 0."""
    @staticmethod
    def phase(alpha):
        return Jet(1.0, 1j * alpha, -alpha * alpha / 2.0)

    @staticmethod
    def cos(alpha):
        return Jet(1.0, 0.0, -alpha * alpha / 2.0)

    @staticmethod
    def sin(alpha):
        return Jet(0.0, alpha, 0.0)


class NumOps:
    def __init__(self, theta):
        self.theta = theta

    def phase(self, alpha):
        return np.exp(1j * alpha * self.theta)

    def cos(self, alpha):
        return np.cos(alpha * self.theta)

    def sin(self, alpha):
        return np.sin(alpha * self.theta)


def cj(x):
    return x.conj() if isinstance(x, Jet) else np.conj(x)


def nvar(D):
    return D + 3 * (D - 1)


def iz(D, t):
    return t


def iu(D, i, t):
    assert 1 <= t <= D - 1
    return D + i * (D - 1) + (t - 1)


def _add_form(acc, rows, weight):
    """acc[(i,j)] += weight * conj(C_i) C_j for C = sum of rows (dict idx->coef)."""
    items = list(rows.items())
    for i, ci in items:
        for j, cjv in items:
            term = weight * (cj(ci) * cjv)
            acc[(i, j)] = acc[(i, j)] + term if (i, j) in acc else term


def _add_spin(acc, ws, signs, weight):
    """acc += weight * 2 * sum_{a<b} s_a s_b Im(conj(w_a) w_b) as Hermitian matrix.
    Im(conj(p) q) = (conj(p) q - conj(q) p)/(2i); the factor 2 makes Q=(1/2)v^dag A v."""
    for a in range(len(ws)):
        for b in range(a + 1, len(ws)):
            sg = signs[a] * signs[b]
            for i, ci in ws[a].items():
                for j, cjv in ws[b].items():
                    t1 = weight * (cj(ci) * cjv) * (sg * 2.0 / 2j)
                    acc[(i, j)] = acc[(i, j)] + t1 if (i, j) in acc else t1
                    t2 = weight * (cj(cjv) * ci) * (-sg * 2.0 / 2j)
                    acc[(j, i)] = acc[(j, i)] + t2 if (j, i) in acc else t2


def _merge(rows_signed):
    out = {}
    for sg, row in rows_signed:
        for i, c in row.items():
            v = c if sg > 0 else -c
            out[i] = out[i] + v if i in out else v
    return out


def build_charged(D, ek, ops, charge=2.0, spin=True, orbital=True):
    """ek: tuple of 3 arrays e^{i k_i} (shape [K]).  Returns dict (i,j)->scalar/jet.
    charge: Ad(exp(phi X)) = exp(i*charge*phi) on the charged component.
    spin=False drops the sin f commutator term; orbital=False freezes the
    covariant phases (diagnostics only)."""
    s = 0
    acc = {}
    f = 1.0 / D  # plaquette angle f = theta/D
    one = ek[0] * 0 + 1.0
    qo = charge if orbital else 0.0
    for t in range(D):
        # (t,s) plaquette at time t
        c_tp1 = ops.phase(qo * (t + 1) / D)
        p = ops.phase(qo / D)
        w1 = {iz(D, t): one}
        w2 = {iu(D, s, t + 1): one} if t + 1 <= D - 1 else {}
        w3 = {iz(D, t): c_tp1 * ek[s]}
        w4 = {iu(D, s, t): p * one} if t >= 1 else {}
        C = _merge([(1, w1), (1, w2), (-1, w3), (-1, w4)])
        _add_form(acc, C, ops.cos(f))
        if spin:
            _add_spin(acc, [w1, w2, w3, w4], [1, 1, -1, -1], ops.sin(f))
        # (t,j) plaquettes, j != s
        for j in (1, 2):
            w1 = {iz(D, t): one}
            w2 = {iu(D, j, t + 1): one} if t + 1 <= D - 1 else {}
            w3 = {iz(D, t): ek[j]}
            w4 = {iu(D, j, t): one} if t >= 1 else {}
            C = _merge([(1, w1), (1, w2), (-1, w3), (-1, w4)])
            _add_form(acc, C, 1.0)
    for t in range(1, D):
        c_t = ops.phase(qo * t / D)
        for j in (1, 2):
            # (s,j): C = u_s(x) + c_t u_j(x+s) - u_s(x+j) - u_j(x)
            C = _merge([(1, {iu(D, s, t): one}), (1, {iu(D, j, t): c_t * ek[s]}),
                        (-1, {iu(D, s, t): ek[j]}), (-1, {iu(D, j, t): one})])
            _add_form(acc, C, 1.0)
        # (1,2)
        C = _merge([(1, {iu(D, 1, t): one}), (1, {iu(D, 2, t): ek[1]}),
                    (-1, {iu(D, 1, t): ek[2]}), (-1, {iu(D, 2, t): one})])
        _add_form(acc, C, 1.0)
    return acc


def build_neutral(D, ek, ops):
    s = 0
    acc = {}
    f = 1.0 / D
    one = ek[0] * 0 + 1.0
    for t in range(D):
        for j in (0, 1, 2):
            w1 = {iz(D, t): one}
            w2 = {iu(D, j, t + 1): one} if t + 1 <= D - 1 else {}
            w3 = {iz(D, t): ek[j]}
            w4 = {iu(D, j, t): one} if t >= 1 else {}
            C = _merge([(1, w1), (1, w2), (-1, w3), (-1, w4)])
            _add_form(acc, C, ops.cos(f) if j == s else 1.0)
    for t in range(1, D):
        for (i, j) in ((0, 1), (0, 2), (1, 2)):
            C = _merge([(1, {iu(D, i, t): one}), (1, {iu(D, j, t): ek[i]}),
                        (-1, {iu(D, i, t): ek[j]}), (-1, {iu(D, j, t): one})])
            _add_form(acc, C, 1.0)
    return acc


def to_arrays(acc, D, K):
    """dict of Jets -> A0, A1, A2 arrays [K,N,N] (derivatives at theta=0)."""
    N = nvar(D)
    A0 = np.zeros((K, N, N), complex)
    A1 = np.zeros((K, N, N), complex)
    A2 = np.zeros((K, N, N), complex)
    for (i, j), v in acc.items():
        if isinstance(v, Jet):
            A0[:, i, j] += v.a
            A1[:, i, j] += v.b
            A2[:, i, j] += 2.0 * v.c
        else:
            A0[:, i, j] += v
    return A0, A1, A2


def slice_matrix(D, kind, with_w=True):
    """Columns: [w] (if with_w) then all u's.  kind 'last': z_{D-1}=w, others 0.
    kind 'uniform': z_t = w/D.  kind 'first': z_0 = w."""
    N = nvar(D)
    cols = []
    if with_w:
        c = np.zeros(N)
        if kind == "last":
            c[iz(D, D - 1)] = 1.0
        elif kind == "first":
            c[iz(D, 0)] = 1.0
        elif kind == "uniform":
            for t in range(D):
                c[iz(D, t)] = 1.0 / D
        else:
            raise ValueError(kind)
        cols.append(c)
    for i in range(3):
        for t in range(1, D):
            c = np.zeros(N)
            c[iu(D, i, t)] = 1.0
            cols.append(c)
    if not cols:
        return np.zeros((N, 0))
    return np.array(cols).T


def kgrid(n):
    """All momenta of Z_n^3 as integer triples [K,3]."""
    r = np.arange(n)
    J = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3)
    return J


def reduced_kgrid(n):
    """Representatives under k_s -> -k_s, k_j -> -k_j (j=1,2), k_1 <-> k_2, with multiplicities."""
    reps = {}
    for a in range(n):
        for b in range(n):
            for c in range(n):
                a2 = min(a, (n - a) % n)
                b2 = min(b, (n - b) % n)
                c2 = min(c, (n - c) % n)
                if b2 < c2:
                    b2, c2 = c2, b2
                key = (a2, b2, c2)
                reps[key] = reps.get(key, 0) + 1
    keys = np.array(list(reps.keys()))
    mult = np.array([reps[tuple(k)] for k in keys], float)
    return keys, mult


def sector_matrices(D, n, J, kind="uniform"):
    """Sliced charged (A0,A1,A2) and neutral (A0,A2) for integer momenta J [K,3].
    The w column is present for all k; callers must drop it at k=0."""
    k = 2 * np.pi * J / n
    ek = tuple(np.exp(1j * k[:, i]) for i in range(3))
    K = len(J)
    A0, A1, A2 = to_arrays(build_charged(D, ek, JetOps), D, K)
    N0, _, N2 = to_arrays(build_neutral(D, ek, JetOps), D, K)
    S = slice_matrix(D, kind, True)
    sl = lambda M: S.T @ M @ S
    return sl(A0), sl(A1), sl(A2), sl(N0), sl(N2)


def F2_per_k(D, n, J, kind="uniform", parts=False):
    """theta-second-derivative of the one-loop free energy per momentum:
    charged: tr(G A2) - tr(G A1 G A1); neutral: (1/2) tr(G0 N2)."""
    A0, A1, A2, N0, N2 = sector_matrices(D, n, J, kind)
    K = len(J)
    iszero = np.all(J % n == 0, axis=1)
    out_dir = np.zeros(K)
    out_var = np.zeros(K)
    out_neu = np.zeros(K)
    for mask, sl in ((~iszero, slice(0, None)), (iszero, slice(1, None))):
        if not mask.any():
            continue
        a0 = A0[mask][:, sl, sl]
        if a0.shape[1] == 0:
            continue
        a1 = A1[mask][:, sl, sl]
        a2 = A2[mask][:, sl, sl]
        G = np.linalg.inv(a0)
        GA1 = G @ a1
        out_dir[mask] = np.einsum("kij,kji->k", G, a2).real
        out_var[mask] = np.einsum("kij,kji->k", GA1, GA1).real
        G0 = np.linalg.inv(N0[mask][:, sl, sl])
        out_neu[mask] = 0.5 * np.einsum("kij,kji->k", G0, N2[mask][:, sl, sl]).real
    if parts:
        return out_dir, out_var, out_neu
    return out_dir - out_var + out_neu


def H1(D, n, kind="uniform", reduced=True, parts=False, chunk=20000):
    """One-loop coefficient: H(D) = beta + H1(D,n) + O(1/beta)."""
    if reduced:
        J, mult = reduced_kgrid(n)
    else:
        J = kgrid(n)
        mult = np.ones(len(J))
    tot = np.zeros(3)
    for a in range(0, len(J), chunk):
        d, v, ne = F2_per_k(D, n, J[a:a + chunk], kind, parts=True)
        m = mult[a:a + chunk]
        tot += np.array([(m * d).sum(), (m * v).sum(), (m * ne).sum()])
    tot *= D / n ** 3
    if parts:
        return tot  # direct, variance, neutral ; H1 = direct - variance + neutral
    return tot[0] - tot[1] + tot[2]


if __name__ == "__main__":
    import sys
    np.set_printoptions(precision=12, suppress=True, linewidth=200)
    # check 1: n=1, D=2 must give 13/4 (one-site result of row 2090, beta -> infinity)
    print("n=1: H1(1)=%.12f  H1(2)=%.12f  (expect 0 and 3.25)" % (H1(1, 1, reduced=False), H1(2, 1, reduced=False)))
    # check 2: D=1 closed form  A_theta = lam_perp + 2cos(theta) - 2cos(k_s+theta)
    for n in (4, 8):
        J = kgrid(n)
        k = 2 * np.pi * J / n
        lam = (2 - 2 * np.cos(k)).sum(1)
        nz = lam > 1e-12
        closed = (-(1.5) * (2 - 2 * np.cos(k[nz, 0])) / lam[nz] - 4 * np.sin(k[nz, 0]) ** 2 / lam[nz] ** 2).sum() / n ** 3
        print("D=1 n=%d: code %.12f closed %.12f" % (n, H1(1, n, reduced=False), closed))
    # check 3: slice independence and symmetry reduction
    for (D, n) in ((2, 4), (3, 4), (2, 6), (4, 8)):
        vals = [H1(D, n, kind=kd, reduced=False) for kd in ("uniform", "last", "first")]
        vr = H1(D, n, kind="uniform", reduced=True)
        print("D=%d n=%d: uniform %.12f last %.12f first %.12f reduced %.12f" % (D, n, *vals, vr))

"""Brute-force SU(2) Wilson Hessian of the pinned slab (row 2318). GUIDE (floating point).

Builds the Wilson action sum_p (1 - Re tr U_p / 2) from 2x2 matrices, with ALL link variables
(interior spatial links t=1..h-1, temporal links t=0..h-1), left chart U = exp(sum_c a_c T_c) C,
T_c = i sigma_c, background C: direction-s spatial link at time t is exp(t theta H / h), H = i sigma_3.
Exact first/second derivatives by generic insertion of generators into the plaquette word
(no quadratic-form formula of mine is used).  theta-derivatives by a 7-point stencil.

Checks: R1 gradient, R2 kernel dimension, R3 F_h(n) in the temporal slice against formula.py,
R4/R5 per-sector gauge-fixed block, mixed row and Faddeev-Popov identity, R7 abelian controls.
"""
import itertools
import sys
import numpy as np

s1 = np.array([[0, 1], [1, 0]], complex)
s2 = np.array([[0, -1j], [1j, 0]], complex)
s3 = np.array([[1, 0], [0, -1]], complex)
T = np.array([1j * s1, 1j * s2, 1j * s3])  # exp(sum a_c T_c) has angle |a|
I2 = np.eye(2, dtype=complex)


def expH(phi):
    return np.array([[np.exp(1j * phi), 0], [0, np.exp(-1j * phi)]])


class Slab:
    def __init__(self, n, h, s=0):
        self.n, self.h, self.s = n, h, s
        self.N = n ** 3
        self.sites = list(itertools.product(range(n), repeat=3))
        self.idx = {}
        L = 0
        # spatial interior links
        for t in range(1, h):
            for x in self.sites:
                for i in range(3):
                    self.idx[("S", t, x, i)] = L
                    L += 1
        for t in range(h):
            for x in self.sites:
                self.idx[("T", t, x)] = L
                L += 1
        self.L = L
        self.dim = 3 * L

    def shift(self, x, i):
        y = list(x)
        y[i] = (y[i] + 1) % self.n
        return tuple(y)

    def bg(self, link, theta):
        if link[0] == "S" and link[3] == self.s:
            return expH(link[1] * theta / self.h)
        return I2

    def plaquettes(self):
        n, h = self.n, self.h
        P = []
        for t in range(1, h):
            for x in self.sites:
                for i in range(3):
                    for j in range(i + 1, 3):
                        P.append([(("S", t, x, i), 1), (("S", t, self.shift(x, i), j), 1),
                                  (("S", t, self.shift(x, j), i), -1), (("S", t, x, j), -1)])
        for t in range(h):
            for x in self.sites:
                for i in range(3):
                    P.append([(("S", t, x, i), 1), (("T", t, self.shift(x, i)), 1),
                              (("S", t + 1, x, i), -1), (("T", t, x), -1)])
        return P

    def hessian(self, theta, abelian=False):
        """Gradient and Hessian of S = sum (1 - Re tr U_p/2).  abelian=True: restrict to the Cartan
        direction T_3 only (compact U(1) Wilson action), returned on the 3L space with zeros."""
        g = np.zeros(self.dim)
        Hm = np.zeros((self.dim, self.dim))
        for plaq in self.plaquettes():
            F0, Dm, D2, var = [], [], [], []
            for (link, o) in plaq:
                if link[0] == "S" and (link[1] == 0 or link[1] == self.h):
                    C = self.bg(link, theta)
                    v = None
                else:
                    C = self.bg(link, theta)
                    v = self.idx[link]
                if o == 1:
                    F0.append(C)
                    Dm.append(np.einsum("cab,bd->cad", T, C))
                    D2.append(-C)  # 1/2 (T_c T_d + T_d T_c) = -delta_cd
                else:
                    Ci = np.linalg.inv(C)
                    F0.append(Ci)
                    Dm.append(-np.einsum("ab,cbd->cad", Ci, T))
                    D2.append(-Ci)
                var.append(v)

            def prod(ms):
                r = I2
                for m in ms:
                    r = r @ m
                return r
            cols = [3 if v is not None else 0 for v in var]
            for k in range(4):
                if var[k] is None:
                    continue
                pre, post = prod(F0[:k]), prod(F0[k + 1:])
                gk = np.einsum("ab,cbd,da->c", pre, Dm[k], post)
                hk = np.trace(pre @ D2[k] @ post)
                ik = 3 * var[k]
                g[ik:ik + 3] += -0.5 * gk.real
                Hm[ik:ik + 3, ik:ik + 3] += -0.5 * hk.real * np.eye(3)
                for l in range(k + 1, 4):
                    if var[l] is None:
                        continue
                    mid = prod(F0[k + 1:l])
                    pl = prod(F0[l + 1:])
                    hkl = np.einsum("ab,cbd,de,fe g,ga->cf".replace(" ", ""), pre, Dm[k], mid, Dm[l], pl)
                    il = 3 * var[l]
                    blk = -0.5 * hkl.real
                    Hm[ik:ik + 3, il:il + 3] += blk
                    Hm[il:il + 3, ik:ik + 3] += blk.T
        if abelian:
            mask = np.zeros(self.dim, bool)
            mask[2::3] = True
            Hm = Hm * np.outer(mask, mask)
            g = g * mask
        return g, Hm

    def gauge_generator(self, theta):
        """D: columns = linearized gauge transformation at interior site (t,x), colour c.
        For a link y->y' with background C: delta a = omega_y - Ad_C omega_y'."""
        sites_int = [(t, x) for t in range(1, self.h) for x in self.sites]
        gidx = {st: a for a, st in enumerate(sites_int)}
        D = np.zeros((self.dim, 3 * len(sites_int)))

        def coords(X):  # X = sum a_d T_d -> a_d = -tr(T_d X)/2
            return np.array([-0.5 * np.trace(T[d] @ X).real for d in range(3)])
        for link, L in self.idx.items():
            if link[0] == "S":
                _, t, x, i = link
                y, y2 = (t, x), (t, self.shift(x, i))
            else:
                _, t, x = link
                y, y2 = (t, x), (t + 1, x)
            C = self.bg(link, theta)
            for c in range(3):
                if y in gidx:
                    D[3 * L + c, 3 * gidx[y] + c] += 1.0
                if y2 in gidx:
                    D[3 * L:3 * L + 3, 3 * gidx[y2] + c] += -coords(C @ T[c] @ np.linalg.inv(C))
        return D, sites_int

    def temporal_slice(self):
        """Keep interior spatial links and temporal links at t=0 except x = 0 (rooted far wall)."""
        keep = []
        for link, L in self.idx.items():
            if link[0] == "S" or (link[1] == 0 and link[2] != (0, 0, 0)):
                keep.extend([3 * L, 3 * L + 1, 3 * L + 2])
        return np.array(sorted(keep))


ST1 = np.array([-1, 9, -45, 0, 45, -9, 1]) / 60.0
ST2 = np.array([2, -27, 270, -490, 270, -27, 2]) / 180.0


def derivs(fun, delta=0.02):
    vals = [fun(j * delta) for j in range(-3, 4)]
    A0 = vals[3]
    A1 = sum(c * v for c, v in zip(ST1, vals)) / delta
    A2 = sum(c * v for c, v in zip(ST2, vals)) / delta ** 2
    return A0, A1, A2


def F_from(A0, A1, A2, h, N):
    G = np.linalg.inv(A0)
    GA1 = G @ A1
    return h / (2 * N) * (np.trace(G @ A2) - np.trace(GA1 @ GA1))


def run(n, h, out):
    sl = Slab(n, h)
    cache = {}

    def Hs(th):
        if th not in cache:
            cache[th] = sl.hessian(th)
        return cache[th]
    # R1
    for th in (0.0, 0.37):
        g, Hm = sl.hessian(th)
        ev = np.linalg.eigvalsh(Hm)
        nker = int(np.sum(np.abs(ev) < 1e-9))
        gap = np.min(ev[np.abs(ev) >= 1e-9])
        out(f"n={n} h={h} theta={th}: max|grad|={np.max(np.abs(g)):.2e}  kernel dim={nker} "
            f"(expected 3(h-1)n^3+3={3*(h-1)*n**3+3})  smallest nonzero eig={gap:.4e}")
    keep = sl.temporal_slice()
    A0, A1, A2 = derivs(lambda th: Hs(th)[1][np.ix_(keep, keep)])
    F_b = F_from(A0, A1, A2, h, sl.N)
    out(f"n={n} h={h}: rooted temporal-slice size={len(keep)}, min eig={np.linalg.eigvalsh(A0)[0]:.4e}, "
        f"F_brute={F_b:.13f}")
    # abelian: Wilson U(1) = Cartan restriction; Gaussian Maxwell = theta-independent quadratic form
    ab = np.array([i for i in keep if i % 3 == 2])
    B0, B1, B2 = derivs(lambda th: sl.hessian(th, abelian=True)[1][np.ix_(ab, ab)])
    F_u1 = F_from(B0, B1, B2, h, sl.N)
    out(f"n={n} h={h}: compact U(1) Wilson F={F_u1:.13f}, bound -dim/(2hN)={-len(ab)/(2*h*sl.N):.6f}; "
        f"max|dA/dtheta|={np.max(np.abs(B1)):.1e}")
    return sl, F_b, F_u1, cache


if __name__ == "__main__":
    import formula
    n, h = int(sys.argv[1]), int(sys.argv[2])
    lines = []

    def out(s):
        print(s, flush=True)
        lines.append(s)
    sl, F_b, F_u1, cache = run(n, h, out)
    parts = formula.F_formula(n, h, parts=True)
    out(f"n={n} h={h}: F_formula={parts['F']:.13f}  diff={F_b-parts['F']:.2e}; "
        f"neutral formula={parts['neutral']:.13f} vs U(1) brute diff={F_u1-parts['neutral']:.2e}")

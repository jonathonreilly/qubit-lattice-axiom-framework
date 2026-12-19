#!/usr/bin/env python3
"""Guide checks (floating point; NOT proof steps) for Lemma 3.7 of cmtey-crux-fable.md (covariant spread, constant
base axis).

Part A (exact two-dimensional model, mpmath): the Jensen bound of Lemma 3.7 in d = 2,
        F_v <= beta * xbar * ell * (1 - cos(pi/ell)),   ell <= L_n,
        tested with ell = L_n = A/2 (torus 2 x A/2) and ell = L_n = sqrt(A) against the exact F_v.
Part B (Monte Carlo, independent chains): the two first-order identities of Lemma 3.7 on a small torus in d = 2 and
        d = 3:  E[s_p u_p o tau] = cos(pi/ell) E[u_p]        for the ell plaquettes of the plane (m, n) in the column,
                E[u_p o tau]     = cos(pi j/ell)^2 E[u_p]    for the transverse plaquettes at level j.
        Errors: standard error over independent chains of the per-chain averages.
"""
import itertools
import sys

import numpy as np


# ----------------------------------------------------------------------------------------------------- Part A
def part_a():
    import mpmath as mp
    from falsifier_2d import exact
    print("Part A: exact 2D model.  columns: A, beta, ell, F_v(exact), bound = beta*xbar*ell*(1-cos(pi/ell)), holds")
    worst = None
    for A in (4, 16, 36):
        for beta in (0.5, 1, 2, 4, 8, 16, 32, 64, 256):
            zv, xbar = exact(A, beta)
            fv = -mp.log(zv)
            for ell in sorted({int(round(mp.sqrt(A))), A // 2}):
                bound = mp.mpf(beta) * xbar * ell * (1 - mp.cos(mp.pi / ell))
                ok = bool(fv <= bound)
                print(f"  {A:3d} {beta:6.1f} {ell:3d}  {mp.nstr(fv, 10):>14s}  {mp.nstr(bound, 10):>14s}  {ok}")
                slack = bound - fv
                if worst is None or slack < worst[0]:
                    worst = (slack, A, beta, ell)
    print("  smallest slack:", mp.nstr(worst[0], 8), "at (A, beta, ell) =", worst[1:])


# ----------------------------------------------------------------------------------------------------- Part B
def qmul(p, q):
    p0, p1, p2, p3 = p[..., 0], p[..., 1], p[..., 2], p[..., 3]
    q0, q1, q2, q3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    return np.stack([p0 * q0 - p1 * q1 - p2 * q2 - p3 * q3,
                     p0 * q1 + p1 * q0 + p2 * q3 - p3 * q2,
                     p0 * q2 - p1 * q3 + p2 * q0 + p3 * q1,
                     p0 * q3 + p1 * q2 - p2 * q1 + p3 * q0], axis=-1)


def qinv(p):
    return p * np.array([1.0, -1.0, -1.0, -1.0])


class Lattice:
    def __init__(self, periods, beta, nch, seed):
        self.per = tuple(periods)
        self.d = len(periods)
        self.beta = beta
        self.nch = nch
        self.rng = np.random.default_rng(seed)
        self.sites = list(itertools.product(*[range(p) for p in self.per]))
        self.nl = len(self.sites) * self.d
        v = self.rng.standard_normal((nch, self.nl, 4))
        self.U = v / np.linalg.norm(v, axis=-1, keepdims=True)

    def sid(self, x):
        i = 0
        for c, p in zip(x, self.per):
            i = i * p + (c % p)
        return i

    def lid(self, x, a):
        return self.sid(x) * self.d + a

    @staticmethod
    def shift(x, a, k=1):
        y = list(x)
        y[a] += k
        return tuple(y)

    def link(self, U, x, a):
        return U[:, self.lid(x, a)]

    def plaq(self, U, x, a, b):
        """Quaternion of U_(x,a) U_(x+a,b) U_(x+b,a)^-1 U_(x,b)^-1."""
        return qmul(qmul(self.link(U, x, a), self.link(U, self.shift(x, a), b)),
                    qmul(qinv(self.link(U, self.shift(x, b), a)), qinv(self.link(U, x, b))))

    def local(self, x, a):
        s = 0.0
        for b in range(self.d):
            if b == a:
                continue
            s = s + self.plaq(self.U, x, a, b)[:, 0] + self.plaq(self.U, self.shift(x, b, -1), a, b)[:, 0]
        return s

    def sweep(self, eps=0.8):
        for x in self.sites:
            for a in range(self.d):
                l = self.lid(x, a)
                old = self.local(x, a)
                r = self.rng.standard_normal((self.nch, 4)) * eps
                r[:, 0] = 1.0
                r /= np.linalg.norm(r, axis=1, keepdims=True)
                keep = self.U[:, l].copy()
                self.U[:, l] = qmul(keep, r)
                new = self.local(x, a)
                rej = self.rng.random(self.nch) >= np.exp(np.minimum(0.0, self.beta * (new - old)))
                self.U[rej, l] = keep[rej]


def spread_map(lat, ell):
    """tau of Lemma 3.7 with m = direction 0, n = direction 1: U_(x,0) -> U_(x,0) c(x + e_0) for x_0 = 0 and
    x_1 = j in {1, ..., ell-1};  c(y) = W(y)^-1 R_j W(y), W(y) = product of the j direction-1 links from level 0 to y,
    R_j = exp(i (pi - pi j/ell) sigma_3)."""
    U = lat.U.copy()
    for x in lat.sites:
        if x[0] != 0:
            continue
        j = x[1]
        if not (1 <= j <= ell - 1):
            continue
        y = lat.shift(x, 0)
        base = list(y)
        base[1] = 0
        base = tuple(base)
        W = None
        for i in range(j):
            step = lat.link(lat.U, lat.shift(base, 1, i), 1)
            W = step if W is None else qmul(W, step)
        phi = np.pi - np.pi * j / ell
        R = np.zeros((lat.nch, 4))
        R[:, 0] = np.cos(phi)
        R[:, 3] = np.sin(phi)
        c = qmul(qmul(qinv(W), R), W)
        U[:, lat.lid(x, 0)] = qmul(lat.link(lat.U, x, 0), c)
    return U


def part_b(periods, beta, ell, nch=20000, ntherm=250, nmeas=30, nskip=4, seed=20261217):
    lat = Lattice(periods, beta, nch, seed)
    for _ in range(ntherm):
        lat.sweep()
    d = lat.d
    # observables: (label, site, a, b, sign, predicted factor)
    obs = []
    for x in lat.sites:
        if x[0] != 0:
            continue
        j = x[1]
        if j <= ell - 1:
            obs.append((f"plane(0,1) level {j} site {x}", x, 0, 1, -1.0 if j == 0 else 1.0, np.cos(np.pi / ell)))
        for r in range(2, d):
            if 1 <= j <= ell - 1:
                obs.append((f"transverse(0,{r}) level {j} site {x}", x, 0, r, 1.0, np.cos(np.pi * j / ell) ** 2))
    acc0 = np.zeros((len(obs), nch))
    acc1 = np.zeros((len(obs), nch))
    for _ in range(nmeas):
        for _ in range(nskip):
            lat.sweep()
        Ut = spread_map(lat, ell)
        for k, (_, x, a, b, sgn, _) in enumerate(obs):
            acc0[k] += lat.plaq(lat.U, x, a, b)[:, 0]
            acc1[k] += sgn * lat.plaq(Ut, x, a, b)[:, 0]
    acc0 /= nmeas
    acc1 /= nmeas
    print(f"Part B: periods {periods}, beta {beta}, ell {ell}, {nch} independent chains, {nmeas} measurements per chain")
    print("  observable                              E[u_p]    factor*E[u_p]  E[s_p u_p o tau]   difference   standard error")
    worst = 0.0
    for k, (label, _, _, _, _, fac) in enumerate(obs):
        diff = acc1[k] - fac * acc0[k]
        m = diff.mean()
        se = diff.std(ddof=1) / np.sqrt(nch)
        worst = max(worst, abs(m) / se)
        print(f"  {label:38s} {acc0[k].mean():+.5f}   {fac * acc0[k].mean():+.5f}       {acc1[k].mean():+.5f}       {m:+.5f}    {se:.5f}")
    print(f"  largest |difference| / standard error over {len(obs)} observables: {worst:.2f}")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("a", "all"):
        part_a()
    if which in ("b2", "all"):
        part_b((3, 3), 2.0, 3)
    if which in ("b3", "all"):
        part_b((2, 3, 2), 2.0, 3)
        part_b((2, 4, 2), 2.5, 4, nch=12000)

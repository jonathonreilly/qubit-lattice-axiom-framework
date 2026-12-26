#!/usr/bin/env python3
"""Guide 1 of check 2563 (a guide, never a proof step).

Object. A finite layered model with the incidence structure that J's sections
1 and 5 use, and nothing else of the Wilson law:

    t      one hidden variable of the row towards Q (the "environment")
    y_i    the copy of link i in the row towards Q            (2 states)
    x_i    link i of one colour of the measured row           (3 states)
    z_i    the copy of link i in the row away from Q          (2 states)

    weight  rho(t) * prod_i psi_i(y_i,t) phi_i(x_i,y_i) chi_i(x_i,z_i) * omega(z)

    g      an arbitrary function of (y,t)        (the previous prediction)
    f      E[g | x]                              (the prediction of the row)
    L_i    fibrewise projection in x_i, given everything else, onto ONE
           centred probe that depends on the "staple" (y_i,z_i)

Given x the pair (y,t) is independent of z (two arcs). Given W=(t,z) the pairs
(x_i,y_i) are independent. Given x the y_i are NOT independent (through t).

Directions and failure criteria, fixed before the first run.
 A. (J1)  sum_A (2^|A|-1) ||Pi_A G||^2 <= ||g-G||^2, G=E[g|W,x].
          ADVERSE to (J1) if violated by more than 1e-9 relative in any instance.
 B. (J1)  ||g-G||^2 + ||G-f||^2 = ||g-f||^2.     ADVERSE if off by > 1e-9 rel.
 C. (J3)  |sqrt Q_v(f) - sqrt Q_v(e)| <= sqrt(sup v_k/(2^k-1)) ||g-G||,
          v_k=k(k-1) and v_k=k 1_{k>1}.          ADVERSE if violated > 1e-9.
 D. (J15) sum_p ||L_i L_l f||^2 = E[(g-f) sum_p u_p]  (unordered pairs).
          ADVERSE to (J15) if off by more than 1e-9 relative in any instance.
          Also: <G_A, z_p> = 0 for A={i},{l},p.   ADVERSE if > 1e-9.
 E. J's scope check: if psi does not depend on t (copies independent given x)
          then J/2 <= delta^-.                    ADVERSE if violated > 1e-9.
 F. My reading (not J's claim): (J15) is an identity only after averaging x.
          I print the largest pointwise-in-x mismatch; if it is < 1e-9 in all
          instances my reading "averaged, not conditional" is unsupported.
 G. Hidden label family (psi strongly t-dependent, g = indicator of t):
          my reading is that J/I and ||sum_p u_p||^2 / Z grow with the number
          of sites n while (J1) for G stays true with e carrying everything.
          Unsupported if J/I does not increase from n=2 to n=6.
"""
import itertools
import sys
import numpy as np

rng = np.random.default_rng(2563)


class Model:
    def __init__(self, n, T=2, label_strength=1.0, indep=False, zdim=2, kx=3):
        self.n, self.T, self.kx, self.zdim = n, T, kx, zdim
        self.ax_x = list(range(0, n))
        self.ax_y = list(range(n, 2 * n))
        self.ax_z = list(range(2 * n, 3 * n))
        self.ax_t = 3 * n
        self.shape = (kx,) * n + (2,) * n + (zdim,) * n + (T,)
        nd = 3 * n + 1

        def emb(arr, axes):
            shp = [1] * nd
            for a, s in zip(axes, arr.shape):
                shp[a] = s
            # arr axes are given in increasing order of target axes
            return arr.reshape(shp)

        self.emb = emb
        w = np.ones(self.shape)
        rho = rng.uniform(0.5, 1.5, size=T)
        w = w * emb(rho, [self.ax_t])
        for i in range(n):
            if indep:
                psi = np.repeat(rng.uniform(0.3, 1.7, size=(2, 1)), T, axis=1)
            else:
                psi = np.exp(label_strength * rng.normal(size=(2, T)))
            phi = np.exp(rng.normal(size=(kx, 2)))
            chi = np.exp(rng.normal(size=(kx, zdim)))
            w = w * emb(psi, [self.ax_y[i], self.ax_t])
            w = w * emb(phi, [self.ax_x[i], self.ax_y[i]])
            w = w * emb(chi, [self.ax_x[i], self.ax_z[i]])
        omega = np.exp(0.7 * rng.normal(size=(zdim,) * n))
        w = w * emb(omega, self.ax_z)
        self.P = w / w.sum()
        # probes: one centred function of x_i for each staple (y_i,z_i)
        self.ell = []
        for i in range(n):
            c = rng.normal(size=(kx, 2, zdim))
            c = emb(c, [self.ax_x[i], self.ax_y[i], self.ax_z[i]]) * np.ones(self.shape)
            m = self.cexp(c, [self.ax_x[i]])
            c0 = c - m
            v = self.cexp(c0 * c0, [self.ax_x[i]])
            self.ell.append(c0 / np.sqrt(v))

    def cexp(self, F, axes):
        """E[F | all variables except those on `axes`], broadcast to full shape."""
        axes = tuple(axes)
        if not axes:
            return F * np.ones(self.shape)
        num = (F * self.P).sum(axis=axes, keepdims=True)
        den = self.P.sum(axis=axes, keepdims=True)
        return (num / den) * np.ones(self.shape)

    def given(self, F, keep):
        """E[F | variables on `keep`]."""
        allax = set(range(3 * self.n + 1))
        return self.cexp(F, sorted(allax - set(keep)))

    def L(self, i, F):
        return self.ell[i] * self.cexp(self.ell[i] * F, [self.ax_x[i]])

    def PiA(self, A, F):
        out = F * np.ones(self.shape)
        for i in range(self.n):
            LF = self.L(i, out)
            out = LF if i in A else out - LF
        return out

    def nrm2(self, F):
        return float((self.P * F * F).sum())

    def ip(self, F, G):
        return float((self.P * F * G).sum())


def run_instance(n, **kw):
    M = Model(n, **kw)
    res = {}
    yt = M.ax_y + [M.ax_t]
    g = rng.normal(size=(2,) * n + (M.T,))
    g = M.emb(g, yt) * np.ones(M.shape)
    f = M.given(g, M.ax_x)
    # W = (t, z): integrate y only
    G = M.cexp(g, M.ax_y)
    e = G - f
    subsets = [frozenset(s) for k in range(n + 1) for s in itertools.combinations(range(n), k)]
    qG = {A: M.nrm2(M.PiA(A, G)) for A in subsets}
    qf = {A: M.nrm2(M.PiA(A, f)) for A in subsets}
    qe = {A: M.nrm2(M.PiA(A, e)) for A in subsets}
    lhs = sum((2 ** len(A) - 1) * qG[A] for A in subsets)
    rhs = M.nrm2(g - G)
    res["A_ratio"] = lhs / rhs
    res["B_err"] = abs(rhs + M.nrm2(e) - M.nrm2(g - f)) / M.nrm2(g - f)
    worstC = -np.inf
    for v, sup in ((lambda k: k * (k - 1), max(k * (k - 1) / (2 ** k - 1) for k in range(1, n + 1))),
                   (lambda k: k if k > 1 else 0, max([k / (2 ** k - 1) for k in range(2, n + 1)] + [0.0]))):
        Qf = sum(v(len(A)) * qf[A] for A in subsets)
        Qe = sum(v(len(A)) * qe[A] for A in subsets)
        worstC = max(worstC, abs(np.sqrt(Qf) - np.sqrt(Qe)) - np.sqrt(sup * rhs))
    res["C_slack"] = worstC  # must be <= 0
    # degree sums
    U = sum(qf[A] for A in subsets if A)
    I = sum(len(A) * qf[A] for A in subsets)
    J = sum(len(A) * (len(A) - 1) * qf[A] for A in subsets)
    I_direct = sum(M.nrm2(M.L(i, f)) for i in range(n))
    res["I_check"] = abs(I - I_direct) / max(I, 1e-300)
    # (J15)
    D1 = g - f
    Zj, pair_sum, G_orth, pointwise = 0.0, np.zeros(M.shape), 0.0, 0.0
    upsum = np.zeros(M.shape)
    Zcond = 0.0
    for i, l in itertools.combinations(range(n), 2):
        zp = M.L(i, M.L(l, f))
        Zj += M.nrm2(zp)
        keep_p = M.ax_x + [M.ax_y[i], M.ax_y[l]]
        psi = M.given(zp, keep_p) - M.given(zp, M.ax_x)
        Pi = M.given(psi, M.ax_x + [M.ax_y[i]]) - M.given(psi, M.ax_x)
        Pl = M.given(psi, M.ax_x + [M.ax_y[l]]) - M.given(psi, M.ax_x)
        up = psi - Pi - Pl
        upsum += up
        Zcond += M.nrm2(psi)
        for A in ([i], [l], [i, l]):
            GA = M.given(g, M.ax_x + [M.ax_y[a] for a in A])
            G_orth = max(G_orth, abs(M.ip(GA, zp)))
        # pointwise in x: E[zp^2 | x] against E[D1 up | x]
        pw = M.given(zp * zp, M.ax_x) - M.given(D1 * up, M.ax_x)
        pair_sum = pair_sum + pw
    res["J_half_check"] = abs(Zj - J / 2) / max(J / 2, 1e-300)
    res["D_err"] = abs(Zj - M.ip(D1, upsum)) / max(Zj, 1e-300)
    res["D_Gorth"] = G_orth / max(np.sqrt(M.nrm2(g)) * np.sqrt(Zj), 1e-300)
    res["F_pointwise"] = float(np.abs(pair_sum).max()) / max(Zj, 1e-300)
    dm = M.nrm2(D1)
    res["delta"] = dm
    res["U"], res["I"], res["J"] = U, I, J
    res["usum2_over_Z"] = M.nrm2(upsum) / max(Zcond, 1e-300)
    res["Zcond_over_Zj"] = Zcond / max(Zj, 1e-300)
    res["CS_slack"] = Zj * Zj - dm * M.nrm2(upsum)  # must be <= 0
    res["E_slack"] = J / 2 - dm  # must be <= 0 in the independent case
    res["e_share"] = M.nrm2(e) / max(M.nrm2(g - f), 1e-300)
    return res


def hidden_label(n, strength):
    """g = indicator of t=1, psi strongly t-dependent, no z (zdim=1)."""
    M = Model(n, T=2, label_strength=strength, zdim=1)
    g = M.emb(np.array([0.0, 1.0]), [M.ax_t]) * np.ones(M.shape)
    f = M.given(g, M.ax_x)
    subsets = [frozenset(s) for k in range(n + 1) for s in itertools.combinations(range(n), k)]
    qf = {A: M.nrm2(M.PiA(A, f)) for A in subsets}
    U = sum(qf[A] for A in subsets if A)
    I = sum(len(A) * qf[A] for A in subsets)
    J = sum(len(A) * (len(A) - 1) * qf[A] for A in subsets)
    D1 = g - f
    upsum, Zcond = np.zeros(M.shape), 0.0
    for i, l in itertools.combinations(range(n), 2):
        zp = M.L(i, M.L(l, f))
        psi = M.given(zp, M.ax_x + [M.ax_y[i], M.ax_y[l]]) - M.given(zp, M.ax_x)
        Pi = M.given(psi, M.ax_x + [M.ax_y[i]]) - M.given(psi, M.ax_x)
        Pl = M.given(psi, M.ax_x + [M.ax_y[l]]) - M.given(psi, M.ax_x)
        upsum += psi - Pi - Pl
        Zcond += M.nrm2(psi)
    G = M.cexp(g, M.ax_y)
    qG_nonempty = sum(M.nrm2(M.PiA(A, G)) for A in subsets if A)
    return dict(n=n, U=U, I=I, J=J, delta=M.nrm2(D1), usum2_over_Z=M.nrm2(upsum) / max(Zcond, 1e-300),
                J_over_I=J / max(I, 1e-300), I_over_U=I / max(U, 1e-300), qG_nonempty=qG_nonempty,
                JJ_bound=(J / 2) ** 2 / max(M.nrm2(D1) * M.nrm2(upsum), 1e-300))


def main():
    out = []
    worst = dict(A=0.0, B=0.0, C=-np.inf, D=0.0, Dg=0.0, E=-np.inf, Fmin=np.inf, CS=-np.inf, Ichk=0.0, Jchk=0.0)
    cnt = 0
    for n in (2, 3, 4):
        for strength in (0.3, 1.0, 3.0):
            for rep in range(12 if n < 4 else 5):
                r = run_instance(n, label_strength=strength)
                cnt += 1
                worst["A"] = max(worst["A"], r["A_ratio"])
                worst["B"] = max(worst["B"], r["B_err"])
                worst["C"] = max(worst["C"], r["C_slack"])
                worst["D"] = max(worst["D"], r["D_err"])
                worst["Dg"] = max(worst["Dg"], r["D_Gorth"])
                worst["Fmin"] = min(worst["Fmin"], r["F_pointwise"])
                worst["CS"] = max(worst["CS"], r["CS_slack"])
                worst["Ichk"] = max(worst["Ichk"], r["I_check"])
                worst["Jchk"] = max(worst["Jchk"], r["J_half_check"])
    out.append(f"general instances: {cnt}")
    out.append(f"A  max of sum(2^|A|-1)||Pi_A G||^2 / ||g-G||^2      = {worst['A']:.6f}  (must be <= 1)")
    out.append(f"B  max relative error of the Pythagoras identity   = {worst['B']:.2e}")
    out.append(f"C  max slack of (J3) (must be <= 0)                 = {worst['C']:.3e}")
    out.append(f"   bookkeeping: I by components vs sum_i ||L_i f||^2 = {worst['Ichk']:.2e}; J/2 vs unordered pairs = {worst['Jchk']:.2e}")
    out.append(f"D  max relative error of (J15)                      = {worst['D']:.2e}")
    out.append(f"D  max normalised |<G_A, z_p>|                      = {worst['Dg']:.2e}")
    out.append(f"F  min over instances of the largest pointwise-in-x mismatch of (J15) / Z_j = {worst['Fmin']:.3e}")
    out.append(f"   Cauchy-Schwarz Z_j^2 <= delta * ||sum u_p||^2, max slack (<= 0) = {worst['CS']:.3e}")
    # E: independent copies
    wE, cntE = -np.inf, 0
    for n in (2, 3, 4):
        for rep in range(10 if n < 4 else 4):
            r = run_instance(n, indep=True)
            cntE += 1
            wE = max(wE, r["E_slack"] / r["delta"])
            worst["D"] = max(worst["D"], r["D_err"])
    out.append(f"E  independent copies, {cntE} instances: max (J/2 - delta^-)/delta^- = {wE:.4f}  (must be <= 0)")
    out.append(f"   (J15) max relative error including these           = {worst['D']:.2e}")
    # G: hidden label
    out.append("G  hidden label family (g = indicator of t), label strength 2.5:")
    out.append("   n   I/U      J/I      ||sum u_p||^2/Z   (J/2)^2/(delta ||sum u||^2)   sum_{A nonempty}||Pi_A G||^2")
    JI = {}
    for n in (2, 3, 4, 5, 6):
        vals = [hidden_label(n, 2.5) for _ in range(6)]
        med = lambda k: float(np.median([v[k] for v in vals]))
        JI[n] = med("J_over_I")
        out.append(f"   {n}   {med('I_over_U'):.4f}   {med('J_over_I'):.4f}   {med('usum2_over_Z'):.4f}            {med('JJ_bound'):.4f}                       {med('qG_nonempty'):.2e}")
    out.append(f"   J/I at n=2: {JI[2]:.4f}, at n=6: {JI[6]:.4f}")
    verdict = []
    verdict.append("A " + ("ADVERSE" if worst["A"] > 1 + 1e-9 else "not adverse"))
    verdict.append("B " + ("ADVERSE" if worst["B"] > 1e-9 else "not adverse"))
    verdict.append("C " + ("ADVERSE" if worst["C"] > 1e-9 else "not adverse"))
    verdict.append("D " + ("ADVERSE" if (worst["D"] > 1e-9 or worst["Dg"] > 1e-9) else "not adverse"))
    verdict.append("E " + ("ADVERSE" if wE > 1e-9 else "not adverse"))
    verdict.append("F " + ("reading unsupported" if worst["Fmin"] < 1e-9 else "reading supported (identity holds only on average)"))
    verdict.append("G " + ("reading unsupported" if not JI[6] > JI[2] else "reading supported"))
    out.append("criteria: " + "; ".join(verdict))
    print("\n".join(out))


if __name__ == "__main__":
    main()

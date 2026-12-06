"""Independent float check of the neutral nine-block trace (row 1902, (3)-(8)).

Float guide only.  Route: enumerate the ternary paths of row 1860 directly,
build the composite row symbol as an actual product of two stages, solve the
flat constrained curl minimisation per Bloch momentum by a pseudo-inverse
(no use of the note's D, W or t formulas), contract with the enumerated
offset-weighted rows, and integrate over the coarse Brillouin zone.
Then compare with the note's reduced formulas and test the per-k bounds.
"""
import itertools as it
import math
import sys
import numpy as np

d = 4
AX = range(d)


def stage_coeffs():
    """C[kind, mu, i] dense Laurent coefficients, exponents -1..4 -> index 0..5.
    kind 0: plain path mean; kind 1+nu: weight (t_nu^2 - 2/3)."""
    C = np.zeros((1 + d, d, d) + (6,) * d)
    for t in it.product((-1, 0, 1), repeat=d):
        used = [i for i in AX if t[i]]
        orders = list(it.permutations(used))
        base = 1.0 / (3 ** d * len(orders))
        wts = [1.0] + [t[nu] ** 2 - 2.0 / 3 for nu in AX]
        for mu in AX:
            for order in orders:
                # list of (sign, direction, position-of-link-start)
                steps = []
                pos = [0] * d
                walk = []
                for i in order:
                    if t[i] > 0:
                        walk.append((+1, i, tuple(pos)))
                        pos[i] += 1
                    else:
                        pos[i] -= 1
                        walk.append((-1, i, tuple(pos)))
                steps += walk
                for k in range(3):
                    p = list(pos)
                    p[mu] += k
                    steps.append((+1, mu, tuple(p)))
                # reverse of the walk translated by 3 e_mu: opposite signs
                for (s, i, p) in walk:
                    p2 = list(p)
                    p2[mu] += 3
                    steps.append((-s, i, tuple(p2)))
                for (s, i, p) in steps:
                    idx = tuple(c + 1 for c in p)
                    for kind in range(1 + d):
                        C[(kind, mu, i) + idx] += base * wts[kind] * s
    return C


def evaluate(C, qs):
    """qs: list of d 1-D arrays; returns array (kinds, mu, i, L1..L4)."""
    Es = [np.exp(1j * np.outer(q, np.arange(-1, 5))) for q in qs]
    return np.einsum('kmiabcd,pa,qb,rc,sd->kmipqrs', C, *Es, optimize=True)


def aliases(k, N):
    return [(k[j] + 2 * np.pi * np.arange(N)) / N for j in AX]


NU = {0: 1, 1: 0}  # probe in plane 12: row 1 weights t_2, row 2 weights t_1


def straight_symbol(qs3):
    """Straight part of one stage at intermediate momenta: omega_3(Q) H_3(Q_mu), diagonal."""
    Q = np.stack(np.meshgrid(*qs3, indexing='ij'), axis=0).reshape(d, -1)
    om = np.prod((1 + 2 * np.cos(Q)) / 3, axis=0)
    H = 1 + np.exp(1j * Q) + np.exp(2j * Q)
    out = np.zeros((d, d, Q.shape[1]), complex)
    for m in AX:
        out[m, m] = om * H[m]
    return out


def brute(k, N, C):
    """Physical trace per coarse site for the 12-orientation probe, per selected stage,
    and per-pair traces with a straight outer stage (pairs mu != nu)."""
    qs = aliases(k, N)
    Q = np.stack(np.meshgrid(*qs, indexing='ij'), axis=0).reshape(d, -1)
    Sin = evaluate(C, qs).reshape(1 + d, d, d, -1)
    if N == 3:
        QJ = Sin[0]
    else:
        q3 = [3 * q for q in qs]
        Sout = evaluate(C, q3).reshape(1 + d, d, d, -1)
        QJ = np.einsum('mia,ija->mja', Sout[0], Sin[0])
    u = np.exp(1j * Q) - 1
    a = np.sum(np.abs(u) ** 2, axis=0)
    F = (np.eye(d)[:, :, None] - u[:, None, :] * u.conj()[None, :, :] / a) / a
    nrm = N ** (-d / 2)
    Qk = nrm * QJ
    M = np.einsum('mia,ija,nja->mn', Qk, F, Qk.conj())
    g = np.exp(1j * np.asarray(k)) - 1
    Pt = np.eye(d) - np.outer(g, g.conj()) / np.vdot(g, g).real
    W = np.linalg.pinv(Pt @ M @ Pt, rcond=1e-10, hermitian=True)
    L = np.einsum('ija,mja,mn->ian', F, Qk.conj(), W)
    res = {}
    if N == 3:
        stages = {1: ('single', None)}
    else:
        stages = {3: ('outer', None), 1: ('inner', None)}
    for n, (kind, _) in stages.items():
        # physical operator: rows mu=0,1 weighted with NU[mu] at the selected stage
        if N == 3:
            Rphys = np.zeros((d, d, Q.shape[1]), complex)
            for m in (0, 1):
                Rphys[m] = Sin[1 + NU[m], m]
            pair = lambda m, nu: Sin[1 + nu, m]
        elif kind == 'outer':
            Rphys = np.zeros((d, d, Q.shape[1]), complex)
            for m in (0, 1):
                Rphys[m] = np.einsum('ia,ija->ja', Sout[1 + NU[m], m], Sin[0])
            pair = lambda m, nu: np.einsum('ia,ija->ja', Sout[1 + nu, m], Sin[0])
        else:
            Rin = np.zeros((d, d, Q.shape[1]), complex)
            for m in (0, 1):
                Rin[m] = Sin[1 + NU[m], m]
            Rphys = np.einsum('mia,ija->mja', Sout[0], Rin)       # full outer stage
            Sst = straight_symbol([3 * q for q in qs])
            pair = lambda m, nu: Sst[m, m] * Sin[1 + nu, m]
        kill = np.max(np.abs(np.einsum('mia,ia->ma', Rphys, u)))
        Tphys = np.einsum('mia,iam->', nrm * Rphys, L)
        tau = np.zeros((d, d), complex)
        for m, nu in it.permutations(AX, 2):
            tau[m, nu] = np.einsum('ia,ia->', nrm * pair(m, nu), L[:, :, m])
        res[n] = dict(T=Tphys, tau=tau, kill=kill)
    return res, M, W, g


def note_formulas(k, N):
    """The note's reduced expressions: D, G, v, per-stage straight[mu,nu] and internal total,
    plus the bound ratios."""
    qs = aliases(k, N)
    Q = np.stack(np.meshgrid(*qs, indexing='ij'), axis=0).reshape(d, -1)
    u = np.exp(1j * Q) - 1
    a = np.sum(np.abs(u) ** 2, axis=0)

    def om(l, qq):
        r = (l - 1) // 2
        js = np.arange(-r, r + 1)
        return np.prod(np.cos(np.outer(qq.ravel(), js)).sum(1).reshape(qq.shape) / l, axis=0)

    def H2(l, qq):
        return np.abs(np.exp(1j * l * qq) - 1) ** 2 / np.maximum(np.abs(np.exp(1j * qq) - 1) ** 2, 1e-300) \
            if l > 1 else np.ones_like(qq)

    g = np.exp(1j * np.asarray(k)) - 1
    A = np.abs(g) ** 2
    res = {}
    stages = [(1, 1)] if N == 3 else [(1, 3), (3, 1)]
    for (n, h) in stages:
        wgt = om(n, Q) ** 2 * om(h, 3 * n * Q) ** 2 / a / N ** d
        E = lambda f: np.sum(wgt * f)
        x = np.abs(np.exp(1j * n * Q) - 1) ** 2
        w = 1 - x / 3
        wp = np.prod(w, axis=0)
        HN = H2(N, Q)
        Hn = H2(n, Q)
        D = np.array([E(HN[m] * wp ** 2) for m in AX])
        Dst = np.array([E(Hn[m] * wp ** 2) for m in AX])
        G = np.sum(A / D)
        v = A / (D * G)
        straight = np.zeros((d, d))
        sratio = np.zeros((d, d))
        for mu, nu in it.permutations(AX, 2):
            others = np.prod([w[j] ** 2 for j in AX if j != nu], axis=0)
            num = E(HN[mu] * others * w[nu] * (w[nu] - 1) / 3)
            sratio[mu, nu] = num / D[mu]
            straight[mu, nu] = (1 - v[mu]) * num / D[mu]
        internal = 0.0
        iratio = []
        for nu in AX:
            for i in AX:
                if i == nu:
                    continue
                oth = [j for j in AX if j not in (nu, i)]
                aa, bb = x[oth[0]], x[oth[1]]
                # integral over s of E[|H_n(q_nu)|^2 w P(s)], P exact quadratic in s
                Iint = E(Hn[nu] * wp * (1 - (aa + bb) / 6 + aa * bb / 27))
                internal -= G / 9 * v[nu] * v[i] * Iint
                iratio.append(Iint / Dst[nu])
        # per-pair internal from the t formulas (Gauss-Legendre, exact for these degrees)
        sg, sw = np.polynomial.legendre.leggauss(6)
        sg = (sg + 1) / 2; sw = sw / 2
        tmat = np.zeros((d, d) + x.shape[1:])  # tmat[nu, i]
        for nu in AX:
            for i in AX:
                acc = 0
                for sv, wv in zip(sg, sw):
                    if i == nu:
                        P = np.prod([1 - sv * x[j] / 3 for j in AX if j != nu], axis=0)
                        acc = acc + wv * (-P / 9)
                    else:
                        P = np.prod([1 - sv * x[j] / 3 for j in AX if j not in (i, nu)], axis=0)
                        acc = acc + wv * (x[nu] / 27 * sv * P)
                tmat[nu, i] = acc
        ipair = np.zeros((d, d))
        for mu, nu in it.permutations(AX, 2):
            ipair[mu, nu] = -G * v[mu] * sum(((mu == i) - v[i]) * E(wp * Hn[i] * tmat[nu, i]) for i in AX)
        res[n] = dict(ipair=ipair, straight=straight, internal=internal, D=D, Dst=Dst,
                      sratio=sratio, iratio=np.array(iratio), G=G, v=v)
    return res


def main():
    C = stage_coeffs()
    rng = np.random.default_rng(1)
    print("== per-k: physical trace (rows 1,2 of the 12 probe) vs note per-pair (1,2)+(2,1) ==")
    worst = [0, 0, 0]
    for N in (3, 9):
        for trial in range(6):
            k = rng.uniform(-np.pi, np.pi, d)
            out, M, W, g = brute(k, N, C)
            note = note_formulas(k, N)
            for n in out:
                r = note[n]
                act = r['straight'][0, 1] + r['straight'][1, 0] + r['ipair'][0, 1] + r['ipair'][1, 0]
                T = out[n]['T']
                tau = out[n]['tau']
                tot_b = sum(tau[m, nu] for m, nu in it.permutations(AX, 2))
                tot_n = r['straight'].sum() + r['internal']
                pp = np.max(np.abs(tau - (r['straight'] + r['ipair'])))
                worst = [max(worst[0], abs(T - act)), max(worst[1], abs(tot_b - tot_n)), max(worst[2], pp)]
                if trial < 2:
                    print(f"N={N} n={n} k={np.round(k,3)} T_phys={T.real:+.12f} note_active={act:+.12f} "
                          f"12-sum brute={tot_b.real:+.10f} note(4)={tot_n:+.10f} gradkill={out[n]['kill']:.1e}")
    print("max |T_phys - note active| =", worst[0], " max |12-sum diff| =", worst[1], " max per-pair diff =", worst[2])


if __name__ == '__main__':
    main()

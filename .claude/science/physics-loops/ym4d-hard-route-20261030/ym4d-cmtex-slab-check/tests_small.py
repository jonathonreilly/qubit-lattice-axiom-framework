#!/usr/bin/env python3
"""Row 2438 (cmtex-slab-check). Small-graph tests of the three combinatorial steps of
the Haar control.  GUIDE only (floating point in parts T1-T2); parts T3-T4 are exact.

T1  I_U(n) = integral prod_e chi_{n_e}(w_x^-1 U_e w_y U_e^-1) dw, evaluated as
    tr(P_B W P_W W^-1) by tensor contraction, against 0 <= I_U <= prod_v sqrt(m_v):
    single square (label 1), theta graph with paths 1,3,3 and labels 1,1,2,
    two squares at a vertex (4-valent junction), cube graph with all labels 2.
T2  Lemma D on K_{2,3}: Z_U <= Z_1 with labels truncated at 3.
T3  m_v <= number of pairings without a same-edge pair (exact, all label tuples in a box).
T4  sum_n prod_e z^n_e/n_e! prod_v pairings(v) = det(I - zB)^(-1/2) as power series
    (exact rational coefficients) on the cube graph, K_4 and K_{3,3}.
"""
import itertools, sys, resource
from fractions import Fraction as Fr
from functools import lru_cache
from math import factorial
import numpy as np

rng = np.random.default_rng(20261212)

# ---------------------------------------------------------------- SU(2) tools


def spin_mats(n):
    """spin j = n/2 matrices on V_n (dimension n+1)."""
    j = n / 2.0
    m = np.arange(j, -j - 1, -1)
    d = n + 1
    Jz = np.diag(m).astype(complex)
    Jp = np.zeros((d, d), complex)
    for a in range(1, d):
        Jp[a - 1, a] = np.sqrt(j * (j + 1) - m[a] * (m[a] + 1))
    Jm = Jp.conj().T
    return (Jp + Jm) / 2, (Jp - Jm) / (2j), Jz


def rep(n, theta):
    """D_n(exp(-i theta.sigma/2)) = exp(-i theta.J)."""
    if n == 0:
        return np.ones((1, 1), complex)
    Jx, Jy, Jz = spin_mats(n)
    H = theta[0] * Jx + theta[1] * Jy + theta[2] * Jz
    w, v = np.linalg.eigh(H)
    return (v * np.exp(-1j * w)) @ v.conj().T


def rand_theta():
    """Haar-random SU(2) element as a rotation vector."""
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    ang = 2 * np.arccos(np.clip(q[0], -1, 1))
    ax = q[1:]
    nrm = np.linalg.norm(ax)
    return ang * ax / nrm if nrm > 0 else np.zeros(3)


def inv_basis(labels):
    """orthonormal basis of the SU(2) invariants of tensor_i V_{labels[i]},
    returned as an array of shape (m, d_1, ..., d_k)."""
    dims = [n + 1 for n in labels]
    D = int(np.prod(dims))
    tot = [np.zeros((D, D), complex) for _ in range(3)]
    for i, n in enumerate(labels):
        if n == 0:
            continue
        Js = spin_mats(n)
        for a in range(3):
            op = np.ones((1, 1), complex)
            for k, m in enumerate(labels):
                op = np.kron(op, Js[a] if k == i else np.eye(m + 1))
            tot[a] += op
    M = np.vstack(tot)
    u, sv, vh = np.linalg.svd(M)
    null = vh[np.sum(sv > 1e-9):].conj()
    return null.reshape([null.shape[0]] + dims)


def I_U(edges, labels, thetas):
    """edges: list of (black, white).  labels, thetas per edge."""
    verts_b = sorted({e[0] for e in edges})
    verts_w = sorted({e[1] for e in edges})
    ops, subs = [], []
    letters = iter(range(200))
    a_idx = [next(letters) for _ in edges]
    g_idx = [next(letters) for _ in edges]
    out = []
    msq = 1.0
    for v in verts_b:
        inc = [k for k, e in enumerate(edges) if e[0] == v]
        B = inv_basis([labels[k] for k in inc])
        msq *= B.shape[0]
        lab = next(letters)
        ops.append(B.conj())
        subs.append([lab] + [a_idx[k] for k in inc])
        out.append(lab)
    for v in verts_w:
        inc = [k for k, e in enumerate(edges) if e[1] == v]
        B = inv_basis([labels[k] for k in inc])
        msq *= B.shape[0]
        lab = next(letters)
        ops.append(B)
        subs.append([lab] + [g_idx[k] for k in inc])
        out.append(lab)
    for k in range(len(edges)):
        ops.append(rep(labels[k], thetas[k]))
        subs.append([a_idx[k], g_idx[k]])
    if msq == 0:
        return 0.0, 0.0
    args = []
    for o, s_ in zip(ops, subs):
        args += [o, s_]
    args.append(out)
    amp = np.einsum(*args, optimize="greedy")
    return float(np.sum(np.abs(amp) ** 2)), float(np.sqrt(msq))


def su2(theta):
    return rep(1, theta)


def t1():
    print("T1  I_U(n) against the vertex Cauchy-Schwarz bound")
    # single square: black 0,2 ; white 1,3
    sq = [(0, 1), (2, 1), (2, 3), (0, 3)]
    worst = 0.0
    for _ in range(200):
        th = [rand_theta() for _ in sq]
        val, bd = I_U(sq, [1, 1, 1, 1], th)
        hol = su2(th[0]) @ np.linalg.inv(su2(th[1])) @ su2(th[2]) @ np.linalg.inv(su2(th[3]))
        ex = (np.trace(hol).real) ** 2 / 16
        worst = max(worst, abs(val - ex))
        assert -1e-12 <= val <= 0.25 + 1e-12
    z3 = [np.zeros(3)] * 4
    print("  square, label 1: I_1 = %.12f (1/4); max |I_U - chi_1(U_p)^2/16| over 200 U = %.2e"
          % (I_U(sq, [1, 1, 1, 1], z3)[0], worst))
    # theta graph: x=0 (black), y=1 (white); path A: 0-2-3-1, path B: 0-4-5-1
    # colours: 0 B, 2 W, 3 B, 1 W, 4 W, 5 B
    th_edges = [(0, 1), (0, 2), (3, 2), (3, 1), (0, 4), (5, 4), (5, 1)]
    th_lab = [1, 1, 1, 1, 2, 2, 2]
    v1, bd = I_U(th_edges, th_lab, [np.zeros(3)] * 7)
    mx = 0.0
    mn = 1.0
    for _ in range(300):
        v, _ = I_U(th_edges, th_lab, [rand_theta() for _ in th_edges])
        mx = max(mx, v)
        mn = min(mn, v)
    print("  theta 1|1,1,1|2,2,2: I_1 = %.12f (1/36 = %.12f), bound prod sqrt(m_v) = %.3f;"
          " over 300 random U: min %.3e max %.6f" % (v1, 1 / 36, bd, mn, mx))
    assert abs(v1 - 1 / 36) < 1e-10 and mx <= v1 + 1e-9 and mn >= -1e-12
    # the same theta graph with the labels 1 | 1 | 1 (odd junction): no invariant
    v0, b0 = I_U(th_edges, [1, 1, 1, 1, 1, 1, 1], [rand_theta() for _ in th_edges])
    print("  theta 1|1,1,1|1,1,1: I_U = %.3e (m_v = 0 at the junctions)" % v0)
    # two squares sharing the black vertex 0: whites 1,3,5,7 ; blacks 0,2,6
    f8 = [(0, 1), (2, 1), (2, 3), (0, 3), (0, 5), (6, 5), (6, 7), (0, 7)]
    v1, bd = I_U(f8, [1] * 8, [np.zeros(3)] * 8)
    mx = 0.0
    for _ in range(300):
        v, _ = I_U(f8, [1] * 8, [rand_theta() for _ in f8])
        mx = max(mx, v)
    print("  two squares at a vertex, labels 1: I_1 = %.12f (1/16), bound %.4f; max over 300 U = %.6f"
          % (v1, bd, mx))
    assert abs(v1 - 1 / 16) < 1e-10 and mx <= bd
    # cube graph, all labels 2
    cube = []
    for v in range(8):
        if bin(v).count("1") % 2 == 0:
            for b in range(3):
                cube.append((v, v ^ (1 << b)))
    v1, bd = I_U(cube, [2] * 12, [np.zeros(3)] * 12)
    mx = 0.0
    for _ in range(40):
        v, _ = I_U(cube, [2] * 12, [rand_theta() for _ in cube])
        mx = max(mx, v)
    print("  cube graph, all labels 2: I_1 = %.12f, bound %.3f; max over 40 random U = %.6f" % (v1, bd, mx))
    assert v1 <= bd + 1e-9 and mx <= bd + 1e-9
    v1, bd = I_U(cube, [1] * 12, [rand_theta() for _ in cube])
    print("  cube graph, all labels 1: I_U = %.3e (m_v = 0)" % v1)


def bessel_ratio(n, s):
    h = s / 2

    def I(m):
        return sum(h ** (2 * j + m) / (factorial(j) * factorial(j + m)) for j in range(40))
    return I(n + 1) / I(1)


def t2():
    print("T2  Lemma D on K_{2,3} (labels <= 3): Z_U <= Z_1")
    s = 0.85
    c = [(n + 1) * bessel_ratio(n, s) ** 2 for n in range(4)]
    edges = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]  # blacks 0,1 ; whites 2,3,4

    def Z(thetas):
        tot = 0.0
        for lab in itertools.product(range(4), repeat=6):
            # bivalent whites force equal labels on their two edges
            if lab[0] != lab[3] or lab[1] != lab[4] or lab[2] != lab[5]:
                continue
            v, _ = I_U(edges, list(lab), thetas)
            wgt = 1.0
            for n in lab:
                wgt *= c[n]
            tot += wgt * v
        return tot
    Z1 = Z([np.zeros(3)] * 6)
    worst = -1.0
    for _ in range(25):
        ZU = Z([rand_theta() for _ in edges])
        worst = max(worst, ZU - Z1)
        assert ZU <= Z1 + 1e-12 and ZU >= 1 - 1e-12
    print("  Z_1 - 1 = %.10e ; max over 25 random U of (Z_U - Z_1) = %.3e (must be <= 0)" % (Z1 - 1, worst))


# ---------------------------------------------------------------- exact parts


@lru_cache(maxsize=None)
def pairings(t):
    """perfect matchings of the complete multipartite graph with block sizes t
    (sorted tuple): strands paired, never two from the same block."""
    t = tuple(x for x in t if x > 0)
    if not t:
        return 1
    if (sum(t) % 2) or (2 * max(t) > sum(t)):
        return 0
    tot = 0
    first = t[0]
    rest = list(t[1:])
    for j in range(len(rest)):
        new = rest.copy()
        mult = new[j]
        new[j] -= 1
        new.append(first - 1)
        tot += mult * pairings(tuple(sorted(new)))
    return tot


def mult_inv(labels):
    """multiplicity of the trivial representation in tensor V_{labels}."""
    cur = {0: 1}
    for n in labels:
        nxt = {}
        for c, w in cur.items():
            for i in range(min(c, n) + 1):
                k = c + n - 2 * i
                nxt[k] = nxt.get(k, 0) + w
        cur = nxt
    return cur.get(0, 0)


def t3():
    print("T3  m_v <= pairings(v), exhaustive")
    cnt = 0
    worst = Fr(0)
    wl = None
    for deg, top in ((2, 12), (3, 9), (4, 6), (5, 4), (6, 4)):
        for lab in itertools.combinations_with_replacement(range(top + 1), deg):
            m = mult_inv(lab)
            p = pairings(tuple(sorted(lab)))
            cnt += 1
            assert m <= p, (lab, m, p)
            assert (m == 0) == (p == 0) or m == 0, (lab, m, p)
            if p:
                r = Fr(m, p)
                if any(lab) and r > worst:
                    worst, wl = r, lab
    print("  %d label tuples (degree 2..6): m_v <= pairings holds; largest m_v/pairings = %s at %s"
          % (cnt, worst, wl))
    print("  examples: (1,1,2): m=%d pairings=%d ; (2,2,2): m=%d pairings=%d ; (1,1,1,1): m=%d pairings=%d"
          % (mult_inv((1, 1, 2)), pairings((1, 1, 2)), mult_inv((2, 2, 2)), pairings((2, 2, 2)),
             mult_inv((1, 1, 1, 1)), pairings((1, 1, 1, 1))))


def hashimoto_traces(nv, edges, kmax):
    darts = [(a, b) for a, b in edges] + [(b, a) for a, b in edges]
    n = len(darts)
    B = [[0] * n for _ in range(n)]
    for i, (a, b) in enumerate(darts):
        for j, (c, d) in enumerate(darts):
            if b == c and d != a:
                B[i][j] = 1
    Bm = np.array(B, dtype=object)
    P = np.eye(n, dtype=object)
    tr = [0] * (kmax + 1)
    for k in range(1, kmax + 1):
        P = P.dot(Bm)
        tr[k] = int(sum(P[i][i] for i in range(n)))
    return tr


def series_exp(S, K):
    """exp of a power series S (list of Fractions, S[0] = 0) to order K."""
    E = [Fr(0)] * (K + 1)
    E[0] = Fr(1)
    for k in range(1, K + 1):
        E[k] = sum(Fr(j) * S[j] * E[k - j] for j in range(1, k + 1)) / k
    return E


def t4():
    print("T4  exponential formula: label sum with pairings = det(I - zB)^(-1/2), exact coefficients")
    graphs = {
        "cube Q_3": (8, [(v, v ^ (1 << b)) for v in range(8) for b in range(3) if v < v ^ (1 << b)], 8),
        "K_4": (4, [(a, b) for a in range(4) for b in range(a + 1, 4)], 9),
        "K_{3,3}": (6, [(a, b) for a in range(3) for b in range(3, 6)], 8),
    }
    for name, (nv, edges, K) in graphs.items():
        tr = hashimoto_traces(nv, edges, K)
        S = [Fr(0)] + [Fr(tr[k], 2 * k) for k in range(1, K + 1)]
        E = series_exp(S, K)
        inc = [[k for k, e in enumerate(edges) if v in e] for v in range(nv)]
        coef = [Fr(0)] * (K + 1)
        ne = len(edges)

        def rec(i, lab, left):
            if i == ne:
                tot = sum(lab)
                w = Fr(1)
                for v in range(nv):
                    p = pairings(tuple(sorted(lab[k] for k in inc[v])))
                    if p == 0:
                        return
                    w *= p
                for n in lab:
                    w /= factorial(n)
                coef[tot] += w
                return
            for n in range(left + 1):
                lab.append(n)
                rec(i + 1, lab, left - n)
                lab.pop()
        rec(0, [], K)
        ok = all(coef[k] == E[k] for k in range(K + 1))
        print("  %-8s tr B^k (k=1..%d) = %s" % (name, K, tr[1:]))
        print("           series coefficients through z^%d agree: %s ; e.g. %s" % (K, ok, [str(x) for x in E[:K + 1]]))
        assert ok


if __name__ == "__main__":
    t3()
    t4()
    t1()
    t2()
    print("max RSS MB:", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 20)

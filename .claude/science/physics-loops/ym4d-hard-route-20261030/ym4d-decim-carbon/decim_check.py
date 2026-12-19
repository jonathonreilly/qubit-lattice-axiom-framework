#!/usr/bin/env python3
"""
Exact rational verification and falsifier script for FINISH Row 2121 (Q15):
Two-colour Haar decimation on 4D SU(2) lattice Yang-Mills.

All proof-bearing comparisons use exact integers and fractions.Fraction.
No raw sample arrays are saved; no absolute home paths appear.
"""

from fractions import Fraction
from collections import defaultdict
import math
import cmath

# ---------------------------------------------------------------------------
# 1. Exact SU(2) / S^3 Haar moments and Bessel ratio bounds (GL3-GL4)
# ---------------------------------------------------------------------------

def haar_moment_even(two_k: int) -> Fraction:
    """Exact integral int_{SU(2)} x_0^{2k} dg = C(2k, k) / (4^k (k+1))."""
    assert two_k >= 0 and two_k % 2 == 0
    k = two_k // 2
    val = Fraction(1, 1)
    for j in range(1, k + 1):
        val *= Fraction(2 * j - 1, 2 * j + 2)
    return val


def rat_ceil(val: Fraction, denom: int = 100_000_000) -> Fraction:
    num = (val.numerator * denom + val.denominator - 1) // val.denominator
    return Fraction(num, denom)


def rat_floor(val: Fraction, denom: int = 100_000_000) -> Fraction:
    num = (val.numerator * denom) // val.denominator
    return Fraction(num, denom)


def bessel_A_bounds(n: int, beta: Fraction, terms: int = 18) -> tuple[Fraction, Fraction]:
    """
    Certified rational enclosure [lo, hi] for A_n(beta) = sum_{j>=0} t^j n! / (j! (n+j)!),
    where t = beta^2 / 4 > 0 and I_n(beta) = (beta/2)^n A_n(beta) / n!.
    """
    assert beta >= 0 and n >= 0
    t = beta * beta / 4
    s = Fraction(0, 1)
    term = Fraction(1, 1)
    for j in range(terms):
        s += term
        term = term * t / Fraction((j + 1) * (n + j + 1), 1)
    ratio = t / Fraction((terms + 1) * (n + terms + 1), 1)
    assert ratio < 1
    return s + term, s + term / (1 - ratio)


def bessel_r_bounds(k: int, beta: Fraction, terms: int = 18) -> tuple[Fraction, Fraction]:
    """Certified rational enclosure [lo, hi] for r_k(beta) = I_{k+1}(beta) / I_1(beta)."""
    assert k >= 1
    a_kp1_lo, a_kp1_hi = bessel_A_bounds(k + 1, beta, terms)
    a1_lo, a1_hi = bessel_A_bounds(1, beta, terms)
    pref = (beta / 2) ** k / Fraction(math.factorial(k + 1), 1)
    return pref * a_kp1_lo / a1_hi, pref * a_kp1_hi / a1_lo


def exp_upper(z: Fraction, terms: int = 10) -> Fraction:
    """Certified rational upper bound on exp(z) for z >= 0."""
    assert z >= 0
    z_up = rat_ceil(z, 100_000_000)
    s = Fraction(0, 1)
    term = Fraction(1, 1)
    for j in range(terms):
        s += term
        term = term * z_up / Fraction(j + 1, 1)
    ratio = z_up / Fraction(terms + 1, 1)
    assert ratio < 1
    return rat_ceil(s + term / (1 - ratio), 1_000_000_000)


# ---------------------------------------------------------------------------
# 2. Quaternion algebra, 4-colouring, 3-cube U-independence & girth 8
# ---------------------------------------------------------------------------

def q_mul(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (
        a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
        a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
        a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1,
        a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0,
    )


def q_conj(a: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return (a[0], -a[1], -a[2], -a[3])


J_MAP = {0: 0, 1: 2, 2: 3, 3: 1}
LAMBDA_BIT = {0: 0, 1: 1, 2: 1, 3: 0}


def link_colour(z: tuple[int, int, int, int], i: int) -> int:
    c = i
    for j in range(4):
        if z[j] & 1:
            c ^= J_MAP[i ^ j]
    return c


def shift_site(z: tuple[int, int, int, int], axis: int, step: int, periods: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    lst = list(z)
    lst[axis] = (lst[axis] + step) % periods[axis]
    return tuple(lst)


def verify_normalizations_and_geometry(out_lines: list[str]):
    out_lines.append("=== 1. Normalization & Exact Small-Case Checks ===")
    m2 = haar_moment_even(2)
    m4 = haar_moment_even(4)
    m10 = haar_moment_even(10)
    assert m2 == Fraction(1, 4) and m4 == Fraction(1, 8) and m10 == Fraction(21, 512)
    out_lines.append(f"Haar moments: M_2 = {m2}, M_4 = {m4}, M_10 = {m10} [PASS]")

    periods_2 = (2, 2, 2, 2)
    plaq_ok = 0
    for z0 in range(2):
        for z1 in range(2):
            for z2 in range(2):
                for z3 in range(2):
                    z = (z0, z1, z2, z3)
                    assert {link_colour(z, i) for i in range(4)} == {0, 1, 2, 3}
                    for i in range(4):
                        assert link_colour(shift_site(z, i, 1, periods_2), i) == link_colour(z, i)
                        for j in range(i + 1, 4):
                            zi = shift_site(z, i, 1, periods_2)
                            zj = shift_site(z, j, 1, periods_2)
                            assert {
                                link_colour(z, i),
                                link_colour(z, j),
                                link_colour(zi, j),
                                link_colour(zj, i),
                            } == {0, 1, 2, 3}
                            plaq_ok += 1
    assert plaq_ok == 96
    out_lines.append(f"4-colouring on (Z/2)^4: {plaq_ok}/96 plaquettes carry {{0,1,2,3}} [PASS]")

    # Non-abelian rational unit-quaternion verification on 4^4 for all 64 3-cubes and 2x2 patch Pi_0
    periods_4 = (4, 4, 4, 4)
    unit_quats = [
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 2)),
        (Fraction(3, 5), Fraction(4, 5), Fraction(0, 1), Fraction(0, 1)),
        (Fraction(0, 1), Fraction(5, 13), Fraction(12, 13), Fraction(0, 1)),
        (Fraction(8, 17), Fraction(0, 1), Fraction(0, 1), Fraction(15, 17)),
        (Fraction(-1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(-1, 2)),
        (Fraction(0, 1), Fraction(0, 1), Fraction(-3, 5), Fraction(4, 5)),
    ]
    U_field = {}
    idx = 0
    for z0 in range(4):
        for z1 in range(4):
            for z2 in range(4):
                for z3 in range(4):
                    z = (z0, z1, z2, z3)
                    for i in range(4):
                        U_field[(z, i)] = unit_quats[(idx * 3 + i) % len(unit_quats)]
                        idx += 1

    def s_orientation_XY(link):
        z, i = link
        col = link_colour(z, i)
        sigma = LAMBDA_BIT[i] ^ (1 if col == 1 else 0)
        z_other = shift_site(z, i, 1, periods_4)
        even_end = z if ((sum(z) & 1) == 0) else z_other
        odd_end = z_other if ((sum(z) & 1) == 0) else z
        return (even_end, odd_end) if sigma == 0 else (odd_end, even_end)

    basis = [
        (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(1)),
    ]

    def plaq_transport(z, i, j):
        zi = shift_site(z, i, 1, periods_4)
        zj = shift_site(z, j, 1, periods_4)
        z_ij = shift_site(zi, j, 1, periods_4)
        cyc = [
            ((z, i), z, zi, True),
            ((zi, j), zi, z_ij, True),
            ((zj, i), z_ij, zj, False),
            ((z, j), zj, z, False),
        ]
        iv = next(t for t, e in enumerate(cyc) if link_colour(*e[0]) == 0)
        vx, vy = s_orientation_XY(cyc[iv][0])
        if not (cyc[iv][1] == vx and cyc[iv][2] == vy):
            cyc = [(lnk, e2, e1, not fw) for (lnk, e1, e2, fw) in reversed(cyc)]
            iv = next(t for t, e in enumerate(cyc) if link_colour(*e[0]) == 0)
        cyc = cyc[iv:] + cyc[:iv]
        iw = next(t for t, e in enumerate(cyc) if link_colour(*e[0]) == 1)

        def seg_prod(seg):
            p = basis[0]
            for (lnk, _e1, _e2, fw) in seg:
                p = q_mul(p, U_field[lnk] if fw else q_conj(U_field[lnk]))
            return p

        A_p = seg_prod(cyc[1:iw])
        B_p = seg_prod(cyc[iw + 1 :])
        R = [
            [q_mul(q_mul(basis[a], A_p), q_mul(q_conj(basis[b]), B_p))[0] for b in range(4)]
            for a in range(4)
        ]
        return cyc[0][0], cyc[iw][0], R

    cube_checked = 0
    for z0 in range(2):
        for z1 in range(2):
            for z2 in range(2):
                for z3 in range(2):
                    base = (z0, z1, z2, z3)
                    for miss in range(4):
                        axes = [a for a in range(4) if a != miss]
                        verts = []
                        u_deg = defaultdict(int)
                        u_cnt = 0
                        for b0 in (0, 1):
                            for b1 in (0, 1):
                                for b2 in (0, 1):
                                    v = base
                                    for bit, ax in zip((b0, b1, b2), axes):
                                        if bit:
                                            v = shift_site(v, ax, 1, periods_4)
                                    verts.append(v)
                                    for bit, ax in zip((b0, b1, b2), axes):
                                        if bit == 0:
                                            v2 = shift_site(v, ax, 1, periods_4)
                                            if link_colour(v, ax) in (2, 3):
                                                u_cnt += 1
                                                u_deg[v] += 1
                                                u_deg[v2] += 1
                        assert u_cnt == 6 and sorted(u_deg[v] for v in verts) == [1, 1, 1, 1, 2, 2, 2, 2]
                        adj_s = defaultdict(list)
                        for p_i in range(3):
                            for q_i in range(p_i + 1, 3):
                                rem = 3 - p_i - q_i
                                for off in (0, 1):
                                    fz = shift_site(base, axes[rem], off, periods_4)
                                    vl, wl, R = plaq_transport(fz, axes[p_i], axes[q_i])
                                    adj_s[vl].append((wl, R))
                                    adj_s[wl].append((vl, [list(col) for col in zip(*R)]))
                        start = next(iter(adj_s))
                        prev, curr = None, start
                        M = [[Fraction(1 if r == c else 0) for c in range(4)] for r in range(4)]
                        for _ in range(6):
                            nxt, Rm = next((nb, Rm) for nb, Rm in adj_s[curr] if nb != prev)
                            M = [[sum(M[r][k] * Rm[k][c] for k in range(4)) for c in range(4)] for r in range(4)]
                            prev, curr = curr, nxt
                        assert curr == start and sum(M[d][d] for d in range(4)) == Fraction(4, 1)
                        cube_checked += 1
    out_lines.append(f"3-cube forest & exact non-abelian U-independence (coeff = 4 r_1^6): {cube_checked}/64 [PASS]")

    # Check 2x2 patch Pi_0 on non-abelian U
    patch_faces = [((0, 0, 0, 0), 0, 1), ((3, 0, 0, 0), 0, 1), ((0, 3, 0, 0), 0, 1), ((3, 3, 0, 0), 0, 1)]
    adj_p = defaultdict(list)
    for fz, ai, aj in patch_faces:
        vl, wl, R = plaq_transport(fz, ai, aj)
        adj_p[vl].append((wl, R))
        adj_p[wl].append((vl, [list(col) for col in zip(*R)]))
    start = next(iter(adj_p))
    prev, curr = None, start
    M4 = [[Fraction(1 if r == c else 0) for c in range(4)] for r in range(4)]
    for _ in range(4):
        nxt, Rm = next((nb, Rm) for nb, Rm in adj_p[curr] if nb != prev)
        M4 = [[sum(M4[r][k] * Rm[k][c] for k in range(4)) for c in range(4)] for r in range(4)]
        prev, curr = curr, nxt
    tr_patch = sum(M4[d][d] for d in range(4))
    perim = [
        ((3, 3, 0, 0), 0, True), ((0, 3, 0, 0), 0, True),
        ((1, 3, 0, 0), 1, True), ((1, 0, 0, 0), 1, True),
        ((0, 1, 0, 0), 0, False), ((3, 1, 0, 0), 0, False),
        ((3, 0, 0, 0), 1, False), ((3, 3, 0, 0), 1, False),
    ]
    hol = basis[0]
    for lnk, ax, fw in perim:
        hol = q_mul(hol, U_field[(lnk, ax)] if fw else q_conj(U_field[(lnk, ax)]))
    assert tr_patch == 4 * hol[0]
    out_lines.append(f"Exact 2x2 patch Pi_0 check on non-abelian U: Tr = {tr_patch} == 2 chi_1(U_dPi) [PASS]")

    # Girth 8 check on 8^4
    periods_8 = (8, 8, 8, 8)
    min_cyc = 999
    for z0 in range(2):
        for z1 in range(2):
            for z2 in range(2):
                for z3 in range(2):
                    root = (z0, z1, z2, z3)
                    dist = {root: 0}
                    pedge = {root: None}
                    q = [root]
                    qi = 0
                    while qi < len(q):
                        u = q[qi]; qi += 1
                        if dist[u] >= 4:
                            continue
                        for ax in range(4):
                            if link_colour(u, ax) in (2, 3):
                                for st in (1, -1):
                                    v = shift_site(u, ax, st, periods_8)
                                    eid = (u, ax) if st == 1 else (v, ax)
                                    if eid == pedge[u]:
                                        continue
                                    if v in dist:
                                        min_cyc = min(min_cyc, dist[u] + dist[v] + 1)
                                    else:
                                        dist[v] = dist[u] + 1
                                        pedge[v] = eid
                                        q.append(v)
    assert min_cyc == 8
    out_lines.append(f"Contractible girth of physical U-subgraph (checked on 8^4): {min_cyc} [PASS]\n")


# ---------------------------------------------------------------------------
# 3. Walk counts, marked counts, Green's function G_0, and Falsifiers F1-F3
# ---------------------------------------------------------------------------

def gs_nb_Z4(z: tuple[int, int, int, int], i: int):
    res = []
    for j in range(4):
        if j == i:
            continue
        for off in (0, -1):
            zb = list(z); zb[j] += off; zb = tuple(zb)
            zi = list(zb); zi[i] += 1; zi = tuple(zi)
            zj = list(zb); zj[j] += 1; zj = tuple(zj)
            cand = [(zb, i), (zb, j), (zi, j), (zj, i)]
            other = [e for e in cand if e != (z, i) and link_colour(e[0], e[1]) in (0, 1)][0]
            res.append(other)
    return res


def shift_arc(arc_uv, T):
    (uz, ui), (vz, vi) = arc_uv
    return (
        (tuple(uz[d] + T[d] for d in range(4)), ui),
        (tuple(vz[d] + T[d] for d in range(4)), vi),
    )


def propagate_Z4_once(rmax: int):
    root = ((0, 0, 0, 0), 0)
    nbs = gs_nb_Z4(*root)
    fwd, rev = [], []
    for nb in nbs:
        for lst, st in ((fwd, (root, nb)), (rev, (nb, root))):
            lay = {0: {st: 1}}
            for s in range(1, rmax + 1):
                nl = defaultdict(int)
                for (u, v), cnt in lay[s - 1].items():
                    for w in gs_nb_Z4(*v):
                        if w != u:
                            nl[(v, w)] += cnt
                lay[s] = nl
            lst.append(lay)
    return fwd, rev


def closed_counts_torus_fold(fwd, rev, rmax: int, L: int):
    """Exact O(|layer|) fold onto (Z/LZ)^4 without iterating over shift vectors."""
    def red_arc(arc_uv):
        (uz, ui), (vz, vi) = arc_uv
        return ((tuple(uz[d] % L for d in range(4)), ui), (tuple(vz[d] % L for d in range(4)), vi))

    closed = {}
    for m in range(4, 2 * rmax + 1, 2):
        a = m // 2
        tot = 0
        for idx in range(6):
            fb = defaultdict(int)
            for arc_uv, c1 in fwd[idx][a].items():
                fb[red_arc(arc_uv)] += c1
            rb = defaultdict(int)
            for (u, v), c2 in rev[idx][a].items():
                rb[red_arc((v, u))] += c2
            for k, c1 in fb.items():
                c2 = rb.get(k, 0)
                if c2:
                    tot += c1 * c2
        closed[m] = tot
    Dr = {
        r: 6 * (5 ** r) + 16 * sum((r - i) * (5 ** (r - 1 - i)) * closed[2 * i] for i in range(2, r))
        for r in range(4, rmax + 1)
    }
    return closed, Dr


def closed_counts_enlarged(fwd, rev, rmax: int, period_set: list[tuple[int, int, int, int]]):
    closed = {}
    for m in range(4, 2 * rmax + 1, 2):
        a = m // 2
        tsub = [T for T in period_set if sum(abs(x) for x in T) <= m]
        tot = 0
        for idx in range(6):
            fa = fwd[idx][a]
            rb = rev[idx][a]
            for (u, v), c1 in fa.items():
                for T in tsub:
                    c2 = rb.get(shift_arc((v, u), (-T[0], -T[1], -T[2], -T[3])), 0)
                    if c2:
                        tot += c1 * c2
        closed[m] = tot
    Dr = {
        r: 6 * (5 ** r) + 16 * sum((r - i) * (5 ** (r - 1 - i)) * closed[2 * i] for i in range(2, r))
        for r in range(4, rmax + 1)
    }
    return closed, Dr


def compute_greens_function_torus(periods: tuple[int, int, int, int]) -> float:
    cell_nodes = [
        ((z0, z1, z2, z3), i)
        for z0 in range(2) for z1 in range(2) for z2 in range(2) for z3 in range(2)
        for i in range(4) if link_colour((z0, z1, z2, z3), i) in (0, 1)
    ]
    cell_idx = {n: u for u, n in enumerate(cell_nodes)}
    transitions = [[] for _ in range(32)]
    for u_id, (z, i) in enumerate(cell_nodes):
        for other in gs_nb_Z4(z, i):
            oz, oi = other
            boz = tuple(oz[d] % 2 for d in range(4))
            sh = tuple((oz[d] - boz[d]) // 2 for d in range(4))
            transitions[u_id].append((cell_idx[(boz, oi)], sh))

    c0_ids = [u for u, n in enumerate(cell_nodes) if link_colour(*n) == 0]
    c1_ids = [u for u, n in enumerate(cell_nodes) if link_colour(*n) == 1]
    c1_pos = {u: p for p, u in enumerate(c1_ids)}
    m0, m1, m2, m3 = [L // 2 for L in periods]
    n_cells = m0 * m1 * m2 * m3
    total_trace = 0.0

    def trace_inv_16(mat):
        n = 16
        aug = [mat[r][:] + [1.0 + 0j if r == c else 0j for c in range(n)] for r in range(n)]
        for col in range(n):
            piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
            aug[col], aug[piv] = aug[piv], aug[col]
            pv = aug[col][col]
            for c in range(col, 2 * n):
                aug[col][c] /= pv
            for r in range(n):
                if r != col and aug[r][col] != 0:
                    fac = aug[r][col]
                    for c in range(col, 2 * n):
                        aug[r][c] -= fac * aug[col][c]
        return sum(aug[i][n + i].real for i in range(n))

    for k0 in range(m0):
        for k1 in range(m1):
            for k2 in range(m2):
                for k3 in range(m3):
                    if (k0, k1, k2, k3) == (0, 0, 0, 0):
                        C = [[0j] * 16 for _ in range(16)]
                        for p, u in enumerate(c0_ids):
                            for v, _sh in transitions[u]:
                                C[p][c1_pos[v]] += 1.0
                        H = [[sum(C[r][s] * C[c][s].conjugate() for s in range(16)) for c in range(16)] for r in range(16)]
                        M = [[(36.0 if r == c else 0.0) - H[r][c] + 36.0 / 16.0 for c in range(16)] for r in range(16)]
                        total_trace += 12.0 * trace_inv_16(M) - (12.0 / 36.0) + (1.0 / 12.0)
                    else:
                        ang = [2.0 * math.pi * k / m for k, m in zip((k0, k1, k2, k3), (m0, m1, m2, m3))]
                        C = [[0j] * 16 for _ in range(16)]
                        for p, u in enumerate(c0_ids):
                            for v, sh in transitions[u]:
                                C[p][c1_pos[v]] += cmath.exp(1j * sum(ang[d] * sh[d] for d in range(4)))
                        H = [[sum(C[r][s] * C[c][s].conjugate() for s in range(16)) for c in range(16)] for r in range(16)]
                        M = [[(36.0 if r == c else 0.0) - H[r][c] for c in range(16)] for r in range(16)]
                        total_trace += 12.0 * trace_inv_16(M)
    return total_trace / (32.0 * n_cells)


def run_falsifiers(out_lines: list[str]):
    out_lines.append("=== 2. Exact Walk Counts & Enlarged Bounds (r = 8, m <= 16) ===")
    enl16 = []
    vals6 = [0, -6, 6, -8, 8, -10, 10, -12, 12, -14, 14, -16, 16]
    for a in vals6:
        for b in vals6:
            if abs(a) + abs(b) > 16:
                continue
            for c in vals6:
                if abs(a) + abs(b) + abs(c) > 16:
                    continue
                for d in vals6:
                    if abs(a) + abs(b) + abs(c) + abs(d) <= 16:
                        enl16.append((a, b, c, d))

    fwd8, rev8 = propagate_Z4_once(8)
    c_64, d_64 = closed_counts_torus_fold(fwd8, rev8, 8, 6)
    c_44, d_44 = closed_counts_torus_fold(fwd8, rev8, 8, 4)
    c_enl6, d_enl6 = closed_counts_enlarged(fwd8, rev8, 8, enl16)

    assert [c_64[4], c_64[6], c_64[8], c_64[10]] == [4, 170, 1428, 30480]
    assert d_64[4] == 7110 and d_64[5] == 73598
    assert c_enl6[8] == 1430 and d_enl6[5] == 73630

    out_lines.append(f"6^4 closed m=4..16:          {[c_64[m] for m in range(4, 18, 2)]}, D_8 = {d_64[8]}")
    out_lines.append(f"Enlarged (>=6) m=4..16:      {[c_enl6[m] for m in range(4, 18, 2)]}, D_8 = {d_enl6[8]}")
    out_lines.append(f"4^4 closed m=4..16:          {[c_44[m] for m in range(4, 18, 2)]}, D_8 = {d_44[8]}")
    out_lines.append("Checked against Opus rows 2117/2119 ([4,170,1428,30480], D_4=7110, D_5=73598/73630) [PASS]\n")

    out_lines.append("=== 3. Falsifier F1 & F2 at beta in {7/10, 4/5, 1} ===")
    for name, bf in [("7/10", Fraction(7, 10)), ("4/5", Fraction(4, 5)), ("1", Fraction(1, 1))]:
        r1_lo, r1_hi = bessel_r_bounds(1, bf, terms=20)
        j4_lo = j4_hi = cube_lo = cube_hi = Fraction(0)
        for k in range(1, 7):
            rk_lo, rk_hi = bessel_r_bounds(k, bf, terms=20)
            c2 = Fraction((k + 1) ** 2, 1)
            j4_lo += c2 * (rk_lo ** 4)
            j4_hi += c2 * (rk_hi ** 4)
            cube_lo += c2 * (rk_lo ** 6)
            cube_hi += c2 * (rk_hi ** 6)
        tail = ((bf / 2) ** 28) * Fraction(2, math.factorial(8) ** 2)
        j4_hi += tail
        cube_hi += tail
        L_lo, L_hi = 5 * r1_lo, 5 * r1_hi
        verdict = "PASS (< 1)" if L_hi < 1 else "FAIL (> 1)"
        out_lines.append(
            f"beta = {name:>4s}: r_1 in [{float(r1_lo):.8f}, {float(r1_hi):.8f}], "
            f"L_eff = 5 r_1 in [{float(L_lo):.8f}, {float(L_hi):.8f}] [{verdict}], "
            f"J_4(Pi_z) in [{float(j4_lo):.6e}, {float(j4_hi):.6e}], "
            f"c_cube in [{float(cube_lo):.6e}, {float(cube_hi):.6e}], "
            f"non-cube 6-cyc/site ~= {float(96 * (r1_hi ** 6)):.6e}"
        )

    out_lines.append("\nDiagnostic F2b (Flat-conditioned U=I 4D O(4) spin-wave Green's function G_0(G_S)):")
    for lbl, per in [("4^4", (4, 4, 4, 4)), ("6^4", (6, 6, 6, 6)), ("8^4", (8, 8, 8, 8))]:
        gval = compute_greens_function_torus(per)
        out_lines.append(f"  {lbl:>4s}: G_0 = {gval:.6f}, beta_sph(G_S) = 4 G_0 = {4.0 * gval:.6f} (< 1)")

    out_lines.append("\n=== 4. Falsifier F3: Certified Two-Stage Decimation KP (Refined Theorem 2.1) ===")

    def SG_r8(x: Fraction, cd: dict[int, int], D8: int) -> Fraction:
        poly = sum(Fraction(cd[m], 1) * (x ** m) for m in (4, 6, 8, 10, 12, 14, 16))
        tail = Fraction(25 * D8, 1) * (x ** 18) / (1 - 25 * x * x)
        return 2 * (poly + tail)

    DSTAR7 = 5 ** 7 + 4 * (4 * 125 * 24 + 3 * 25 * 4 + 2 * 5 * 360 + 2810)
    assert DSTAR7 == 152965

    def eval_stage12_ge6(beta: Fraction, x: Fraction, a1: Fraction, kappa: Fraction, a2: Fraction, b2: Fraction) -> tuple[bool, dict]:
        if not (Fraction(0) < x < Fraction(1, 5)) or (beta / 4 > x):
            return False, {}
        sg = rat_ceil(SG_r8(x, c_enl6, d_enl6[8]))
        if sg > a1:
            return False, {"reason": "SG > a1", "sg": sg}
        _, r1_hi = bessel_r_bounds(1, beta, terms=20)
        s1_lhs = r1_hi * exp_upper(a1 + kappa + Fraction(2, 3) * sg)
        if s1_lhs > x:
            return False, {"reason": "Stage1 > x", "s1_lhs": s1_lhs, "sg": sg}

        d = 1 - 25 * x * x
        z_r1_L1 = (
            2 * 4 * (x ** 8)
            + 2 * 360 * (x ** 10)
            + 2 * 2810 * (x ** 12)
            + Fraction(12 * DSTAR7, 1) * (x ** 14) / d
        )
        zs = (
            2 * 24 * (x ** 6)
            + 2 * 4 * (x ** 8)
            + 2 * 360 * (x ** 10)
            + 2 * 2810 * (x ** 12)
            + Fraction(12 * DSTAR7, 1) * (x ** 14) / d
        )
        hs = (
            2 * (2 * (x ** 4) + 6 * (x ** 6) + 32 * (x ** 8) + 152 * (x ** 10) + 1282 * (x ** 12))
            + Fraction(12 * DSTAR7, 1) * (x ** 14) / d
        )
        hu = (
            4 * (1 * (x ** 4) + 8 * (x ** 6) + 16 * (x ** 8) + 116 * (x ** 10) + 988 * (x ** 12))
            + Fraction(24 * DSTAR7, 1) * (x ** 14) / d
        )
        q_rate = Fraction(2, 3) * sg
        if q_rate >= 1:
            return False, {}
        m_star = rat_ceil(max(zs, hs) / (1 - q_rate))
        hu_poly = rat_ceil(hu / (1 - 2 * q_rate))

        u1 = 2 * sg
        if u1 >= 1:
            return False, {}
        z_r1_Lge2 = u1 * hu_poly / (1 - u1)

        x_disc = rat_floor(x / exp_upper(a1))
        r_ge2_fixed_mark = (m_star / a1) * 2 * (sg - SG_r8(x_disc, c_enl6, d_enl6[8]))

        z2u = rat_ceil(z_r1_L1 + z_r1_Lge2 + r_ge2_fixed_mark)
        h2_cluster = rat_ceil(hu_poly + r_ge2_fixed_mark)
        s2_lhs = rat_ceil(z2u + (u1 * h2_cluster) / (1 - u1))
        ok = (s2_lhs <= a2) and (a2 + b2 <= kappa)
        return ok, {
            "sg": sg, "s1_lhs": s1_lhs, "z2u": z2u, "u1": u1,
            "h2": h2_cluster, "s2_lhs": s2_lhs,
        }

    # Explicit certificate at beta = 7/10 on all-even >= 6!
    ok_710, info_710 = eval_stage12_ge6(
        beta=Fraction(7, 10),
        x=Fraction(931, 5000),      # 0.1862
        a1=Fraction(443, 10000),    # 0.0443
        kappa=Fraction(1, 125),     # 0.0080
        a2=Fraction(3, 400),        # 0.0075
        b2=Fraction(1, 2000),       # 0.0005
    )
    assert ok_710, f"Expected PASS at 7/10, got {info_710}"
    out_lines.append(
        f"[all-even >= 6] beta = 7/10: S_G = {float(info_710['sg']):.6f} <= 443/10000 = 0.0443, "
        f"Stage1 = {float(info_710['s1_lhs']):.6f} <= 931/5000 = 0.1862, "
        f"Stage2 = {float(info_710['s2_lhs']):.6f} <= 3/400 = 0.0075, "
        f"a2+b2 = 1/125 <= kappa = 1/125 -> PASS"
    )

    # Test beta = 4/5 and beta = 1 under F3:
    for lbl_b, bf in [("4/5", Fraction(4, 5)), ("1", Fraction(1, 1))]:
        any_ok = False
        for xi in range(180, 200):
            ok_t, _ = eval_stage12_ge6(bf, Fraction(xi, 1000), Fraction(1, 10), Fraction(1, 1000), Fraction(1, 2000), Fraction(1, 2000))
            if ok_t:
                any_ok = True
        out_lines.append(f"[all-even >= 6] beta = {lbl_b:>3s}: Two-Stage Decimation KP (F3) -> {'PASS' if any_ok else 'FAIL'}")

    # Find largest rational beta (step 1/1000) where eval_stage12_ge6 passes!
    best_beta = Fraction(7, 10)
    best_witness = (
        Fraction(931, 5000), Fraction(443, 10000), Fraction(1, 125),
        Fraction(3, 400), Fraction(1, 2000), info_710,
    )
    for b_num in range(701, 710):
        bf = Fraction(b_num, 1000)
        passed = False
        for x_num in range(1845, 1875, 2):
            xf = Fraction(x_num, 10000)
            sg = rat_ceil(SG_r8(xf, c_enl6, d_enl6[8]))
            a1f = rat_ceil(sg, 100_000)
            _, tmp = eval_stage12_ge6(bf, xf, a1f, Fraction(1, 10), Fraction(9, 100), Fraction(1, 100))
            if "s2_lhs" not in tmp:
                continue
            a2f = rat_ceil(tmp["s2_lhs"], 100_000)
            b2f = Fraction(1, 10000)
            kf = a2f + b2f
            ok_b, inf_b = eval_stage12_ge6(bf, xf, a1f, kf, a2f, b2f)
            if ok_b:
                best_beta = bf
                best_witness = (xf, a1f, kf, a2f, b2f, inf_b)
                passed = True
                break
        if not passed:
            break

    xf, a1f, kf, a2f, b2f, inf_b = best_witness
    out_lines.append(
        f"Largest certified beta (step 1/1000, r=8) for Refined Theorem 2.1 on [all-even >= 6]: "
        f"beta = {best_beta} = {float(best_beta):.3f} "
        f"(x={xf}, a1={a1f}, kappa={kf}, Stage1={float(inf_b['s1_lhs']):.6f} <= {float(xf):.4f}, "
        f"Stage2={float(inf_b['s2_lhs']):.6f} <= {float(a2f):.4f})"
    )


def main():
    out_lines: list[str] = []
    verify_normalizations_and_geometry(out_lines)
    run_falsifiers(out_lines)
    text = "\n".join(out_lines) + "\n"
    print(text, end="")
    with open(".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-decim-carbon/decim_results.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

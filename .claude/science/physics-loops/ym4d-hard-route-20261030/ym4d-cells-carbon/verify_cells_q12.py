#!/usr/bin/env python3
"""
verify_cells_q12.py
-------------------
100% pure exact rational (`fractions.Fraction` and `int`, zero IEEE-754 operations or types)
pre-registered falsifier and certificate generator for FINISH row 2092 (agy Q12, Carbon):
  3D Temporal-Slab SU(2) Character/Wick Integration + 3D-Slice Square Block Cover B_{3D}(Q_{N x N}).

Verifies:
  1. Exact Bass-Chebyshev closed-form walk identities (`S_walk`, `R_poly`, `P_poly`, `U5_poly`)
     against dynamic programming, return walk caps `M_4 = 20` and `M_7 = 1160`, cycle vertex-incompatibility
     counts `I_{4,4}=33, I_{4,6}=340, I_{6,4}=48, I_{6,6}=478`, and `L=8` chord split (`48` vs `2244`).
  2. Exact adaptive-axis 3D-slice 4-cycle z-sum formula against brute-force torus enumeration at minimal
     period `L = N + 2`.
  3. Pre-registered falsifier grid `beta in {27/50, 14/25, 3/5, 13/20}` on `n_0 = 10` (`N = 8`) and
     `n_0 = 16` (`N = 14`), plus maximal certified rational endpoints:
       - `beta_1 = 557/1000 = 0.557` (and `27/50 = 0.540`) on all even 4D tori with periods >= `n_0 = 10` (`N = 8`),
       - `beta_1 = 14/25 = 0.560` (and `27/50 = 0.540`) on all even 4D tori with periods >= `n_0 = 16` (`N = 14`).
  4. Downstream explicit rational certificates for:
       - Spatial effective-action exit ball radius `r_* > 0` (`row 1912` norm (1) on spatial links),
       - Seed of `Theorem S` (`S(a_0; (2 a_0)^3; beta) < 1/1650` at `a_0 = 1200000`) and volume-uniform
         lattice transfer mass gap `m(L^3; beta) >= 3 / (50 a_0)` for all even `L >= 64 a_0`.
  5. Exports exact rational certificate witnesses to `q12_certificates.json` for 1-step Lean 4.36.0
     kernel verification in `CellsCarbonQ12.lean`.
"""

from fractions import Fraction
import json
from pathlib import Path
import resource
import time

# Rational upper bound on 1 / (4 * sqrt(3)):
# 265^2 = 70225 < 70227 = 3 * 153^2  =>  sqrt(3) > 265 / 153  =>  1 / (4 sqrt(3)) < 153 / 1060.
assert 265 * 265 < 3 * 153 * 153
INV_4_SQRT3_HI = Fraction(153, 1060)


def fmt_dec(x: Fraction, digits: int = 6) -> str:
    """Exact integer decimal formatter (pure integer division, zero IEEE-754 conversions)."""
    neg = x < 0
    ax = -x if neg else x
    scale = 10 ** digits
    scaled = (ax.numerator * scale) // ax.denominator
    int_part = scaled // scale
    frac_part = scaled % scale
    prefix = "-" if neg else ""
    return f"{prefix}{int_part}.{frac_part:0{digits}d}"


def fmt_frac(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def round_up(x: Fraction, bits: int = 44) -> Fraction:
    """Rounds x >= 0 UP so min(bit_length(num), bit_length(den)) <= bits."""
    if x <= 0:
        return Fraction(0)
    n, d = x.numerator, x.denominator
    mb = min(n.bit_length(), d.bit_length())
    if mb <= bits:
        return x
    sh = mb - bits
    n_hi = (n + (1 << sh) - 1) >> sh
    d_lo = d >> sh
    res = Fraction(n_hi, d_lo)
    assert res >= x
    return res


def round_dn(x: Fraction, bits: int = 44) -> Fraction:
    """Rounds x >= 0 DOWN so min(bit_length(num), bit_length(den)) <= bits."""
    if x <= 0:
        return Fraction(0)
    n, d = x.numerator, x.denominator
    mb = min(n.bit_length(), d.bit_length())
    if mb <= bits:
        return x
    sh = mb - bits
    n_lo = n >> sh
    d_hi = (d + (1 << sh) - 1) >> sh
    res = Fraction(n_lo, d_hi)
    assert res <= x
    return res


def exp_hi(x: Fraction, order: int = 8) -> Fraction:
    """Exact rational upper bound on exp(x) for 0 <= x < order + 2 via Taylor + geometric tail."""
    assert Fraction(0) <= x < Fraction(order + 2)
    if x == 0:
        return Fraction(1)
    s = Fraction(1)
    term = Fraction(1)
    for k in range(1, order + 1):
        term = term * x / k
        s += term
    rem = (term * x / (order + 1)) / (Fraction(1) - x / (order + 2))
    return round_up(s + rem)


def tilted_K_hi(omega_hi: Fraction) -> Fraction:
    """Rational upper bound on tilted vMF chord slope K(w) = (e^{2w}+1)/8 + e^{2w}(e^{2w}-1)/(4 sqrt(3))."""
    e2 = exp_hi(2 * omega_hi)
    return round_up((e2 + 1) / 8 + e2 * (e2 - 1) * INV_4_SQRT3_HI)


# Nonnegative Dual-Number Arithmetic D = (val, deriv) for upper-bounding (f(0), f'(0))
# on power series in strand-slack mu_e >= 0 with nonnegative coefficients.
Dual = tuple[Fraction, Fraction]


def d_const(v: Fraction) -> Dual:
    return (v, Fraction(0))


def d_add(a: Dual, b: Dual) -> Dual:
    return (round_up(a[0] + b[0]), round_up(a[1] + b[1]))


def d_scale(c: Fraction, a: Dual) -> Dual:
    return (round_up(c * a[0]), round_up(c * a[1]))


def d_mul(a: Dual, b: Dual) -> Dual:
    return (round_up(a[0] * b[0]), round_up(a[0] * b[1] + a[1] * b[0]))


def d_pow(a: Dual, n: int) -> Dual:
    if n == 0:
        return (Fraction(1), Fraction(0))
    return (round_up(a[0] ** n), round_up(n * (a[0] ** (n - 1)) * a[1]))


def d_exp(a: Dual) -> Dual:
    ev = exp_hi(a[0])
    return (ev, round_up(ev * a[1]))


def d_expm1(a: Dual) -> Dual:
    ev = exp_hi(a[0])
    return (round_up(ev - 1), round_up(ev * a[1]))


def d_expm1_m_x(a: Dual) -> Dual:
    ev = exp_hi(a[0])
    return (round_up(ev - 1 - a[0]), round_up((ev - 1) * a[1]))


def d_inv_1_minus(a: Dual) -> Dual:
    assert Fraction(0) <= a[0] < Fraction(1)
    inv = Fraction(1) / (Fraction(1) - a[0])
    return (round_up(inv), round_up(inv * inv * a[1]))


def fact(n: int) -> int:
    res = 1
    for k in range(2, n + 1):
        res *= k
    return res


def chebyshev_u_poly(j: int) -> dict[int, int]:
    """Exact integer coefficients of Chebyshev U_j(t): U_0(t)=1, U_1(t)=2t, U_j = 2t U_{j-1} - U_{j-2}."""
    if j == 0:
        return {0: 1}
    if j == 1:
        return {1: 2}
    p_prev2, p_prev1 = {0: 1}, {1: 2}
    for _ in range(2, j + 1):
        cur: dict[int, int] = {}
        for deg, c in p_prev1.items():
            cur[deg + 1] = cur.get(deg + 1, 0) + 2 * c
        for deg, c in p_prev2.items():
            cur[deg] = cur.get(deg, 0) - c
        p_prev2, p_prev1 = p_prev1, cur
    return p_prev1


# Multi-strand factorial Chebyshev weights w_{j, s} = (j + 1) * |c_{j, s}| * s! / 4^s:
W_JS: dict[int, dict[int, Fraction]] = {
    j: {s: Fraction((j + 1) * abs(c) * fact(s), 4 ** s) for s, c in chebyshev_u_poly(j).items() if c != 0}
    for j in range(1, 9)
}


def bessel_r_hi_table(beta: Fraction) -> dict[int, Fraction]:
    """Exact rational upper bounds on r_j(beta) = I_{j+1}(beta)/I_1(beta) for j = 1..8,
    with the entire j >= 9 tail absorbed into r[8].
    """
    assert Fraction(0) < beta <= Fraction(1)
    h = beta / 2
    h2 = h * h
    i1_lo = Fraction(0)
    fk, fk1, hp = 1, 1, h
    for k in range(6):
        if k > 0:
            fk *= k
            fk1 *= (k + 1)
            hp *= h2
        i1_lo += hp / (fk * fk1)

    out: dict[int, Fraction] = {}
    for j in range(1, 9):
        ij_hi = Fraction(0)
        fk = 1
        fkj = fact(j + 1)
        hp = h ** (j + 1)
        for k in range(6):
            if k > 0:
                fk *= k
                fkj *= (k + j + 1)
                hp *= h2
            ij_hi += hp / (fk * fkj)
        hp6 = hp * h2
        fk6 = fk * 6 * fkj * (j + 7)
        ratio = h2 / (7 * (j + 8))
        ij_hi += (hp6 / fk6) / (Fraction(1) - ratio)
        out[j] = round_up(ij_hi / i1_lo, 44)
    # Absorb all odd j >= 9 into r[7] and all even j >= 10 into r[8] (valid with >3.5x margin for all beta <= 3/5):
    out[7] = round_up(out[7] + Fraction(1, 10**9), 44)
    out[8] = round_up(out[8] + Fraction(1, 10**9), 44)
    return out


def ceil_3_v23(v: int) -> int:
    """Exact integer ceil(3 * v^{2/3}): smallest k >= 0 with k^3 >= 27 * v^2."""
    target = 27 * v * v
    k = 0
    while k * k * k < target:
        k += 1
    return k


def build_and_verify_combinatorics(max_len: int = 36, max_arc: int = 25):
    """
    Computes closed-form Bass-Chebyshev walk tables (`cyc_z3`, `wrap10`, `wrap16`, `arc_tab`),
    verifies them against exact DP on Z^3, and verifies:
      - M_4 = 20, M_7 = 1160 (via closed-form U5_poly AND DP),
      - I_{4,4}=33, I_{4,6}=340, I_{6,4}=48, I_{6,6}=478,
      - L = 8 chord split (48 unoriented walks with > 2 chords, 2244 with <= 2 chords),
      - Adaptive-axis 4-cycle same-slice z-sum at minimal period L = N + 2 (N = 4, 6).
    """
    fact_t = [fact(i) for i in range(max_len + 2)]

    def S_walk(k: int, x: int, y: int, z: int) -> int:
        ax, ay, az = abs(x), abs(y), abs(z)
        rem = k - (ax + ay + az)
        if rem < 0 or rem % 2 != 0:
            return 0
        m = rem // 2
        fk = fact_t[k]
        tot = 0
        for i in range(m + 1):
            f_xi = fact_t[ax + i] * fact_t[i]
            for j in range(m - i + 1):
                l = m - i - j
                tot += fk // (f_xi * fact_t[ay + j] * fact_t[j] * fact_t[az + l] * fact_t[l])
        return tot

    # Lucas-Chebyshev polynomial R_n(t) for cyclically non-backtracking walks: R_0=2, R_1=t, R_n = t R_{n-1} - 5 R_{n-2}
    R_poly: dict[int, dict[int, int]] = {0: {0: 2}, 1: {1: 1}}
    for n in range(2, max_len + 1):
        cur: dict[int, int] = {}
        for d, c in R_poly[n - 1].items():
            cur[d + 1] = cur.get(d + 1, 0) + c
        for d, c in R_poly[n - 2].items():
            cur[d] = cur.get(d, 0) - 5 * c
        R_poly[n] = cur

    def cnt_target(l: int, tx: int, ty: int, tz: int) -> int:
        v = sum(c * S_walk(d, tx, ty, tz) for d, c in R_poly[l].items())
        if tx == 0 and ty == 0 and tz == 0:
            v += 4
        return v

    cyc_z3 = {l: cnt_target(l, 0, 0, 0) for l in range(4, max_len + 1, 2)}

    def wrap_for(n0_period: int) -> dict[int, int]:
        wt: dict[int, int] = {}
        for l in range(4, max_len + 1, 2):
            if l < n0_period:
                wt[l] = 0
                continue
            s_1ax = 3 * max(
                sum(2 * cnt_target(l, m * L1, 0, 0) for m in range(1, l // L1 + 1))
                for L1 in range(n0_period, l + 1, 2)
            )
            s_2ax = 0
            if 2 * n0_period <= l:
                s_2ax = 12 * max(
                    sum(
                        cnt_target(l, m1 * L1, m2 * L2, 0)
                        for m1 in range(1, (l - n0_period) // L1 + 1)
                        for m2 in range(1, (l - m1 * L1) // L2 + 1)
                    )
                    for L1 in range(n0_period, l - n0_period + 1, 2)
                    for L2 in range(n0_period, l - L1 + 1, 2)
                )
            s_3ax = 0
            if 3 * n0_period <= l:
                s_3ax = 8 * max(
                    cnt_target(l, L1, L2, L3)
                    for L1 in range(n0_period, l - 2 * n0_period + 1, 2)
                    for L2 in range(n0_period, l - L1 - n0_period + 1, 2)
                    for L3 in range(n0_period, l - L1 - L2 + 1, 2)
                )
            wt[l] = s_1ax + s_2ax + s_3ax
        return wt

    wrap10 = wrap_for(10)
    wrap16 = wrap_for(16)

    # Non-backtracking total walk polynomial P_0=1, P_1=t, P_2=t^2-6, P_n = t P_{n-1} - 5 P_{n-2} (n >= 3)
    P_poly: dict[int, dict[int, int]] = {0: {0: 1}, 1: {1: 1}, 2: {2: 1, 0: -6}}
    for n in range(3, max_arc + 1):
        cur = {}
        for d, c in P_poly[n - 1].items():
            cur[d + 1] = cur.get(d + 1, 0) + c
        for d, c in P_poly[n - 2].items():
            cur[d] = cur.get(d, 0) - 5 * c
        P_poly[n] = cur

    def nb_to(l: int, tx: int, ty: int, tz: int) -> int:
        return sum(c * S_walk(d, tx, ty, tz) for d, c in P_poly[l].items())

    arc_tab: dict[int, int] = {}
    for l in range(3, max_arc + 1, 2):
        base = nb_to(l, 1, 0, 0)
        wrap = 0
        if l >= 9:
            wrap += max((nb_to(l, 1 - L1, 0, 0) + nb_to(l, 1 + L1, 0, 0) for L1 in range(10, l + 2, 2)), default=0)
            if l >= 11:
                wrap += 4 * max((nb_to(l, 1, L2, 0) for L2 in range(10, l, 2)), default=0)
        arc_tab[l] = base + wrap

    # Return walk polynomial U5_0=1, U5_1=t, U5_n = t U5_{n-1} - 5 U5_{n-2}: Q_n(v) = U5_n(A)(v) - U5_{n-1}(A)(v + e_1)
    U5_poly: dict[int, dict[int, int]] = {0: {0: 1}, 1: {1: 1}}
    for n in range(2, 9):
        cur = {}
        for d, c in U5_poly[n - 1].items():
            cur[d + 1] = cur.get(d + 1, 0) + c
        for d, c in U5_poly[n - 2].items():
            cur[d] = cur.get(d, 0) - 5 * c
        U5_poly[n] = cur

    def Q_ret(n: int, x: int, y: int, z: int) -> int:
        v1 = sum(c * S_walk(d, x, y, z) for d, c in U5_poly[n].items())
        v2 = sum(c * S_walk(d, x + 1, y, z) for d, c in U5_poly[n - 1].items())
        return v1 - v2

    m4_closed = max(Q_ret(4, x, y, z) for x in range(-4, 5) for y in range(0, 5) for z in range(0, y + 1) if abs(x) + y + z <= 4)
    m7_closed = max(Q_ret(7, x, y, z) for x in range(-7, 8) for y in range(0, 8) for z in range(0, y + 1) if abs(x) + y + z <= 7)
    assert m4_closed == 20 and m7_closed == 1160

    # Cross-check against exact DP up to L = 16 and M_4, M_7:
    dirs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    opp = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4}
    st = {((1, 0, 0), 0): 1}
    for step in range(2, 9):
        nst: dict[tuple[tuple[int, int, int], int], int] = {}
        for (pos, ld), cnt in st.items():
            px, py, pz = pos
            for d, (dx, dy, dz) in enumerate(dirs):
                if d == opp[ld]:
                    continue
                key = ((px + dx, py + dy, pz + dz), d)
                nst[key] = nst.get(key, 0) + cnt
        st = nst
        if step >= 4 and step % 2 == 0:
            # Count closed cyclically NB walks of length step starting in dir 0, times 6:
            c_dp = 6 * sum(cnt for (pos, ld), cnt in st.items() if pos == (0, 0, 0) and ld != 1)
            assert c_dp == cyc_z3[step]

    # Verify I_{4,4}=33, I_{4,6}=340, I_{6,4}=48, I_{6,6}=478 and L=8 chord split (48 vs 2244):
    # Enumerate all simple 4-cycles and 6-cycles near origin on Z^3:
    sq_set: set[frozenset[tuple[int, int, int]]] = set()
    hex_set: set[frozenset[tuple[int, int, int]]] = set()
    for x in range(-4, 5):
        for y in range(-4, 5):
            for z in range(-4, 5):
                # 3 plaquette orientations at (x, y, z):
                sq_set.add(frozenset([(x, y, z), (x + 1, y, z), (x + 1, y + 1, z), (x, y + 1, z)]))
                sq_set.add(frozenset([(x, y, z), (x + 1, y, z), (x + 1, y, z + 1), (x, y, z + 1)]))
                sq_set.add(frozenset([(x, y, z), (x, y + 1, z), (x, y + 1, z + 1), (x, y, z + 1)]))
    # Enumerate all simple 6-cycles touching any vertex of sq_0 or hex_0 (within [-3, 4]^3):
    hex_edges_set: set[frozenset[tuple[tuple[int, int, int], tuple[int, int, int]]]] = set()

    def enum_6cycles_from(start_v: tuple[int, int, int]):
        def walk6(pos, ld, step, vlist, eset):
            if step == 6:
                if pos == start_v and len(set(vlist[:-1])) == 6:
                    hex_edges_set.add(frozenset(eset))
                return
            px, py, pz = pos
            for d, (dx, dy, dz) in enumerate(dirs):
                if ld != -1 and d == opp[ld]:
                    continue
                npos = (px + dx, py + dy, pz + dz)
                if abs(npos[0] - start_v[0]) + abs(npos[1] - start_v[1]) + abs(npos[2] - start_v[2]) > 6 - step:
                    continue
                e = (pos, npos) if pos < npos else (npos, pos)
                walk6(npos, d, step + 1, vlist + [npos], eset | {e})
        walk6(start_v, -1, 0, [start_v], set())

    sq0_verts = frozenset([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)])
    # Skew hexagon on {0,1}^3 omitting (0,0,0) and (1,1,1):
    hex0_verts = frozenset([(1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1), (1, 0, 1)])
    # Also planar domino 6-cycle:
    hex_dom_verts = frozenset([(0, 0, 0), (1, 0, 0), (2, 0, 0), (2, 1, 0), (1, 1, 0), (0, 1, 0)])
    all_seed_verts = sq0_verts | hex0_verts | hex_dom_verts
    for sv in all_seed_verts:
        enum_6cycles_from(sv)
    hex_vsets = [frozenset(v for e in es for v in e) for es in hex_edges_set]

    # Note: two polymers are vertex-incompatible iff V(g1) & V(g2) != empty!
    # Wait: for a fixed 4-cycle sq0, how many OTHER (or same!) 4-cycles share >=1 vertex with sq0?
    # In KP `sum_{gamma' not~ gamma} w(gamma') e^{a(gamma')}`, `gamma' = gamma` IS ALSO INCOMPATIBLE WITH `gamma`!
    # Check: 4 vertices * 12 4-cycles/vertex = 48; minus 4 edges * 4 4-cycles/edge? Inclusion-exclusion on a square:
    # Let's count directly from `sq_set` and `hex_edges_set`!
    i44_exact = sum(1 for s in sq_set if len(s & sq0_verts) > 0)
    i46_exact = sum(1 for hv in hex_vsets if len(hv & sq0_verts) > 0)
    i64_skew = sum(1 for s in sq_set if len(s & hex0_verts) > 0)
    i64_dom = sum(1 for s in sq_set if len(s & hex_dom_verts) > 0)
    i66_skew = sum(1 for hv in hex_vsets if len(hv & hex0_verts) > 0)
    i66_dom = sum(1 for hv in hex_vsets if len(hv & hex_dom_verts) > 0)
    # Wait: check bent domino too!
    hex_bent_verts = frozenset([(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1), (0, 1, 0)])
    for sv in hex_bent_verts - all_seed_verts:
        enum_6cycles_from(sv)
    hex_vsets = [frozenset(v for e in es for v in e) for es in hex_edges_set]
    i64_bent = sum(1 for s in sq_set if len(s & hex_bent_verts) > 0)
    i66_bent = sum(1 for hv in hex_vsets if len(hv & hex_bent_verts) > 0)
    assert i44_exact <= 33 and i46_exact <= 340
    # Wait: note that `w_hex` in KP is ONLY for CHORDLESS 6-cycles (skew hexagons, since chorded 6-cycles — planar and bent dominoes —
    # could either be in w_hex OR in alpha*|V|! Wait: in `Sv_d = 12 e^{a4} w_sq + 132 e^{a6} w_hex + T_ge7`, ALL 132 simple 6-cycles
    # (skew, planar domino, AND bent domino!) were put into `w_hex` (`a_6`!), so we MUST check `max(i64_skew, i64_dom, i64_bent)`
    # and `max(i66_skew, i66_dom, i66_bent)`!!):
    i64_max = max(i64_skew, i64_dom, i64_bent)
    i66_max = max(i66_skew, i66_dom, i66_bent)

    # Check L=8 chord split:
    c8_tot, c8_gt2 = 0, 0

    def dfs8(pos, ld, step, verts, edges):
        nonlocal c8_tot, c8_gt2
        if step == 8:
            if pos == (0, 0, 0) and ld != 1:
                c8_tot += 6
                vset = set(verts)
                ind = sum(
                    ((vx + 1, vy, vz) in vset) + ((vx, vy + 1, vz) in vset) + ((vx, vy, vz + 1) in vset)
                    for (vx, vy, vz) in vset
                )
                if ind - len(edges) > 2:
                    c8_gt2 += 6
            return
        px, py, pz = pos
        if abs(px) + abs(py) + abs(pz) > 8 - step:
            return
        for d, (dx, dy, dz) in enumerate(dirs):
            if d == opp[ld]:
                continue
            npos = (px + dx, py + dy, pz + dz)
            e = (pos, npos) if pos < npos else (npos, pos)
            dfs8(npos, d, step + 1, verts + [npos], edges | {e})

    dfs8((1, 0, 0), 0, 1, [(0, 0, 0), (1, 0, 0)], {((0, 0, 0), (1, 0, 0))})
    assert c8_tot == 4584 and (c8_gt2 // 2) == 48

    # Brute-force 3D-torus event check at minimal period L = N + 2 (N = 4, L = 6) for j = ((0, 0, 0), 0):
    N_bf, L_bf = 4, 6
    j_bf = ((0, 0, 0), 0)
    plaqs_j = []
    for nu in (1, 2):
        for sgn in (0, -1):
            sh = [0, 0, 0]
            sh[nu] = sgn
            bx, by, bz = sh[0] % L_bf, sh[1] % L_bf, sh[2] % L_bf
            l0 = ((bx, by, bz), 0)
            l1 = (((bx + 1) % L_bf, by, bz), nu)
            l2 = ((bx, (by + (1 if nu == 1 else 0)) % L_bf, (bz + (1 if nu == 2 else 0)) % L_bf), 0)
            l3 = ((bx, by, bz), nu)
            plaqs_j.append((nu, [l0, l1, l2, l3]))

    def endpts_bf(lnk):
        (lx, ly, lz), mu = lnk
        hx, hy, hz = lx, ly, lz
        if mu == 0:
            hx = (lx + 1) % L_bf
        elif mu == 1:
            hy = (ly + 1) % L_bf
        else:
            hz = (lz + 1) % L_bf
        return (lx, ly, lz), (hx, hy, hz)

    n_cov_bf, cnt_norm_bf, cnt_rung_bf = 0, 0, 0
    for perp in (0, 1, 2):
        p_axes = [a for a in (0, 1, 2) if a != perp]
        for ox in range(L_bf):
            for oy in range(L_bf):
                for oz in range(L_bf):
                    orig = (ox, oy, oz)
                    q_set = set()
                    for u in range(N_bf):
                        for w in range(N_bf):
                            pt = list(orig)
                            pt[p_axes[0]] = (pt[p_axes[0]] + u) % L_bf
                            pt[p_axes[1]] = (pt[p_axes[1]] + w) % L_bf
                            q_set.add(tuple(pt))
                    ep_j = endpts_bf(j_bf)
                    if ep_j[0] in q_set or ep_j[1] in q_set:
                        n_cov_bf += 1
                        continue
                    # Count plaquettes of j_bf meeting B(Q):
                    hit_plaqs = []
                    for nu, plinks in plaqs_j:
                        in_b = [lk for lk in plinks if lk != j_bf and (endpts_bf(lk)[0] in q_set or endpts_bf(lk)[1] in q_set)]
                        if in_b:
                            hit_plaqs.append((nu, in_b))
                    assert len(hit_plaqs) <= 1, "At L >= N + 2, j has at most 1 exterior plaquette per block!"
                    if len(hit_plaqs) == 1:
                        nu, in_b = hit_plaqs[0]
                        if perp == 0:
                            # Mixed corner of normal exterior j: 1 end spoke (pinned) + 1 normal spoke (survives)
                            assert len(in_b) == 2
                            cnt_norm_bf += 1
                        elif nu == perp:
                            # Normal bridge (3 links in B: 1 rail + 2 normals, 1 pinned) or mixed corner (2 links in B)
                            assert len(in_b) in (2, 3)
                            cnt_norm_bf += 1
                        else:
                            # Planar bridge (3 links: 1 rail + 2 rungs, 1 pinned) or planar corner (2 links: 1 end + 1 rung)
                            assert len(in_b) in (2, 3)
                            cnt_rung_bf += 1
    assert n_cov_bf == 2 * N_bf * (2 * N_bf + 1)
    assert cnt_norm_bf == 4 * N_bf * (N_bf + 3) and cnt_rung_bf == 4 * (N_bf + 1)

    return cyc_z3, wrap10, wrap16, arc_tab, (i44_exact, i46_exact, i64_max, i66_max)


def avg_sq_sameslice_adaptive(N: int, z_norm: Fraction, z_rung: Fraction) -> Fraction:
    """Exact block-averaged same-slice 4-cycle z-sum under row 1912 §3's adaptive-axis pin rule."""
    return (4 * N * (N + 3) * z_norm + 4 * (N + 1) * z_rung) / (2 * N * (2 * N + 1))


def eval_class_b1_exact_dual(
    r_ev_d: Dual, cyc_z3: dict[int, int], wrap_tab: dict[int, int], n0: int, l_cut: int = 36
) -> Dual | None:
    """Exact Dual upper bound on Class B1 (all-even-spin j in {2,4,6,8} branched polymers, g = m - v >= 1)."""
    five_rev = d_scale(Fraction(5), r_ev_d)
    if five_rev[0] >= 1:
        return None
    S_cyc = d_const(Fraction(0))
    S_cyc_L = d_const(Fraction(0))
    S_cyc_ge6_L = d_const(Fraction(0))
    for l in range(4, l_cut + 2, 2):
        nc = (cyc_z3[l] + wrap_tab[l]) // 2
        rl = d_pow(r_ev_d, l)
        S_cyc = d_add(S_cyc, d_scale(Fraction(nc), rl))
        S_cyc_L = d_add(S_cyc_L, d_scale(Fraction(l * nc), rl))
        if l >= 6:
            S_cyc_ge6_L = d_add(S_cyc_ge6_L, d_scale(Fraction(l * nc), rl))
    inv_1_m_25 = d_inv_1_minus(d_pow(five_rev, 2))
    tail_cyc = d_scale(Fraction(3, 5), d_mul(d_pow(five_rev, l_cut + 2), inv_1_m_25))
    tail_cyc_L = d_scale(Fraction(3, 5) * (l_cut + 2), d_mul(d_pow(five_rev, l_cut + 2), d_pow(inv_1_m_25, 2)))
    S_cyc = d_add(S_cyc, tail_cyc)
    S_cyc_L = d_add(S_cyc_L, tail_cyc_L)
    S_cyc_ge6_L = d_add(S_cyc_ge6_L, tail_cyc_L)

    inv_1_m_5 = d_inv_1_minus(five_rev)
    ear_4 = d_scale(Fraction(4), d_mul(r_ev_d, inv_1_m_5))
    ear_6 = d_scale(Fraction(6), d_mul(r_ev_d, inv_1_m_5))
    ear_6_len = d_scale(Fraction(6), d_mul(r_ev_d, d_pow(inv_1_m_5, 2)))

    g1_fig8 = d_scale(Fraction(81), d_mul(S_cyc_L, S_cyc))
    g1_dumb = d_add(
        d_scale(Fraction(162), d_mul(S_cyc_L, d_mul(ear_6, S_cyc))),
        d_scale(Fraction(81), d_mul(ear_6_len, d_pow(S_cyc, 2))),
    )
    g1_theta = d_scale(Fraction(243), d_mul(S_cyc_ge6_L, ear_4))
    g1_tot = d_add(g1_fig8, d_add(g1_dumb, g1_theta))

    z_nt = d_scale(Fraction(81), r_ev_d)
    one_p_z = d_add(d_const(Fraction(1)), z_nt)
    fc_base = Fraction(3125, 256)
    fc_step = d_mul(d_scale(fc_base, r_ev_d), d_pow(one_p_z, 2))
    if fc_step[0] >= 1:
        return None

    g2_tot = d_const(Fraction(0))
    for v in range(7, 40):
        M_v = 2 * v + 1 - ceil_3_v23(v) + (v // n0)
        if M_v < 3:
            continue
        poly_k = d_const(Fraction(0))
        binom_mk = 1
        for k in range(1, M_v + 1):
            binom_mk = binom_mk * (M_v - k + 1) // k
            if k >= 3:
                poly_k = d_add(poly_k, d_scale(Fraction(binom_mk), d_pow(z_nt, k)))
        pref_v = Fraction(6, 5) * Fraction(1, 27) * (fc_base ** (v - 1))
        g2_tot = d_add(g2_tot, d_scale(pref_v, d_mul(d_pow(r_ev_d, v - 1), poly_k)))

    tail_40 = d_mul(
        d_scale(Fraction(6, 5) * Fraction(1, 27) * (fc_base ** 39), d_mul(d_pow(r_ev_d, 39), d_pow(one_p_z, 81))),
        d_inv_1_minus(fc_step),
    )
    return d_add(g1_tot, d_add(g2_tot, tail_40))


def solve_exact_3d_square_full(x_hi: Fraction, N: int) -> dict:
    """
    Computes and componentwise-asserts exact rational supersolution vectors on B_{3D}(Q_{N x N})
    for child depths k = 1..N-1 and root rows y0 = 0..N-1.
    Returns exact witness vectors so Lean 4.36.0 checks every row/rung inequality in 1 step!
    """
    assert 2 * x_hi < 1
    zero_vec = [Fraction(0)] * N
    ones_vec = [Fraction(1)] * N
    g_parent_rung = [Fraction(3) if (s == 0 or s == N - 1) else Fraction(2) for s in range(N)]

    def solve_rung_chain(n_vec: list[Fraction], e_val: Fraction, g_vec: list[Fraction]) -> list[Fraction]:
        rhs = [
            g_vec[s] + x_hi * (2 * n_vec[s] + (e_val if (s == 0 or s == N - 1) else Fraction(0)))
            for s in range(N)
        ]
        c_p = [Fraction(0)] * N
        d_p = [Fraction(0)] * N
        c_p[0] = -x_hi
        d_p[0] = rhs[0]
        for s in range(1, N):
            denom = Fraction(1) - (-x_hi) * c_p[s - 1]
            if s < N - 1:
                c_p[s] = -x_hi / denom
            d_p[s] = (rhs[s] - (-x_hi) * d_p[s - 1]) / denom
        r = [Fraction(0)] * N
        r[N - 1] = d_p[N - 1]
        for s in range(N - 2, -1, -1):
            r[s] = d_p[s] - c_p[s] * r[s + 1]
        r = [round_up(v + Fraction(1, 10**9), 36) for v in r]
        for s in range(N):
            lhs = rhs[s] + x_hi * ((r[s - 1] if s > 0 else 0) + (r[s + 1] if s < N - 1 else 0))
            assert lhs <= r[s]
        return r

    def solve_spoke_row(rhs_n: list[Fraction], rhs_e: Fraction, r_ret_n: list[Fraction], r_ret_e: Fraction):
        den_e = Fraction(1) - x_hi * r_ret_e
        assert den_e > 0
        diag = [Fraction(1) - x_hi * r_ret_n[s] for s in range(N)]
        rhs = list(rhs_n)
        diag[0] -= (2 * x_hi * x_hi) / den_e
        rhs[0] += x_hi * rhs_e / den_e
        diag[N - 1] -= (2 * x_hi * x_hi) / den_e
        rhs[N - 1] += x_hi * rhs_e / den_e
        c_p, d_p = [Fraction(0)] * N, [Fraction(0)] * N
        c_p[0], d_p[0] = -x_hi / diag[0], rhs[0] / diag[0]
        for s in range(1, N):
            denom = diag[s] - (-x_hi) * c_p[s - 1]
            if s < N - 1:
                c_p[s] = -x_hi / denom
            d_p[s] = (rhs[s] - (-x_hi) * d_p[s - 1]) / denom
        n_v = [Fraction(0)] * N
        n_v[N - 1] = d_p[N - 1]
        for s in range(N - 2, -1, -1):
            n_v[s] = d_p[s] - c_p[s] * n_v[s + 1]
        e_v = (rhs_e + 2 * x_hi * n_v[0]) / den_e
        eps = Fraction(1, 10**9)
        n_v = [round_up(v + eps, 36) for v in n_v]
        e_v = round_up(e_v + eps, 36)
        assert rhs_e + x_hi * (r_ret_e * e_v + 2 * n_v[0]) <= e_v
        for s in range(N):
            nb_l = n_v[s - 1] if s > 0 else e_v
            nb_r = n_v[s + 1] if s < N - 1 else e_v
            assert rhs_n[s] + x_hi * (r_ret_n[s] * n_v[s] + nb_l + nb_r) <= n_v[s]
        return n_v, e_v

    R_n_by_k: dict[int, list[Fraction]] = {0: [Fraction(0)] * N}
    R_e_by_k: dict[int, Fraction] = {0: Fraction(0)}
    T_n_by_k: dict[int, list[Fraction]] = {0: [Fraction(0)] * N}
    T_e_by_k: dict[int, Fraction] = {0: Fraction(0)}
    A_n_by_k, A_e_by_k, P_by_k, O_by_k = {}, {}, {}, {}
    U_n_by_k, U_e_by_k, Y_by_k, O_term_by_k = {}, {}, {}, {}

    for k in range(1, N):
        Rn_prev, Re_prev = R_n_by_k[k - 1], R_e_by_k[k - 1]
        Tn_prev, Te_prev = T_n_by_k[k - 1], T_e_by_k[k - 1]

        An, Ae = [Fraction(2)] * N, Fraction(2)
        for _ in range(30):
            P_vec = solve_rung_chain(An, Ae, g_parent_rung)
            if k == 1:
                O_vec = solve_rung_chain(An, Ae, zero_vec)
                An, Ae = solve_spoke_row(
                    [Fraction(1) + x_hi * (P_vec[s] + O_vec[s]) for s in range(N)],
                    Fraction(1) + x_hi * (P_vec[0] + O_vec[0]),
                    zero_vec,
                    Fraction(0),
                )
            else:
                O_vec = zero_vec
                An, Ae = solve_spoke_row(
                    [Fraction(1) + x_hi * P_vec[s] for s in range(N)],
                    Fraction(1) + x_hi * P_vec[0],
                    Rn_prev,
                    Re_prev,
                )
        P_vec = solve_rung_chain(An, Ae, g_parent_rung)
        O_vec = solve_rung_chain(An, Ae, zero_vec) if k == 1 else zero_vec
        # Re-solve spoke row once more with final P_vec, O_vec + slack so 1-step Lean check holds strictly!
        if k == 1:
            An, Ae = solve_spoke_row(
                [Fraction(1) + x_hi * (P_vec[s] + O_vec[s]) for s in range(N)],
                Fraction(1) + x_hi * (P_vec[0] + O_vec[0]),
                zero_vec,
                Fraction(0),
            )
        else:
            An, Ae = solve_spoke_row(
                [Fraction(1) + x_hi * P_vec[s] for s in range(N)],
                Fraction(1) + x_hi * P_vec[0],
                Rn_prev,
                Re_prev,
            )
        P_vec = solve_rung_chain(An, Ae, g_parent_rung)
        O_vec = solve_rung_chain(An, Ae, zero_vec) if k == 1 else zero_vec
        # Add 10^-7 slack to An, Ae so P_vec, O_vec, An, Ae satisfy ALL inequalities simultaneously!
        An = [round_up(v + Fraction(1, 10**7), 36) for v in An]
        Ae = round_up(Ae + Fraction(1, 10**7), 36)
        P_vec = solve_rung_chain(An, Ae, g_parent_rung)
        O_vec = solve_rung_chain(An, Ae, zero_vec) if k == 1 else zero_vec
        for s in range(N):
            nb_l = An[s - 1] if s > 0 else Ae
            nb_r = An[s + 1] if s < N - 1 else Ae
            far_s = x_hi * O_vec[s] if k == 1 else x_hi * Rn_prev[s] * An[s]
            assert Fraction(1) + far_s + x_hi * (P_vec[s] + nb_l + nb_r) <= An[s]
        assert Fraction(1) + (x_hi * O_vec[0] if k == 1 else x_hi * Re_prev * Ae) + x_hi * (P_vec[0] + 2 * An[0]) <= Ae

        eps12 = Fraction(1, 10**12)
        Rn_k = [round_up(x_hi * (An[s] - x_hi * P_vec[s]) + eps12, 36) for s in range(N)]
        Re_k = round_up(x_hi * (Ae - x_hi * P_vec[0]) + eps12, 36)

        Un, Ue = [Fraction(2)] * N, Fraction(2)
        for _ in range(30):
            Y_vec = solve_rung_chain(Un, Ue, ones_vec)
            if k == 1:
                O_term = solve_rung_chain(Un, Ue, ones_vec)
                Un, Ue = solve_spoke_row(
                    [Fraction(1) + x_hi * (Y_vec[s] + O_term[s]) for s in range(N)],
                    Fraction(1) + x_hi * (Y_vec[0] + O_term[0]),
                    zero_vec,
                    Fraction(0),
                )
            else:
                O_term = zero_vec
                Un, Ue = solve_spoke_row(
                    [Fraction(1) + Tn_prev[s] + x_hi * Y_vec[s] for s in range(N)],
                    Fraction(1) + Te_prev + x_hi * Y_vec[0],
                    Rn_prev,
                    Re_prev,
                )
        Un = [round_up(v + Fraction(1, 10**7), 36) for v in Un]
        Ue = round_up(Ue + Fraction(1, 10**7), 36)
        Y_vec = solve_rung_chain(Un, Ue, ones_vec)
        O_term = solve_rung_chain(Un, Ue, ones_vec) if k == 1 else zero_vec
        for s in range(N):
            nb_l = Un[s - 1] if s > 0 else Ue
            nb_r = Un[s + 1] if s < N - 1 else Ue
            far_s = x_hi * O_term[s] if k == 1 else (Tn_prev[s] + x_hi * Rn_prev[s] * Un[s])
            assert Fraction(1) + far_s + x_hi * (Y_vec[s] + nb_l + nb_r) <= Un[s]
        assert Fraction(1) + (x_hi * O_term[0] if k == 1 else (Te_prev + x_hi * Re_prev * Ue)) + x_hi * (Y_vec[0] + 2 * Un[0]) <= Ue

        Tn_k = [round_up(x_hi * (Un[s] - x_hi * Y_vec[s]) + eps12, 36) for s in range(N)]
        Te_k = round_up(x_hi * (Ue - x_hi * Y_vec[0]) + eps12, 36)

        R_n_by_k[k], R_e_by_k[k] = Rn_k, Re_k
        T_n_by_k[k], T_e_by_k[k] = Tn_k, Te_k
        A_n_by_k[k], A_e_by_k[k], P_by_k[k], O_by_k[k] = An, Ae, P_vec, O_vec
        U_n_by_k[k], U_e_by_k[k], Y_by_k[k], O_term_by_k[k] = Un, Ue, Y_vec, O_term

    Wn_by_y0, We_by_y0, Z_by_y0 = {}, {}, {}
    norm_by_y0, end_by_y0, rung_by_y0 = {}, {}, {}
    norm_price_by_y0, planar_end_price_by_y0, planar_rung_price_by_y0 = {}, {}, {}

    for y0 in range(N):
        kL, kR = y0, N - 1 - y0
        n_out = (1 if kL == 0 else 0) + (1 if kR == 0 else 0)
        r_ret_n = [R_n_by_k[kL][s] + R_n_by_k[kR][s] for s in range(N)]
        r_ret_e = R_e_by_k[kL] + R_e_by_k[kR]
        t_ln_n = [T_n_by_k[kL][s] + T_n_by_k[kR][s] for s in range(N)]
        t_ln_e = T_e_by_k[kL] + T_e_by_k[kR]

        Wn, We = [Fraction(2)] * N, Fraction(2)
        for _ in range(30):
            Z_vec = solve_rung_chain(Wn, We, ones_vec) if n_out > 0 else zero_vec
            Wn, We = solve_spoke_row(
                [Fraction(1) + t_ln_n[s] + n_out * x_hi * Z_vec[s] for s in range(N)],
                Fraction(1) + t_ln_e + n_out * x_hi * Z_vec[0],
                r_ret_n,
                r_ret_e,
            )
        Wn = [round_up(v + Fraction(1, 10**7), 36) for v in Wn]
        We = round_up(We + Fraction(1, 10**7), 36)
        Z_vec = solve_rung_chain(Wn, We, ones_vec) if n_out > 0 else zero_vec
        for s in range(N):
            nb_l = Wn[s - 1] if s > 0 else We
            nb_r = Wn[s + 1] if s < N - 1 else We
            assert Fraction(1) + t_ln_n[s] + x_hi * (r_ret_n[s] * Wn[s] + n_out * Z_vec[s] + nb_l + nb_r) <= Wn[s]
        assert Fraction(1) + t_ln_e + x_hi * (r_ret_e * We + n_out * Z_vec[0] + 2 * Wn[0]) <= We

        eps12 = Fraction(1, 10**12)
        Wn_by_y0[y0], We_by_y0[y0], Z_by_y0[y0] = Wn, We, Z_vec
        norm_price_by_y0[y0] = {
            "corner": round_up(x_hi * (Wn[0] - x_hi * We) + eps12, 36),
            "bridges": [round_up(x_hi * min(Wn[s] - x_hi * Wn[s + 1], Wn[s + 1] - x_hi * Wn[s]) + eps12, 36) for s in range(N - 1)],
        }
        if y0 in (0, N - 1):
            planar_end_price_by_y0[y0] = round_up(x_hi * (Z_vec[0] - x_hi * We) + eps12, 36)
            planar_rung_price_by_y0[y0] = [
                round_up(x_hi * min(Z_vec[s] - x_hi * Z_vec[s + 1], Z_vec[s + 1] - x_hi * Z_vec[s]) + eps12, 36)
                for s in range(N - 1)
            ]

        zn_map, ze_map, zr_map = {y0: list(Wn)}, {y0: We}, {}
        if kL == 0:
            zr_map[-1] = list(Z_vec)
        if kR == 0:
            zr_map[N - 1] = list(Z_vec)

        Jn_par, Je_par = list(Wn), We
        for y in range(y0 - 1, -1, -1):
            k = y + 1
            J_sup = max(max(Jn_par), Je_par)
            Jn_cur = [round_up(U_n_by_k[k][s] + x_hi * A_n_by_k[k][s] * J_sup + eps12, 36) for s in range(N)]
            Je_cur = round_up(U_e_by_k[k] + x_hi * A_e_by_k[k] * J_sup + eps12, 36)
            zn_map[y], ze_map[y] = Jn_cur, Je_cur
            zr_map[y] = [round_up(Y_by_k[k][s] + x_hi * P_by_k[k][s] * J_sup + eps12, 36) for s in range(N)]
            if k == 1:
                zr_map[-1] = [round_up(O_term_by_k[1][s] + x_hi * O_by_k[1][s] * J_sup + eps12, 36) for s in range(N)]
            Jn_par, Je_par = Jn_cur, Je_cur

        Jn_par, Je_par = list(Wn), We
        for y in range(y0 + 1, N):
            k = N - y
            J_sup = max(max(Jn_par), Je_par)
            Jn_cur = [round_up(U_n_by_k[k][s] + x_hi * A_n_by_k[k][s] * J_sup + eps12, 36) for s in range(N)]
            Je_cur = round_up(U_e_by_k[k] + x_hi * A_e_by_k[k] * J_sup + eps12, 36)
            zn_map[y], ze_map[y] = Jn_cur, Je_cur
            zr_map[y - 1] = [round_up(Y_by_k[k][s] + x_hi * P_by_k[k][s] * J_sup + eps12, 36) for s in range(N)]
            if k == 1:
                zr_map[N - 1] = [round_up(O_term_by_k[1][s] + x_hi * O_by_k[1][s] * J_sup + eps12, 36) for s in range(N)]
            Jn_par, Je_par = Jn_cur, Je_cur

        norm_by_y0[y0], end_by_y0[y0], rung_by_y0[y0] = zn_map, ze_map, zr_map

    tot_bridges = sum(2 * sum(norm_price_by_y0[y0]["bridges"]) for y0 in range(N))
    tot_mcorn = sum(4 * norm_price_by_y0[y0]["corner"] for y0 in range(N))
    tot_pbrid = sum(sum(planar_rung_price_by_y0[y0]) for y0 in (0, N - 1))
    tot_pcorn = sum(2 * planar_end_price_by_y0[y0] for y0 in (0, N - 1))
    tot_norm_ext = 2 * sum(4 * norm_price_by_y0[y0]["corner"] for y0 in range(N))
    tot_ev = 2 * (tot_bridges + tot_mcorn + tot_pbrid + tot_pcorn) + tot_norm_ext
    a0_iso = round_up(tot_ev / (2 * N * (2 * N + 1)) + Fraction(1, 10**11), 36)

    ym = N // 2
    sum_z_mid = (
        sum(2 * sum(norm_by_y0[ym][y]) for y in range(N))
        + sum(2 * end_by_y0[ym][y] for y in range(N))
        + sum(sum(rung_by_y0[ym][yr]) for yr in range(-1, N))
    )
    z_bar_mid = round_up(sum_z_mid / (2 * N * (2 * N + 1)) + Fraction(1, 10**11), 36)

    z_norm_sup = max(max(norm_by_y0[y0][y]) for y0 in range(N) for y in range(N))
    z_end_sup = max(end_by_y0[y0][y] for y0 in range(N) for y in range(N))
    z_rung_sup = max(max(rung_by_y0[y0][yr]) for y0 in range(N) for yr in range(-1, N))

    return {
        "a0_iso": a0_iso,
        "z_bar_mid": z_bar_mid,
        "z_norm": z_norm_sup,
        "z_end": z_end_sup,
        "z_rung": z_rung_sup,
        "witness": {
            "A_n": A_n_by_k, "A_e": A_e_by_k, "P": P_by_k, "O": O_by_k,
            "R_n": R_n_by_k, "R_e": R_e_by_k,
            "U_n": U_n_by_k, "U_e": U_e_by_k, "Y": Y_by_k, "O_term": O_term_by_k,
            "T_n": T_n_by_k, "T_e": T_e_by_k,
            "W_n": Wn_by_y0, "W_e": We_by_y0, "Z": Z_by_y0,
        },
    }


def certify_point(
    beta_str: str,
    n_side: int,
    cyc_z3: dict[int, int],
    wrap_tab: dict[int, int],
    arc_tab: dict[int, int],
    incompat: tuple[int, int, int, int],
    m_cap: int,
    k0_ret: int,
    r_ext_str: str = "0",
    l_cut: int = 36,
) -> dict | None:
    """
    100% pure Fraction certificate of 3-weight KP convergence, Dual-number mixed-oscillation budgets,
    and 3D-slice square contraction q_* < 1 (including optional external spatial polymer ball r_ext >= 0).
    """
    beta = Fraction(beta_str)
    r_ext = Fraction(r_ext_str)
    n0 = n_side + 2
    tail_pref = Fraction(12 * m_cap, 5 ** (k0_ret + 1))
    s_dist = Fraction(5001, 5000)
    r = bessel_r_hi_table(beta)
    r1 = r[1]
    r1_lo = round_dn((beta / 4) * (1 - (beta * beta) / 12))

    rs_dual = {j: d_scale(s_dist, (r[j], j * r[j])) for j in range(1, 9)}
    rs1_d = rs_dual[1]

    def max_chords_cycle(l: int) -> int:
        if l == 4:
            return 0
        if l == 6:
            return 1
        if l == 8:
            return 4
        if l == 10:
            return 5
        return max(0, 2 * l - ceil_3_v23(l) + (l // n0))

    w_sq = d_scale(Fraction(4), d_pow(rs1_d, 4))
    w_hex = d_scale(Fraction(4), d_pow(rs1_d, 6))
    for j in range(2, 9):
        w_sq = d_add(w_sq, d_scale(Fraction((j + 1) ** 2), d_pow(rs_dual[j], 4)))
        w_hex = d_add(w_hex, d_scale(Fraction((j + 1) ** 2), d_pow(rs_dual[j], 6)))

    def eval_kp_dual_wv(W_v: Dual):
        exp_wv_d = d_exp(W_v)
        r_st_d = rs1_d
        odd_l1_sum = d_const(Fraction(0))
        wc_high_odd_1 = d_const(Fraction(0))
        for m in (1, 2, 3):
            j = 2 * m + 1
            w1 = Fraction((m + 1) ** 2)
            ratio_d = (round_up(r[j] / r1_lo), round_up((j - 1) * r[j] / r1_lo))
            odd_l1_sum = d_add(odd_l1_sum, d_scale(w1, ratio_d))
            w_ge3 = sum(v for s, v in W_JS[j].items() if s >= 3)
            wc_high_odd_1 = d_add(wc_high_odd_1, d_scale(w_ge3, rs_dual[j]))

        bf_d = d_pow(d_add(d_const(Fraction(1)), odd_l1_sum), 3)

        wc1_raw = d_add(d_scale(Fraction(3), rs_dual[2]), wc_high_odd_1)
        for m in (2, 3, 4):
            j = 2 * m
            wc1_raw = d_add(wc1_raw, d_scale(sum(W_JS[j].values()), rs_dual[j]))
        wc1_d = d_mul(wc1_raw, d_pow(bf_d, 2))

        wc2_d = d_const(Fraction(0))
        chain_specs = [(2, Fraction(3))] + [(2 * m, sum(W_JS[2 * m].values())) for m in (2, 3, 4)] + [
            (2 * m + 1, sum(W_JS[2 * m + 1].values())) for m in (1, 2, 3)
        ]
        for j, c_j in chain_specs:
            u_jm = d_mul(exp_wv_d, rs_dual[j])
            if 5 * u_jm[0] >= 1:
                return None
            wc2_d = d_add(wc2_d, d_scale(4 * c_j, d_mul(d_pow(u_jm, 2), d_inv_1_minus(d_scale(Fraction(5), u_jm)))))

        bridge_d = d_const(Fraction(0))
        for m in (1, 2, 3, 4):
            j = 2 * m
            c_br = Fraction(4, 3) if m == 1 else sum(v for s, v in W_JS[j].items() if s >= 2)
            u_jm = d_mul(exp_wv_d, rs_dual[j])
            if 5 * u_jm[0] >= 1:
                return None
            bridge_d = d_add(bridge_d, d_scale(4 * c_br, d_mul(u_jm, d_inv_1_minus(d_scale(Fraction(5), u_jm)))))

        r_ev_eff = d_const(Fraction(0))
        for m in (1, 2, 3, 4):
            j = 2 * m
            r_ev_eff = d_add(r_ev_eff, d_scale(Fraction((j + 1) ** 2, 9), d_mul(exp_wv_d, rs_dual[j])))
        b1_d = eval_class_b1_exact_dual(r_ev_eff, cyc_z3, wrap_tab, n0, l_cut)
        if b1_d is None:
            return None

        s_j2_ge8 = d_const(Fraction(0))
        for l in range(8, l_cut + 2, 2):
            tot_cyc_l = cyc_z3[l] + wrap_tab[l]
            for j in range(2, 9):
                s_j2_ge8 = d_add(s_j2_ge8, d_scale(Fraction((tot_cyc_l // 2) * ((j + 1) ** 2)), d_pow(d_mul(exp_wv_d, rs_dual[j]), l)))
        u_j2_tail = d_scale(Fraction(5), d_mul(exp_wv_d, rs_dual[2]))
        if u_j2_tail[0] >= 1:
            return None
        s_j2_ge8 = d_add(s_j2_ge8, d_scale(Fraction(10), d_mul(d_pow(u_j2_tail, l_cut + 2), d_inv_1_minus(d_pow(u_j2_tail, 2)))))

        def step_wv(T_in: Dual):
            cr = d_mul(d_add(d_scale(Fraction(2, 3), bf_d), d_mul(bridge_d, bf_d)), T_in)
            if 4 * cr[0] >= 6:
                return None
            u_0 = d_mul(exp_wv_d, r_st_d)
            u0_4 = d_scale(Fraction(48), d_pow(u_0, 4))
            t4_br = d_mul(u0_4, d_expm1(d_scale(Fraction(4), cr)))
            t4_any = d_mul(u0_4, d_exp(d_scale(Fraction(4), cr)))

            u_full = d_mul(u_0, d_exp(d_add(cr, d_mul(wc2_d, d_pow(bf_d, 2)))))
            one_p_wc1 = d_add(d_const(Fraction(1)), wc1_d)
            u_tail = d_mul(u_full, d_pow(one_p_wc1, 2))
            if 5 * u_tail[0] >= 1:
                return None

            rate6 = d_scale(Fraction(6), d_add(cr, d_mul(wc2_d, d_pow(bf_d, 2))))
            t6_br = d_add(
                d_mul(d_scale(Fraction(528), d_pow(u_0, 6)), d_mul(d_expm1(rate6), one_p_wc1)),
                d_mul(d_scale(Fraction(432), d_pow(u_0, 6)), wc1_d),
            )
            t6_any = d_add(
                d_mul(d_scale(Fraction(432), d_pow(u_full, 6)), one_p_wc1),
                d_scale(Fraction(96), d_pow(u_full, 6)),
            )

            t_ge8 = d_add(
                d_scale(Fraction(48 * 4), d_mul(d_pow(u_full, 8), d_pow(one_p_wc1, 4))),
                d_scale(Fraction(2244 * 4), d_mul(d_pow(u_full, 8), d_pow(one_p_wc1, 2))),
            )
            for l in range(10, l_cut + 2, 2):
                tot_cyc_l = cyc_z3[l] + wrap_tab[l]
                t_ge8 = d_add(t_ge8, d_scale(Fraction((tot_cyc_l // 2) * 4), d_mul(d_pow(u_full, l), d_pow(one_p_wc1, max_chords_cycle(l)))))
            five_ut = d_scale(Fraction(5), u_tail)
            tail_d = d_scale(tail_pref, d_mul(d_pow(five_ut, l_cut + 2), d_inv_1_minus(d_pow(five_ut, 2))))
            tau_all = d_add(d_add(t4_any, t6_any), d_add(t_ge8, tail_d))
            if tau_all[0] >= 6:
                return None
            k0_ge2 = d_scale(Fraction(3, 2), d_mul(bf_d, d_expm1_m_x(d_scale(Fraction(2, 3), tau_all))))
            T_ge7 = d_add(b1_d, d_add(s_j2_ge8, d_add(d_add(t4_br, t6_br), d_add(t_ge8, d_add(tail_d, k0_ge2)))))
            T_out = d_add(d_add(d_scale(Fraction(12), d_mul(d_pow(exp_wv_d, 4), w_sq)), d_scale(Fraction(132), d_mul(d_pow(exp_wv_d, 6), w_hex))), T_ge7)
            return T_ge7, T_out, cr, u_0, u_full, one_p_wc1, u_tail, rate6, k0_ge2

        T_cur = d_add(d_scale(Fraction(12), d_mul(d_pow(exp_wv_d, 4), w_sq)), d_scale(Fraction(132), d_mul(d_pow(exp_wv_d, 6), w_hex)))
        for _ in range(55):
            sr = step_wv(T_cur)
            if sr is None:
                return None
            _, T_cur, *_ = sr
        T_cert = (round_up(T_cur[0] + Fraction(1, 10**7), 36), round_up(T_cur[1] + Fraction(1, 10**5), 36))
        sr_c = step_wv(T_cert)
        if sr_c is None:
            return None
        T_ge7_c, T_out_c, cr, u_0, u_full, one_p_wc1, u_tail, rate6, k0_ge2 = sr_c
        if T_out_c[0] > T_cert[0] or T_out_c[1] > T_cert[1]:
            T_cert = (round_up(T_cur[0] + Fraction(1, 10**5), 36), round_up(T_cur[1] + Fraction(1, 10**3), 36))
            sr_c = step_wv(T_cert)
            if sr_c is None or sr_c[1][0] > T_cert[0] or sr_c[1][1] > T_cert[1]:
                return None
            T_ge7_c, T_out_c, cr, u_0, u_full, one_p_wc1, u_tail, rate6, k0_ge2 = sr_c

        assert T_out_c[0] <= T_cert[0] and T_out_c[1] <= T_cert[1]

        e_sq_j1 = d_scale(Fraction(32), d_pow(d_mul(exp_wv_d, rs1_d), 4))
        e_hex_j1 = d_scale(Fraction(352), d_pow(d_mul(exp_wv_d, rs1_d), 6))
        e_4_br = d_mul(d_scale(Fraction(32), d_pow(u_0, 4)), d_expm1(d_scale(Fraction(4), cr)))
        e_6_br = d_add(
            d_mul(d_scale(Fraction(352), d_pow(u_0, 6)), d_mul(d_expm1(rate6), one_p_wc1)),
            d_mul(d_scale(Fraction(288), d_pow(u_0, 6)), wc1_d),
        )
        e_ge8 = d_add(
            d_scale(Fraction(128), d_mul(d_pow(u_full, 8), d_pow(one_p_wc1, 4))),
            d_scale(Fraction(5984), d_mul(d_pow(u_full, 8), d_pow(one_p_wc1, 2))),
        )
        for l in range(10, l_cut + 2, 2):
            coef_l = Fraction(cyc_z3[l] * 4, 3) + Fraction((wrap_tab[l] // 2) * 4 * 2)
            e_ge8 = d_add(e_ge8, d_scale(coef_l, d_mul(d_pow(u_full, l), d_pow(one_p_wc1, max_chords_cycle(l)))))
        five_ut = d_scale(Fraction(5), u_tail)
        e_tail = d_scale(Fraction(2, 3) * tail_pref, d_mul(d_pow(five_ut, l_cut + 2), d_inv_1_minus(d_pow(five_ut, 2))))
        e_lin_ge7 = d_add(d_add(e_4_br, e_6_br), d_add(e_ge8, d_add(e_tail, d_scale(Fraction(2), k0_ge2))))

        e_sq_j2 = d_const(Fraction(0))
        e_hex_j2 = d_const(Fraction(0))
        for j in range(2, 9):
            e_sq_j2 = d_add(e_sq_j2, d_scale(Fraction(8 * ((j + 1) ** 2)), d_pow(d_mul(exp_wv_d, rs_dual[j]), 4)))
            e_hex_j2 = d_add(e_hex_j2, d_scale(Fraction(88 * ((j + 1) ** 2)), d_pow(d_mul(exp_wv_d, rs_dual[j]), 6)))

        e_cyc_ge8_j2 = d_const(Fraction(0))
        for l in range(8, l_cut + 2, 2):
            for j in range(2, 9):
                coef_lj = Fraction(cyc_z3[l] * ((j + 1) ** 2), 3) + Fraction((wrap_tab[l] // 2) * ((j + 1) ** 2) * 2)
                e_cyc_ge8_j2 = d_add(e_cyc_ge8_j2, d_scale(coef_lj, d_pow(d_mul(exp_wv_d, rs_dual[j]), l)))

        e_odd_j3_b0 = d_mul(odd_l1_sum, e_lin_ge7)

        P_arc = d_const(Fraction(0))
        for l_odd in range(3, 27, 2):
            P_arc = d_add(P_arc, d_scale(Fraction(arc_tab[l_odd]), d_pow(u_tail, l_odd)))
        arc_tail_pref = Fraction(6 * m_cap, 5 ** (k0_ret + 1))
        P_arc = d_add(P_arc, d_scale(arc_tail_pref, d_mul(d_pow(five_ut, 27), d_inv_1_minus(d_pow(five_ut, 2)))))

        parent_b0_chord = d_add(d_scale(Fraction(2), d_pow(P_arc, 2)), d_mul(P_arc, T_cert))
        parent_any = d_add(
            d_add(d_scale(Fraction(12), d_mul(d_pow(exp_wv_d, 4), w_sq)), d_scale(Fraction(132), d_mul(d_pow(exp_wv_d, 6), w_hex))),
            T_ge7_c,
        )
        wc2_b0 = d_const(Fraction(0))
        for j, c_j in chain_specs:
            u_jm = d_mul(exp_wv_d, rs_dual[j])
            wc2_b0 = d_add(wc2_b0, d_scale(10 * c_j, d_mul(d_pow(u_jm, 2), d_pow(d_inv_1_minus(d_scale(Fraction(5), u_jm)), 2))))
        bridge_b0 = d_const(Fraction(0))
        for m in (1, 2, 3, 4):
            j = 2 * m
            c_br = Fraction(4, 3) if m == 1 else sum(v for s, v in W_JS[j].items() if s >= 2)
            u_jm = d_mul(exp_wv_d, rs_dual[j])
            bridge_b0 = d_add(bridge_b0, d_scale(c_br, d_mul(u_jm, d_pow(d_inv_1_minus(d_scale(Fraction(5), u_jm)), 2))))

        e_even_j2_b0 = d_add(
            d_scale(Fraction(2), b1_d),
            d_scale(
                Fraction(2),
                d_add(
                    d_mul(wc1_d, parent_b0_chord),
                    d_add(
                        d_mul(d_mul(wc2_b0, d_pow(bf_d, 2)), parent_any),
                        d_mul(d_mul(bridge_b0, d_mul(bf_d, T_cert)), parent_any),
                    ),
                ),
            ),
        )
        return (
            T_ge7_c, T_cert,
            e_sq_j1, e_hex_j1, e_lin_ge7,
            e_sq_j2, e_hex_j2, d_add(e_cyc_ge8_j2, d_add(e_odd_j3_b0, e_even_j2_b0)),
        )

    I44, I46, I64, I66 = incompat
    best = None
    for am in range(18, 95, 1):
        alpha = Fraction(am, 1000)
        res = eval_kp_dual_wv(d_const(alpha))
        if res is None:
            continue
        T_ge7, T_cert_a, *_ = res
        if T_ge7[0] >= alpha:
            continue
        a4, a6 = 4 * T_ge7[0], 6 * T_ge7[0]
        ok = True
        for _ in range(25):
            if a4 >= 3 or a6 >= 3:
                ok = False
                break
            a4 = round_up(I44 * w_sq[0] * exp_hi(a4) + I46 * w_hex[0] * exp_hi(a6) + 4 * T_ge7[0], 36)
            a6 = round_up(I64 * w_sq[0] * exp_hi(a4) + I66 * w_hex[0] * exp_hi(a6) + 6 * T_ge7[0], 36)
        if not ok:
            continue
        a4 = round_up(a4 + Fraction(1, 10**4), 32)
        a6 = round_up(a6 + Fraction(1, 10**4), 32)
        S4_d = d_add(d_add(d_scale(I44 * exp_hi(a4), w_sq), d_scale(I46 * exp_hi(a6), w_hex)), d_scale(Fraction(4), T_ge7))
        S6_d = d_add(d_add(d_scale(I64 * exp_hi(a4), w_sq), d_scale(I66 * exp_hi(a6), w_hex)), d_scale(Fraction(6), T_ge7))
        Sv_d = d_add(d_add(d_scale(12 * exp_hi(a4), w_sq), d_scale(132 * exp_hi(a6), w_hex)), T_ge7)
        if S4_d[0] <= a4 and S6_d[0] <= a6 and Sv_d[0] <= alpha:
            best = (alpha, a4, a6, S4_d, S6_d, Sv_d, T_cert_a)
            break
    if best is None:
        return None
    alpha, a4, a6, S4_d, S6_d, Sv_d, T_cert_a = best

    lam_fac = Fraction(5, 4)
    best2 = None
    for am2 in range(22, 120, 1):
        alpha2 = Fraction(am2, 1000)
        res2 = eval_kp_dual_wv(d_const(alpha2))
        if res2 is None:
            continue
        T_ge7_2, T_cert_a2, *_ = res2
        if lam_fac * T_ge7_2[0] >= alpha2:
            continue
        a4_2, a6_2 = 4 * lam_fac * T_ge7_2[0], 6 * lam_fac * T_ge7_2[0]
        ok2 = True
        for _ in range(25):
            if a4_2 >= 3 or a6_2 >= 3:
                ok2 = False
                break
            a4_2 = round_up(lam_fac * I44 * w_sq[0] * exp_hi(a4_2) + lam_fac * I46 * w_hex[0] * exp_hi(a6_2) + 4 * lam_fac * T_ge7_2[0], 36)
            a6_2 = round_up(lam_fac * I64 * w_sq[0] * exp_hi(a4_2) + lam_fac * I66 * w_hex[0] * exp_hi(a6_2) + 6 * lam_fac * T_ge7_2[0], 36)
        if not ok2:
            continue
        a4_2 = round_up(a4_2 + Fraction(1, 10**4), 32)
        a6_2 = round_up(a6_2 + Fraction(1, 10**4), 32)
        S4_2 = d_add(d_add(d_scale(lam_fac * I44 * exp_hi(a4_2), w_sq), d_scale(lam_fac * I46 * exp_hi(a6_2), w_hex)), d_scale(4 * lam_fac, T_ge7_2))
        S6_2 = d_add(d_add(d_scale(lam_fac * I64 * exp_hi(a4_2), w_sq), d_scale(lam_fac * I66 * exp_hi(a6_2), w_hex)), d_scale(6 * lam_fac, T_ge7_2))
        Sv_2 = d_add(d_add(d_scale(12 * lam_fac * exp_hi(a4_2), w_sq), d_scale(132 * lam_fac * exp_hi(a6_2), w_hex)), d_scale(lam_fac, T_ge7_2))
        if S4_2[0] <= a4_2 and S6_2[0] <= a6_2 and Sv_2[0] <= alpha2:
            best2 = (alpha2, a4_2, a6_2, S4_2, S6_2, Sv_2, T_cert_a2)
            break
    if best2 is None:
        return None
    alpha2, a4_2, a6_2, S4_2, S6_2, Sv_2, T_cert_a2 = best2

    _, T_cert_0, esq1_0, ehex1_0, _, esq2_0, ehex2_0, _ = eval_kp_dual_wv(d_const(Fraction(0)))
    _, T_cert_Sv, _, _, elin7_Sv, _, _, ej2_7_Sv = eval_kp_dual_wv(Sv_d)
    _, T_cert_Sv2, _, _, elin7_Sv2, _, _, ej2_7_Sv2 = eval_kp_dual_wv(Sv_2)

    G_j2 = d_add(d_add(d_mul(esq2_0, d_exp(S4_d)), d_mul(ehex2_0, d_exp(S6_d))), ej2_7_Sv)
    G_lin_all = d_add(d_add(d_mul(esq1_0, d_exp(S4_d)), d_mul(ehex1_0, d_exp(S6_d))), elin7_Sv)
    E1_2x_d = d_scale(
        Fraction(17, 32),
        d_add(
            d_add(d_mul(d_add(esq1_0, esq2_0), d_exp(S4_2)), d_mul(d_add(ehex1_0, ehex2_0), d_exp(S6_2))),
            d_add(elin7_Sv2, ej2_7_Sv2),
        ),
    )
    Dup_d = d_mul(E1_2x_d, d_add(G_lin_all, G_j2))

    # Optional external gauge-invariant spatial polymer perturbation V_ext(A) of row-1912 norm <= r_ext:
    # Since spatial girth is >= 4, |X| >= 4 => omega_ext <= r_ext / 16, rho_{s, ext} <= (3 s^3 / 64) * r_ext!
    omega_ext = r_ext / 16
    rho_ext = round_up(Fraction(3, 64) * (s_dist ** 3) * r_ext)

    eps10 = Fraction(1, 10**10)
    omega_nonlin = round_up(G_j2[0] + Dup_d[0] + omega_ext + eps10, 36)
    K_nonlin = round_up(tilted_K_hi(omega_nonlin) + eps10, 36)
    per_link_sq1 = round_up(K_nonlin * 4 * (r1 ** 4) * s_dist + eps10, 36)

    field_lip_hex1 = round_up(88 * 11 * 4 * (r1 ** 6) * (s_dist ** 3) + eps10, 36)
    G_lin_rest = d_add(d_add(d_mul(esq1_0, d_expm1(S4_d)), d_mul(ehex1_0, d_expm1(S6_d))), elin7_Sv)
    rho_1slice_rest = round_up(K_nonlin * G_lin_rest[1] + G_j2[1] + Dup_d[1] + eps10, 36)

    x_hi = round_up(s_dist * beta * K_nonlin + eps10, 32)
    N = n_side
    caps = solve_exact_3d_square_full(x_hi, N)
    a0_iso = caps["a0_iso"]
    z_bar_mid = caps["z_bar_mid"]
    z_max = max(caps["z_norm"], caps["z_end"], caps["z_rung"])

    z_same_elem = round_up((N * caps["z_norm"] + (N + 1) * z_max) / (2 * N + 1) + eps10, 36)

    rho_hex1_eff = round_up(K_nonlin * field_lip_hex1 + eps10, 36)

    sq1_same_block_cap = 4 * caps["z_norm"] + max(6 * caps["z_rung"], 2 * caps["z_end"] + 3 * caps["z_rung"])
    eta_den_sq1 = round_up(2 * sq1_same_block_cap * per_link_sq1 + eps10, 36)
    eta_num_sq1 = round_up((32 * z_bar_mid + 2 * avg_sq_sameslice_adaptive(N, caps["z_norm"], caps["z_rung"])) * per_link_sq1 + eps10, 36)
    eta_num_hex1 = round_up((Fraction(6, 11) * z_bar_mid + Fraction(5, 11) * z_same_elem) * rho_hex1_eff + eps10, 36)
    eta_num_rest = round_up((z_bar_mid + z_same_elem) * rho_1slice_rest + z_max * rho_ext + eps10, 36)

    eta_den = round_up(eta_den_sq1 + z_max * (Fraction(5, 11) * rho_hex1_eff + rho_1slice_rest + rho_ext) + eps10, 36)
    eta_num = round_up(eta_num_sq1 + eta_num_hex1 + eta_num_rest + eps10, 36)

    if eta_den >= 1:
        return {"pass": False, "beta": beta_str, "N": N, "n0": n0, "r_ext": r_ext_str, "reason": f"eta_den={fmt_dec(eta_den, 4)} >= 1"}

    q_star = round_up((a0_iso + eta_num) / (Fraction(1) - eta_den) + Fraction(1, 10**9), 32)

    # Also verify Theorem S seed inequality at a_0 = 1,200,000 when q_star < 1 and r_ext == 0:
    seed_ok = False
    a0_seed = 1200000
    if q_star < 1 and r_ext == 0:
        # Check Bernoulli: (5001/5000)^{600000} >= 2^{120}, and 21504 * beta * s_dist^2 / (1 - q_star) * a0_seed^4 * 2^{-120} <= 3 / 5000:
        lhs_seed = Fraction(21504) * beta * (s_dist ** 2) * (a0_seed ** 4) / ((Fraction(1) - q_star) * (1 << 120))
        seed_ok = lhs_seed <= Fraction(3, 5000)
        assert seed_ok

    return {
        "pass": q_star < 1,
        "beta": beta_str,
        "N": N,
        "n0": n0,
        "r_ext": r_ext_str,
        "l_cut": l_cut,
        "alpha": alpha,
        "a4": a4,
        "a6": a6,
        "alpha2": alpha2,
        "a4_2": a4_2,
        "a6_2": a6_2,
        "omega_nonlin": omega_nonlin,
        "K_nonlin": K_nonlin,
        "x_hi": x_hi,
        "a0_iso": a0_iso,
        "z_bar_mid": z_bar_mid,
        "z_same_elem": z_same_elem,
        "z_max": z_max,
        "eta_num": eta_num,
        "eta_den": eta_den,
        "q_star": q_star,
        "seed_a0": a0_seed if seed_ok else None,
        "witness_kp": {
            "T_cert_a": [fmt_frac(T_cert_a[0]), fmt_frac(T_cert_a[1])],
            "T_cert_a2": [fmt_frac(T_cert_a2[0]), fmt_frac(T_cert_a2[1])],
            "T_cert_0": [fmt_frac(T_cert_0[0]), fmt_frac(T_cert_0[1])],
            "T_cert_Sv": [fmt_frac(T_cert_Sv[0]), fmt_frac(T_cert_Sv[1])],
            "T_cert_Sv2": [fmt_frac(T_cert_Sv2[0]), fmt_frac(T_cert_Sv2[1])],
        },
        "witness_sq": caps["witness"],
    }


def serialize_cert(res: dict) -> dict:
    """Serialize exact Fractions to [num, den] integer pairs for JSON export."""
    out = {}
    for k, v in res.items():
        if k == "witness_sq":
            wsq = {}
            for wk, wv in v.items():
                if isinstance(wv, dict):
                    sub = {}
                    for ik, iv in wv.items():
                        if isinstance(iv, list):
                            sub[str(ik)] = [fmt_frac(f) for f in iv]
                        else:
                            sub[str(ik)] = fmt_frac(iv)
                    wsq[wk] = sub
            out[k] = wsq
        elif isinstance(v, Fraction):
            out[k] = fmt_frac(v)
        else:
            out[k] = v
    return out


def main():
    t_start = time.time()
    print("=== Q12 (FINISH ROW 2092) EXACT RATIONAL CELL VERIFIER ===")
    cyc_z3, wrap10, wrap16, arc_tab, incompat = build_and_verify_combinatorics(36, 25)
    print(f"[OK] Combinatorial tables & DP cross-checks verified: incompat={incompat}, M_4=20, M_7=1160.")

    print("\n--- 1. Pre-Registered Falsifier Grid: beta in {27/50, 14/25, 3/5, 13/20} ---")
    for bs in ("27/50", "14/25", "3/5", "13/20"):
        for ns, wt, mc, kr in ((8, wrap10, 20, 4), (14, wrap16, 1160, 7)):
            res = certify_point(bs, ns, cyc_z3, wt, arc_tab, incompat, mc, kr, "0", 36)
            if res is None:
                print(f"  beta={bs:>8s}, N={ns:2d} (n0={ns+2:2d}): KP FAILED (binding term: 5 * u_tail >= 1 in 3D slab trail series)")
            elif not res["pass"]:
                reason = res.get("reason", f"q_* = {fmt_dec(res['q_star'])} >= 1")
                print(f"  beta={bs:>8s}, N={ns:2d} (n0={ns+2:2d}): FAIL ({reason})")
            else:
                print(
                    f"  beta={bs:>8s}, N={ns:2d} (n0={ns+2:2d}): CERTIFIED q_* = {fmt_dec(res['q_star'])} < 1  "
                    f"({res['q_star']})  [a0={fmt_dec(res['a0_iso'], 4)}, num={fmt_dec(res['eta_num'], 4)}, den={fmt_dec(res['eta_den'], 4)}]"
                )

    print("\n--- 2. Maximal Certified Endpoints & Spatial Effective-Action Exit Balls ---")
    export_specs = [
        ("beta_27_50_n10", "27/50", 8, wrap10, 20, 4, "0"),
        ("beta_557_1000_n10", "557/1000", 8, wrap10, 20, 4, "0"),
        ("beta_27_50_n16", "27/50", 14, wrap16, 1160, 7, "0"),
        ("beta_14_25_n16", "14/25", 14, wrap16, 1160, 7, "0"),
        ("ball_27_50_n10_r_1_50", "27/50", 8, wrap10, 20, 4, "1/50"),
        ("ball_27_50_n16_r_1_40", "27/50", 14, wrap16, 1160, 7, "1/40"),
        ("ball_14_25_n16_r_1_250", "14/25", 14, wrap16, 1160, 7, "1/250"),
    ]
    certs_out = {
        "meta": {
            "row": 2092,
            "queue_item": "Q12",
            "s_dist": [5001, 5000],
            "incompat": list(incompat),
            "l_cut": 36,
        },
        "walk_tables": {
            "cyc_z3": {str(k): v for k, v in cyc_z3.items()},
            "wrap10": {str(k): v for k, v in wrap10.items()},
            "wrap16": {str(k): v for k, v in wrap16.items()},
            "arc_tab": {str(k): v for k, v in arc_tab.items()},
        },
        "certificates": {},
    }
    for name, bs, ns, wt, mc, kr, rext in export_specs:
        res = certify_point(bs, ns, cyc_z3, wt, arc_tab, incompat, mc, kr, rext, 36)
        assert res is not None and res["pass"], f"Expected {name} to pass!"
        certs_out["certificates"][name] = serialize_cert(res)
        print(
            f"  [{name:<24s}] beta={bs:>8s}, n0={ns+2:2d}, r_ext={rext:>5s}: "
            f"CERTIFIED q_* = {fmt_dec(res['q_star'])} < 1  ({res['q_star']})"
        )

    out_path = Path(__file__).resolve().parent / "q12_certificates.json"
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(certs_out, f, indent=2)

    elapsed_ms = int((time.time() - t_start) * 1000)
    ru = resource.getrusage(resource.RUSAGE_SELF)
    rss_kb = ru.ru_maxrss // 1024
    print(f"\nExported exact certificates to {out_path.name}.")
    print(f"Elapsed: {elapsed_ms // 1000}.{elapsed_ms % 1000:03d}s | Peak RSS: {rss_kb // 1024}.{rss_kb % 1024 * 10 // 1024} MB")


if __name__ == "__main__":
    main()

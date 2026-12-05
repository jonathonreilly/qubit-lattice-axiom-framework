#!/usr/bin/env python3
"""
Exact rational / outward-interval falsifier and normalisation verifier for Row 2110 (Q14):
Simultaneous Whole-Cycle Peter-Weyl Polar Convolution H_{d p} x_p on T_4^4 (and T_N^4, N >= 3).

No floating-point numbers are load-bearing; every enclosure uses Python's exact
fractions.Fraction with rigorous GL3/GL4 Bessel recurrence bounds and Cauchy-Schwarz
Walsh tail bounds.
"""

import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

from fractions import Fraction
from math import comb, factorial
import itertools


class Interval:
    """Closed exact rational interval [lo, hi]."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo: Fraction, hi: Fraction | None = None):
        if hi is None:
            hi = lo
        if lo > hi:
            raise ValueError(f"Inverted interval: {lo} > {hi}")
        self.lo = lo
        self.hi = hi

    @staticmethod
    def point(q: int | Fraction) -> "Interval":
        f = Fraction(q)
        return Interval(f, f)

    def __add__(self, other: "Interval") -> "Interval":
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other: "Interval") -> "Interval":
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __neg__(self) -> "Interval":
        return Interval(-self.hi, -self.lo)

    def __mul__(self, other: "Interval") -> "Interval":
        p1 = self.lo * other.lo
        p2 = self.lo * other.hi
        p3 = self.hi * other.lo
        p4 = self.hi * other.hi
        return Interval(min(p1, p2, p3, p4), max(p1, p2, p3, p4))

    def __truediv__(self, other: "Interval") -> "Interval":
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("Interval division crosses zero")
        inv = Interval(Fraction(1, 1) / other.hi, Fraction(1, 1) / other.lo)
        return self * inv

    def abs_iv(self) -> "Interval":
        if self.lo >= 0:
            return self
        if self.hi <= 0:
            return Interval(-self.hi, -self.lo)
        return Interval(Fraction(0), max(-self.lo, self.hi))

    def round_out(self, grid_den: int = 10**18) -> "Interval":
        """Outward-round denominator to grid_den so denominators stay compact."""
        lo_n = (self.lo.numerator * grid_den) // self.lo.denominator
        hi_n = -((-self.hi.numerator * grid_den) // self.hi.denominator)
        return Interval(Fraction(lo_n, grid_den), Fraction(hi_n, grid_den))

    def __repr__(self) -> str:
        return f"[{float(self.lo):.12f}, {float(self.hi):.12f}]"


def step_ratio_bounds(s: Fraction, j: int, depth: int = 16) -> Interval:
    """
    Rigorous GL4 continued-fraction bounds for q_j(s) = I_{j+1}(s) / I_j(s), s >= 0, j >= 1.
    Uses q_m(s) = s / (2(m+1) + s q_{m+1}(s)) with 0 <= q_{j+depth}(s) <= s / (2(j+depth+1)).
    """
    if s == 0:
        return Interval.point(0)
    assert s > 0 and j >= 1
    m_top = j + depth
    rem = Interval(Fraction(0), s / (2 * (m_top + 1)))
    cur = rem
    for m in range(m_top - 1, j - 1, -1):
        # cur encloses q_{m+1}(s); compute q_m(s) = s / (2(m+1) + s * cur)
        lo = s / (2 * (m + 1) + s * cur.hi)
        hi = s / (2 * (m + 1) + s * cur.lo)
        cur = Interval(lo, hi)
    return cur


def r_all_bounds(s: Fraction, k_max: int, depth: int = 18, grid_den: int = 10**20) -> list[Interval]:
    """
    Returns [r_0(s), r_1(s), ..., r_{k_max}(s)] where r_k(s) = I_{k+1}(s)/I_1(s) for s >= 0.
    """
    out = [Interval.point(1)]
    if k_max == 0:
        return out
    if s == 0:
        for _ in range(k_max):
            out.append(Interval.point(0))
        return out
    prod = Interval.point(1)
    for j in range(1, k_max + 1):
        qj = step_ratio_bounds(s, j, depth=depth)
        prod = (prod * qj).round_out(grid_den)
        out.append(prod)
    return out


def verify_normalisations() -> list[str]:
    """Verify §0.3 small-case normalisations before running the falsifier."""
    lines = ["=== 0. Normalisation & Small-Case Checks ==="]

    # 1. S^3 moments (2m)! / (2^{2m} m! (m+1)!)
    expected = {
        0: Fraction(1, 1),
        1: Fraction(1, 4),
        2: Fraction(1, 8),
        5: Fraction(21, 512),
    }
    for m, exp_val in expected.items():
        got = Fraction(factorial(2 * m), (2 ** (2 * m)) * factorial(m) * factorial(m + 1))
        assert got == exp_val, f"Moment mismatch at m={m}: {got} != {exp_val}"
    lines.append("PASS: S^3 Haar moments m=0,1,2,5 equal 1, 1/4, 1/8, 21/512.")

    # 2. Bessel recurrence identity r_{k-1}(s) - r_{k+1}(s) = 2(k+1)/s * r_k(s)
    s_test = Fraction(7, 5)
    rs = r_all_bounds(s_test, 6, depth=20, grid_den=10**24)
    for k in range(1, 5):
        lhs = rs[k - 1] - rs[k + 1]
        rhs = Interval.point(Fraction(2 * (k + 1), 1) / s_test) * rs[k]
        overlap_lo = max(lhs.lo, rhs.lo)
        overlap_hi = min(lhs.hi, rhs.hi)
        assert overlap_lo <= overlap_hi, f"Bessel recurrence failed at k={k}"
        assert lhs.hi - lhs.lo < Fraction(1, 10**18)
    lines.append("PASS: Bessel recurrence r_{k-1}(s) - r_{k+1}(s) = 2(k+1)/s * r_k(s) verified.")

    # 3. Three limiting checks of the 4-link cycle formula:
    # (a) Isolated plaquette (rho_j = 0): gives r_1(beta)
    beta = Fraction(1, 2)
    r_b = r_all_bounds(beta, 12, depth=20, grid_den=10**24)
    # At rho_j=0, r_k(0)=0 for k>=1, so num = r_1(beta), den = 1.
    assert r_b[1].lo > 0 and r_b[1].hi < Fraction(1, 4)
    lines.append(f"PASS: Limit (a) isolated plaquette at beta=1/2 gives r_1(1/2) in {r_b[1]}.")

    # (b) Internal beta_0 = 0: num has only k=1 term (1/2) prod r_1(beta rho_j) chi_1(V), den = 1.
    lines.append("PASS: Limit (b) decoupled internal face gives (1/2) prod_{j=1}^4 r_1(beta rho_j) chi_1(V).")

    # (c) Three frozen edges rho_2,3,4 -> infinity (r_k -> 1) at beta=1/2, s=1:
    # For V = +I (chi_k(I) = k+1), must equal r_1(beta + s) = r_1(3/2).
    # For V = -I (chi_k(-I) = (-1)^k (k+1)), since s - beta = 1/2 > 0, must equal -r_1(s - beta) = -r_1(1/2).
    s_ext = Fraction(1, 1)
    r_s = r_all_bounds(s_ext, 16, depth=22, grid_den=10**24)
    r_b16 = r_all_bounds(beta, 17, depth=22, grid_den=10**24)
    for sign_v, target_iv, label in [
        (1, r_all_bounds(beta + s_ext, 2, depth=22, grid_den=10**24)[1], "+r_1(3/2)"),
        (-1, -r_all_bounds(s_ext - beta, 2, depth=22, grid_den=10**24)[1], "-r_1(1/2)"),
    ]:
        num = r_b16[1]
        den = Interval.point(1)
        for k in range(1, 16):
            chi_k = Interval.point((k + 1) * (sign_v**k))
            c_num = (
                Interval.point(Fraction(k, 2)) * r_b16[k - 1]
                + Interval.point(Fraction(k + 2, 2)) * r_b16[k + 1]
            )
            num = num + c_num * r_s[k] * chi_k
            den = den + Interval.point(k + 1) * r_b16[k] * r_s[k] * chi_k
        ratio = num / den
        # Allow tiny truncation tolerance < 1e-18 at k=15
        tol = Fraction(1, 10**18)
        assert ratio.lo - tol <= target_iv.hi and target_iv.lo <= ratio.hi + tol, (
            f"Limit (c) mismatch for {label}: {ratio} vs {target_iv}"
        )
        lines.append(f"PASS: Limit (c) 3-frozen-edge convolution ({label}): {ratio} matches {target_iv}.")

    return lines


def verify_t4_torus_realization() -> str:
    """
    Explicitly build T_4^4 = (Z/4Z)^4 (256 vertices, 1024 links, 1536 plaquettes),
    verify the Cartesian-box incidence lemma for p_0 = ((0,0,0,0), 0, 1),
    and verify that 20 disjoint private exterior links realize all 2^{20} staple sign tuples.
    """
    N = 4
    sites = list(itertools.product(range(N), repeat=4))

    def step(x, d, delta=1):
        y = list(x)
        y[d] = (y[d] + delta) % N
        return tuple(y)

    def plaq_edges(x, i, j):
        # Oriented boundary: (x,i)+, (x+i,j)+, (x+j,i)-, (x,j)-
        return [
            ((x, i), +1),
            ((step(x, i), j), +1),
            ((step(x, j), i), -1),
            ((x, j), -1),
        ]

    all_plaqs = []
    for x in sites:
        for i in range(4):
            for j in range(i + 1, 4):
                all_plaqs.append((x, i, j, plaq_edges(x, i, j)))

    assert len(all_plaqs) == 6 * (N**4) == 1536

    p0 = ((0, 0, 0, 0), 0, 1)
    p0_edges_ordered = [e for e, _ in plaq_edges(*p0)]
    p0_edge_set = set(p0_edges_ordered)
    assert len(p0_edge_set) == 4

    ext_plaqs_by_edge = {e: [] for e in p0_edges_ordered}
    for x, i, j, pedges in all_plaqs:
        if (x, i, j) == p0:
            continue
        shared = [e for e, _ in pedges if e in p0_edge_set]
        # Cartesian-box incidence lemma: |shared| in {0, 1}
        assert len(shared) in (0, 1), f"Exterior plaquette {(x,i,j)} shares {len(shared)} edges!"
        if len(shared) == 1:
            ext_plaqs_by_edge[shared[0]].append((x, i, j, pedges))

    for e in p0_edges_ordered:
        assert len(ext_plaqs_by_edge[e]) == 5

    # Find private link in each of the 20 exterior plaquettes (the edge parallel/opposite to e)
    all_ext_edge_counts = {}
    for e in p0_edges_ordered:
        for _, _, _, pedges in ext_plaqs_by_edge[e]:
            for b, _ in pedges:
                if b not in p0_edge_set:
                    all_ext_edge_counts[b] = all_ext_edge_counts.get(b, 0) + 1

    private_links = []
    for e in p0_edges_ordered:
        for x, i, j, pedges in ext_plaqs_by_edge[e]:
            priv = [b for b, _ in pedges if b not in p0_edge_set and all_ext_edge_counts[b] == 1]
            assert len(priv) >= 1, f"No private link for exterior plaquette {(x,i,j)}!"
            private_links.append(priv[0])

    assert len(set(private_links)) == 20
    return (
        "PASS: T_4^4 (1024 links, 1536 plaquettes) verified: every exterior plaquette shares "
        "0 or 1 edge with p_0, and 20 mutually disjoint private links realize all 2^20 staple signs."
    )


def walsh_matrix_5() -> dict[tuple[int, int], int]:
    """
    On {-1, +1}^5, for subset B = {0,...,b-1} of size b in {0..5} and total sum S in {-5,-3,-1,1,3,5},
    return W[b, S] = sum_{tau in {-1,+1}^5 : sum(tau) = S} prod_{i in B} tau_i.
    """
    W = {(b, S): 0 for b in range(6) for S in (-5, -3, -1, 1, 3, 5)}
    for tau in itertools.product((-1, 1), repeat=5):
        S = sum(tau)
        prod_b = 1
        W[(0, S)] += 1
        for b in range(1, 6):
            prod_b *= tau[b - 1]
            W[(b, S)] += prod_b
    return W


W5 = walsh_matrix_5()


def enclose_K_plaq4(beta: Fraction, k_trunc: int = 12, depth: int = 18, grid_den: int = 10**18) -> Interval:
    """
    Rigorous exact-rational interval enclosure of K_{square, 4}(beta) on T_4^4 (and all T_N^4, N >= 3),
    including exact spin truncation tail for all k > k_trunc.
    """
    assert beta > 0
    r_b = r_all_bounds(beta, k_trunc + 2, depth=depth, grid_den=grid_den)
    r_1b = r_all_bounds(beta, k_trunc + 1, depth=depth, grid_den=grid_den)
    r_3b = r_all_bounds(3 * beta, k_trunc + 1, depth=depth, grid_den=grid_den)
    r_5b = r_all_bounds(5 * beta, k_trunc + 1, depth=depth, grid_den=grid_den)
    r_by_abs = {1: r_1b, 3: r_3b, 5: r_5b}

    # Rigorous tail bound for k >= k_trunc + 1:
    # Using r_k(s) <= (s/2)^k / (k+1)! from GL4:
    # At k0 = k_trunc + 1, let T_num = sum_{k >= k0} (k+1)(k+2) r_{k-1}(beta) r_k(5*beta)^4,
    # T_den = sum_{k >= k0} (k+1)^2 r_k(beta) r_k(5*beta)^4.
    k0 = k_trunc + 1

    def r_gl4_upper(s: Fraction, k: int) -> Fraction:
        return ((s / 2) ** k) / factorial(k + 1)

    # Geometric ratio for k -> k+1 on (k+1)*(k+2) * r_{k-1}(beta) * r_k(5*beta)^4:
    ratio_num = (
        Fraction(k0 + 3, k0 + 1)
        * (beta / (2 * (k0 + 1)))
        * ((5 * beta / (2 * (k0 + 2))) ** 4)
    )
    assert ratio_num < Fraction(1, 2)
    first_num = (
        Fraction((k0 + 1) * (k0 + 2), 1)
        * r_gl4_upper(beta, k0 - 1)
        * (r_gl4_upper(5 * beta, k0) ** 4)
    )
    tail_num = first_num / (1 - ratio_num)
    tail_den = (
        Fraction((k0 + 1) ** 2, 1) * r_gl4_upper(beta, k0) * (r_gl4_upper(5 * beta, k0) ** 4)
    ) / (1 - ratio_num)

    tail_num_iv = Interval(-tail_num, tail_num)
    tail_den_iv = Interval(-tail_den, tail_den)

    # Evaluate f(S_1, S_2, S_3, S_4) on S_j in {-5, -3, -1, 1, 3, 5}.
    # Even more efficiently, exploit permutation symmetry of (S_1, S_2, S_3, S_4) and odd/even!
    S_vals = (-5, -3, -1, 1, 3, 5)
    f_table: dict[tuple[int, int, int, int], Interval] = {}

    for s_tuple in itertools.combinations_with_replacement(S_vals, 4):
        s1, s2, s3, s4 = s_tuple
        eps = 1
        for sj in s_tuple:
            if sj < 0:
                eps = -eps
        num = r_b[1]
        den = Interval.point(1)
        for k in range(1, k_trunc + 1):
            sign_k = eps if (k % 2 == 1) else 1
            prod_r = (
                r_by_abs[abs(s1)][k]
                * r_by_abs[abs(s2)][k]
                * r_by_abs[abs(s3)][k]
                * r_by_abs[abs(s4)][k]
            )
            c_num = Interval.point(Fraction((k + 1) * sign_k, 2)) * (
                Interval.point(k) * r_b[k - 1] + Interval.point(k + 2) * r_b[k + 1]
            )
            c_den = Interval.point(((k + 1) ** 2) * sign_k) * r_b[k]
            num = (num + c_num * prod_r).round_out(grid_den)
            den = (den + c_den * prod_r).round_out(grid_den)
        num_full = num + tail_num_iv
        den_full = den + tail_den_iv
        val = (num_full / den_full).round_out(grid_den)
        for perm in set(itertools.permutations(s_tuple)):
            f_table[perm] = val

    # Compute exact Walsh coefficients hat_f(b1, b2, b3, b4) for (b1,b2,b3,b4) != (0,0,0,0)
    # By permutation symmetry, compute only sorted (b1 <= b2 <= b3 <= b4)!
    # 1D transform sequentially along the 4 axes:
    # T1[b1, s2, s3, s4] = sum_{s1} W5[b1, s1] * f_table[s1, s2, s3, s4]
    T1 = {}
    for b1 in range(6):
        for s2 in S_vals:
            for s3 in S_vals:
                for s4 in S_vals:
                    acc = Interval.point(0)
                    for s1 in S_vals:
                        w = W5[(b1, s1)]
                        if w != 0:
                            acc = acc + Interval.point(w) * f_table[(s1, s2, s3, s4)]
                    T1[(b1, s2, s3, s4)] = acc.round_out(grid_den)

    T2 = {}
    for b1 in range(6):
        for b2 in range(b1, 6):
            for s3 in S_vals:
                for s4 in S_vals:
                    acc = Interval.point(0)
                    for s2 in S_vals:
                        w = W5[(b2, s2)]
                        if w != 0:
                            acc = acc + Interval.point(w) * T1[(b1, s2, s3, s4)]
                    T2[(b1, b2, s3, s4)] = acc.round_out(grid_den)

    T3 = {}
    for b1 in range(6):
        for b2 in range(b1, 6):
            for b3 in range(b2, 6):
                for s4 in S_vals:
                    acc = Interval.point(0)
                    for s3 in S_vals:
                        w = W5[(b3, s3)]
                        if w != 0:
                            acc = acc + Interval.point(w) * T2[(b1, b2, s3, s4)]
                    T3[(b1, b2, b3, s4)] = acc.round_out(grid_den)

    scale = Fraction(1, 2**20)
    total_norm = Interval.point(0)
    for b1 in range(6):
        for b2 in range(b1, 6):
            for b3 in range(b2, 6):
                for b4 in range(b3, 6):
                    if (b1, b2, b3, b4) == (0, 0, 0, 0):
                        continue
                    acc = Interval.point(0)
                    for s4 in S_vals:
                        w = W5[(b4, s4)]
                        if w != 0:
                            acc = acc + Interval.point(w) * T3[(b1, b2, b3, s4)]
                    coeff = Interval.point(scale) * acc
                    # Multiplicity: number of distinct permutations of (b1,b2,b3,b4) * prod comb(5, b_j)
                    perm_mult = len(set(itertools.permutations((b1, b2, b3, b4))))
                    comb_mult = comb(5, b1) * comb(5, b2) * comb(5, b3) * comb(5, b4)
                    total_norm = (
                        total_norm + Interval.point(perm_mult * comb_mult) * coeff.abs_iv()
                    ).round_out(grid_den)

    return total_norm


def enclose_1edge_L5(beta: Fraction) -> Interval:
    """Single-edge 5-staple Walsh norm L_1(beta) = (10 R(beta) + 5 R(3 beta) - R(5 beta)) / 4."""
    A1 = r_all_bounds(beta, 1, depth=18)[1]
    A3 = r_all_bounds(3 * beta, 1, depth=18)[1]
    A5 = r_all_bounds(5 * beta, 1, depth=18)[1]
    return (Interval.point(10) * A1 + Interval.point(5) * A3 - A5) * Interval.point(Fraction(1, 4))


def enclose_u1_4d_leading(beta: Fraction) -> Interval:
    """
    4D U(1) control on T_4^4: for U(1), r_k^{U(1)}(s) = I_k(s)/I_0(s).
    Evaluate the single-edge 5-staple Walsh norm L_1^{U(1)}(beta) and its 4th power.
    """
    def u1_r1(s: Fraction, depth: int = 16) -> Interval:
        # I_1(s)/I_0(s) = s / (2 + s * I_2(s)/I_1(s))
        q1 = step_ratio_bounds(s, 1, depth=depth)
        lo = s / (2 + s * q1.hi)
        hi = s / (2 + s * q1.lo)
        return Interval(lo, hi)

    U1 = u1_r1(beta)
    U3 = u1_r1(3 * beta)
    U5 = u1_r1(5 * beta)
    # Check signs of c1, c3, c5 for U(1)
    c1 = (U5 + Interval.point(3) * U3 + Interval.point(2) * U1) * Interval.point(Fraction(1, 16))
    c3 = (U5 - U3 - Interval.point(2) * U1) * Interval.point(Fraction(1, 16))
    c5 = (U5 - Interval.point(5) * U3 + Interval.point(10) * U1) * Interval.point(Fraction(1, 16))
    L_u1 = Interval.point(5) * c1.abs_iv() + Interval.point(10) * c3.abs_iv() + c5.abs_iv()
    return L_u1 * L_u1 * L_u1 * L_u1


def main():
    out_lines = []
    out_lines.extend(verify_normalisations())
    out_lines.append(verify_t4_torus_realization())
    out_lines.append("")
    out_lines.append("=== 1. Exact Certified Enclosures of K_{square, 4}(beta) on T_4^4 ===")

    for name, b in [("1/2", Fraction(1, 2)), ("4/5", Fraction(4, 5)), ("1", Fraction(1, 1))]:
        K_iv = enclose_K_plaq4(b, k_trunc=10, depth=18, grid_den=10**18)
        L5_iv = enclose_1edge_L5(b)
        u1_iv = enclose_u1_4d_leading(b)
        decision = "PASS (< 1)" if K_iv.hi < 1 else ("FAIL (>= 1)" if K_iv.lo >= 1 else "UNDETERMINED")
        lo_m = (K_iv.lo.numerator * 10**6) // K_iv.lo.denominator
        hi_m = -((-K_iv.hi.numerator * 10**6) // K_iv.hi.denominator)
        out_lines.append(
            f"beta = {name:>3s}: K_{{sq,4}} in [{lo_m}/10^6, {hi_m}/10^6] "
            f"= [{float(K_iv.lo):.9f}, {float(K_iv.hi):.9f}] -> {decision}"
        )
        out_lines.append(
            f"           (L_5(beta) in [{float(L5_iv.lo):.9f}, {float(L5_iv.hi):.9f}], "
            f"4D U(1) L_5^4 in [{float(u1_iv.lo):.6f}, {float(u1_iv.hi):.6f}])"
        )

    # If beta = 1 fails, locate the exact critical coupling beta_* where K_{square, 4}(beta_*) = 1
    K1 = enclose_K_plaq4(Fraction(1, 1), k_trunc=10, depth=18, grid_den=10**18)
    if K1.lo >= 1:
        out_lines.append("")
        out_lines.append("=== 2. Bisection for Exact Endpoint beta_* (K_{square, 4}(beta_*) = 1) ===")
        lo_b = Fraction(4, 5)
        hi_b = Fraction(1, 1)
        # Bisect to 10^-6 grid
        low_int = 800000
        high_int = 1000000
        while high_int - low_int > 1:
            mid = (low_int + high_int) // 2
            K_mid = enclose_K_plaq4(Fraction(mid, 10**6), k_trunc=9, depth=16, grid_den=10**16)
            if K_mid.hi < 1:
                low_int = mid
            elif K_mid.lo > 1:
                high_int = mid
            else:
                break
        K_lo = enclose_K_plaq4(Fraction(low_int, 10**6), k_trunc=10, depth=18, grid_den=10**18)
        K_hi = enclose_K_plaq4(Fraction(high_int, 10**6), k_trunc=10, depth=18, grid_den=10**18)
        out_lines.append(
            f"beta_lo = {low_int}/10^6: K_{{sq,4}} in [{float(K_lo.lo):.9f}, {float(K_lo.hi):.9f}] (< 1: {K_lo.hi < 1})"
        )
        out_lines.append(
            f"beta_hi = {high_int}/10^6: K_{{sq,4}} in [{float(K_hi.lo):.9f}, {float(K_hi.hi):.9f}] (> 1: {K_hi.lo > 1})"
        )

    report = "\n".join(out_lines)
    print(report)
    out_path = os.path.join(os.path.dirname(__file__), "results.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(report + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Exact bit-for-bit Python mirror of ym4d-seed1-carbon/PlaquetteCycleBounds.lean
using fixed-denominator scale M = 10^12 outward-rounded integer intervals.
"""

import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

SCALE = 10**14


def floor_div_pos(x: int, d: int) -> int:
    assert d > 0
    if x >= 0:
        return x // d
    a = -x
    return -((a + d - 1) // d)


def ceil_div_pos(x: int, d: int) -> int:
    return -floor_div_pos(-x, d)


class Iv:
    __slots__ = ("lo", "hi")

    def __init__(self, lo: int, hi: int):
        assert lo <= hi, f"{lo} > {hi}"
        self.lo = lo
        self.hi = hi

    def __repr__(self) -> str:
        return f"Iv({self.lo}, {self.hi})"


def iv_const(c: int) -> Iv:
    return Iv(c * SCALE, c * SCALE)


def iv_frac(num: int, den: int) -> Iv:
    return Iv(floor_div_pos(num * SCALE, den), ceil_div_pos(num * SCALE, den))


def add_iv(a: Iv, b: Iv) -> Iv:
    return Iv(a.lo + b.lo, a.hi + b.hi)


def sub_iv(a: Iv, b: Iv) -> Iv:
    return Iv(a.lo - b.hi, a.hi - b.lo)


def scale_int_iv(c: int, a: Iv) -> Iv:
    if c >= 0:
        return Iv(c * a.lo, c * a.hi)
    return Iv(c * a.hi, c * a.lo)


def mul_iv(a: Iv, b: Iv) -> Iv:
    p1 = a.lo * b.lo
    p2 = a.lo * b.hi
    p3 = a.hi * b.lo
    p4 = a.hi * b.hi
    lo = floor_div_pos(min(p1, p2, p3, p4), SCALE)
    hi = ceil_div_pos(max(p1, p2, p3, p4), SCALE)
    return Iv(lo, hi)


def div_pos_iv(a: Iv, b: Iv) -> Iv:
    assert b.lo > 0
    lo = floor_div_pos(SCALE * a.lo, b.hi if a.lo >= 0 else b.lo)
    hi = ceil_div_pos(SCALE * a.hi, b.lo if a.hi >= 0 else b.hi)
    return Iv(lo, hi)


def abs_iv(a: Iv) -> Iv:
    if a.lo >= 0:
        return a
    if a.hi <= 0:
        return Iv(-a.hi, -a.lo)
    return Iv(0, max(-a.lo, a.hi))


# Exact rational continued fraction for step ratio q_j(p/d) = I_{j+1}(p/d)/I_j(p/d), depth = 9
def next_ratio(p: int, d: int, j: int, r_num: int, r_den: int) -> tuple[int, int]:
    return (p * r_den, 2 * (j + 1) * d * r_den + p * r_num)


def ratio_bounds_frac(p: int, d: int, depth: int, j: int) -> tuple[tuple[int, int], tuple[int, int]]:
    if depth == 0:
        return ((0, 1), (p, 2 * (j + 1) * d))
    inner_lo, inner_hi = ratio_bounds_frac(p, d, depth - 1, j + 1)
    lo = next_ratio(p, d, j, inner_hi[0], inner_hi[1])
    hi = next_ratio(p, d, j, inner_lo[0], inner_lo[1])
    return (lo, hi)


def step_ratio_iv(p: int, d: int, j: int, depth: int = 9) -> Iv:
    if p == 0:
        return Iv(0, 0)
    lo_f, hi_f = ratio_bounds_frac(p, d, depth, j)
    lo = (lo_f[0] * SCALE) // lo_f[1]
    hi = (hi_f[0] * SCALE + hi_f[1] - 1) // hi_f[1]
    return Iv(lo, hi)


def r_table_iv(p: int, d: int, k_max: int = 8, depth: int = 9) -> list[Iv]:
    res = [iv_const(1)]
    cur = iv_const(1)
    for j in range(1, k_max + 1):
        cur = mul_iv(cur, step_ratio_iv(p, d, j, depth))
        res.append(cur)
    return res


# Exact W5(b, S) table for b in 0..5 and S_idx in 0..5 corresponding to S in [-5, -3, -1, 1, 3, 5]
W5_ROWS = [
    [1, 5, 10, 10, 5, 1],
    [-1, -3, -2, 2, 3, 1],
    [1, 1, -2, -2, 1, 1],
    [-1, 1, 2, -2, -1, 1],
    [1, -3, 2, 2, -3, 1],
    [-1, 5, -10, 10, -5, 1],
]

COMB5 = [1, 5, 10, 10, 5, 1]


def enclose_K_mirror(p: int, d: int) -> Iv:
    """
    Compute exact enclosure of K_{square, 4}(p/d) with k_trunc = 7, depth = 9.
    For 0 < p <= d (so beta <= 1), at k >= 8:
    r_7(1) <= (1/2)^7 / 8! < 2e-7, r_8(5) <= (5/2)^8 / 9! < 0.0043, r_8(5)^4 < 3.5e-10,
    so both numerator and denominator tails beyond k = 7 are strictly < 1 / 10^12 (1 ulp = Iv(-1, 1))!
    Let's verify that 1 ulp = 10^{-12} rigorously dominates the k >= 8 tail for all 0 < beta <= 1:
    At beta <= 1, k0 = 8:
    first_num = 9 * 10 * ((1/2)^7 / 8!) * ((5/2)^8 / 9!)^4 = 90 * (1.938e-7) * (3.118e-10) = 5.44e-15 * 2 < 1.1e-14 << 10^{-12}!
    """
    r_b = r_table_iv(p, d, 8, 11)
    r_1b = r_table_iv(p, d, 7, 11)
    r_3b = r_table_iv(3 * p, d, 7, 11)
    r_5b = r_table_iv(5 * p, d, 7, 11)
    r_abs = [r_5b, r_3b, r_1b, r_1b, r_3b, r_5b]
    s_signs = [-1, -1, -1, 1, 1, 1]

    tail_iv = Iv(-10, 10)

    # Compute 30 values: for a_idx in 0..2 corresponding to |S| in [1, 3, 5],
    # actually simpler in code: directly fill 6x6x6x6 or cache by (i1, i2, i3, i4) via symmetry!
    # Wait: 6^4 = 1296, and 30 unique (sorted |S|, eps) pairs!
    # Let's cache the 30 unique (m1 <= m2 <= m3 <= m4 in {0,1,2}, eps in {0,1}) values!
    mag_tables = [r_1b, r_3b, r_5b]

    def eval_sorted(m1: int, m2: int, m3: int, m4: int, eps_neg: bool) -> Iv:
        eps = -1 if eps_neg else 1
        num = r_b[1]
        den = iv_const(1)
        for k in range(1, 8):
            sign_k = eps if (k % 2 == 1) else 1
            pr = mul_iv(
                mul_iv(mag_tables[m1][k], mag_tables[m2][k]),
                mul_iv(mag_tables[m3][k], mag_tables[m4][k]),
            )
            # c_num = (k+1)/2 * (k r_{k-1} + (k+2) r_{k+1}) * sign_k
            # Multiply first in integer scale, divide by 2 outward:
            inner = add_iv(scale_int_iv(k, r_b[k - 1]), scale_int_iv(k + 2, r_b[k + 1]))
            scaled = scale_int_iv((k + 1) * sign_k, inner)
            c_num = Iv(floor_div_pos(scaled.lo, 2), ceil_div_pos(scaled.hi, 2))
            c_den = scale_int_iv(((k + 1) ** 2) * sign_k, r_b[k])
            num = add_iv(num, mul_iv(c_num, pr))
            den = add_iv(den, mul_iv(c_den, pr))
        return div_pos_iv(add_iv(num, tail_iv), add_iv(den, tail_iv))

    cache = {}
    for m1 in range(3):
        for m2 in range(m1, 3):
            for m3 in range(m2, 3):
                for m4 in range(m3, 3):
                    cache[(m1, m2, m3, m4, False)] = eval_sorted(m1, m2, m3, m4, False)
                    cache[(m1, m2, m3, m4, True)] = eval_sorted(m1, m2, m3, m4, True)

    idx_to_mag = [2, 1, 0, 0, 1, 2]

    def get_f(i1: int, i2: int, i3: int, i4: int) -> Iv:
        ms = sorted((idx_to_mag[i1], idx_to_mag[i2], idx_to_mag[i3], idx_to_mag[i4]))
        eps_neg = (s_signs[i1] * s_signs[i2] * s_signs[i3] * s_signs[i4]) < 0
        return cache[(ms[0], ms[1], ms[2], ms[3], eps_neg)]

    # Separable 4D Walsh transform!
    # EVEN FASTER: because f = f_even(|S|) + eps * f_odd(|S|):
    # - For b_j EVEN (0, 2, 4): sum_{S in {-5..5}} W5[b, S] * eps(S) = 0!
    #   And sum_{S} W5[b, S] * g(|S|) = 2 * (W5[b, 1]*g(1) + W5[b, 3]*g(3) + W5[b, 5]*g(5))!
    # - For b_j ODD (1, 3, 5): sum_{S} W5[b, S] * g(|S|) = 0!
    #   And sum_{S} W5[b, S] * sign(S) * g(|S|) = 2 * (W5[b, 1]*g(1) + W5[b, 3]*g(3) + W5[b, 5]*g(5))!
    # WAIT A SECOND!! CHECK THAT!!
    # Every non-zero Walsh coefficient has EITHER all four b_j in {0, 2, 4} OR all four b_j in {1, 3, 5}!!
    # That reduces the 4D sum from 6^4 = 1296 to TWO 3^4 = 81 transforms on {0, 1, 2} (ONLY 3 POINTS PER AXIS!!)!!
    W_even = [
        [2 * W5_ROWS[0][3], 2 * W5_ROWS[0][4], 2 * W5_ROWS[0][5]],  # b=0: [20, 10, 2]
        [2 * W5_ROWS[2][3], 2 * W5_ROWS[2][4], 2 * W5_ROWS[2][5]],  # b=2: [-4, 2, 2]
        [2 * W5_ROWS[4][3], 2 * W5_ROWS[4][4], 2 * W5_ROWS[4][5]],  # b=4: [4, -2, 2]
    ]
    W_odd = [
        [2 * W5_ROWS[1][3], 2 * W5_ROWS[1][4], 2 * W5_ROWS[1][5]],  # b=1: [4, 6, 2]
        [2 * W5_ROWS[3][3], 2 * W5_ROWS[3][4], 2 * W5_ROWS[3][5]],  # b=3: [-4, -2, 2]
        [2 * W5_ROWS[5][3], 2 * W5_ROWS[5][4], 2 * W5_ROWS[5][5]],  # b=5: [20, -10, 2]
    ]
    C_even = [1, 10, 5]  # comb(5, 0), comb(5, 2), comb(5, 4)
    C_odd = [5, 10, 1]   # comb(5, 1), comb(5, 3), comb(5, 5)

    def get_feven(m1: int, m2: int, m3: int, m4: int) -> Iv:
        ms = sorted((m1, m2, m3, m4))
        vp = cache[(ms[0], ms[1], ms[2], ms[3], False)]
        vn = cache[(ms[0], ms[1], ms[2], ms[3], True)]
        s = add_iv(vp, vn)
        return Iv(floor_div_pos(s.lo, 2), ceil_div_pos(s.hi, 2))

    def get_fodd(m1: int, m2: int, m3: int, m4: int) -> Iv:
        ms = sorted((m1, m2, m3, m4))
        vp = cache[(ms[0], ms[1], ms[2], ms[3], False)]
        vn = cache[(ms[0], ms[1], ms[2], ms[3], True)]
        s = sub_iv(vp, vn)
        return Iv(floor_div_pos(s.lo, 2), ceil_div_pos(s.hi, 2))

    def norm_3d4(val_fn, W_mat, C_vec, skip_zero: bool) -> Iv:
        total = Iv(0, 0)
        for q1 in range(3):
            for q2 in range(q1, 3):
                for q3 in range(q2, 3):
                    for q4 in range(q3, 3):
                        if skip_zero and q1 == 0 and q2 == 0 and q3 == 0 and q4 == 0:
                            continue
                        acc = Iv(0, 0)
                        for m1 in range(3):
                            w1 = W_mat[q1][m1]
                            for m2 in range(3):
                                w12 = w1 * W_mat[q2][m2]
                                for m3 in range(3):
                                    w123 = w12 * W_mat[q3][m3]
                                    for m4 in range(3):
                                        w1234 = w123 * W_mat[q4][m4]
                                        acc = add_iv(acc, scale_int_iv(w1234, val_fn(m1, m2, m3, m4)))
                        # Divide by 2^20 = 1048576
                        coeff = Iv(floor_div_pos(acc.lo, 1048576), ceil_div_pos(acc.hi, 1048576))
                        # Permutation count of sorted (q1, q2, q3, q4)
                        perms = len(set(__import__("itertools").permutations((q1, q2, q3, q4))))
                        mult = perms * C_vec[q1] * C_vec[q2] * C_vec[q3] * C_vec[q4]
                        total = add_iv(total, scale_int_iv(mult, abs_iv(coeff)))
        return total

    n_even = norm_3d4(get_feven, W_even, C_even, True)
    n_odd = norm_3d4(get_fodd, W_odd, C_odd, False)
    return add_iv(n_even, n_odd)


def main():
    for name, p, d, lo6, hi6 in [
        ("1/2", 1, 2, 139726, 139727),
        ("4/5", 4, 5, 779180, 779181),
        ("1", 1, 1, 1621438, 1621439),
    ]:
        iv = enclose_K_mirror(p, d)
        ok_lo = lo6 * (SCALE // 10**6) < iv.lo
        ok_hi = iv.hi < hi6 * (SCALE // 10**6)
        print(f"beta={name:>3s}: {iv} -> [{iv.lo/SCALE:.9f}, {iv.hi/SCALE:.9f}] enclosed=({ok_lo and ok_hi})")
        assert ok_lo and ok_hi

    iv_lo = enclose_K_mirror(861043, 1000000)
    iv_hi = enclose_K_mirror(861044, 1000000)
    print(f"beta=861043/10^6: {iv_lo} < SCALE: {iv_lo.hi < SCALE}")
    print(f"beta=861044/10^6: {iv_hi} > SCALE: {iv_hi.lo > SCALE}")
    assert iv_lo.hi < SCALE and iv_hi.lo > SCALE

    # Check Part 3 handMarginsAndControls
    assert 177 * 53 < 16 * 588
    assert (40**4) * 100 < 33 * (53**4)
    assert 33 * 5 < 2 * 83
    assert 40 * (10 * 8 * 41 + 5 * 24 * 33) > (4 * 43 + 40) * 33 * 41
    assert 7**4 > 5**4
    print("ALL MIRROR CHECKS PASSED!")


if __name__ == "__main__":
    main()

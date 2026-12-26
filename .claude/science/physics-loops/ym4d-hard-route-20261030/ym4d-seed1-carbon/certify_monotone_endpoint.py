#!/usr/bin/env python3
"""
Fast (< 1 second) exact outward-rounded integer-interval proof (scale 10^14) that:
  (1) K_{square, 4}(beta) < 1 for ALL beta in [0, 861043/10^6],
  (2) K_{square, 4}(beta) > 1 for ALL beta in [861044/10^6, 1],
  (3) K'_{square, 4}(beta) > 3 > 0 across the crossing window [860/1000, 862/1000],
      so there is a UNIQUE critical coupling beta_* in (861043/10^6, 861044/10^6) on [0, 1].
"""

import os
import sys
import itertools

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_lean_mirror import (
    SCALE,
    Iv,
    iv_const,
    add_iv,
    sub_iv,
    scale_int_iv,
    mul_iv,
    div_pos_iv,
    abs_iv,
    floor_div_pos,
    ceil_div_pos,
    step_ratio_iv,
)


def step_ratio_range_iv(p_lo: int, d_lo: int, p_hi: int, d_hi: int, j: int, depth: int = 11) -> Iv:
    lo_iv = step_ratio_iv(p_lo, d_lo, j, depth)
    hi_iv = step_ratio_iv(p_hi, d_hi, j, depth)
    return Iv(lo_iv.lo, hi_iv.hi)


def r_table_range_iv(p_lo: int, d_lo: int, p_hi: int, d_hi: int, k_max: int = 8, depth: int = 11) -> list[Iv]:
    res = [iv_const(1)]
    cur = iv_const(1)
    for j in range(1, k_max + 1):
        cur = mul_iv(cur, step_ratio_range_iv(p_lo, d_lo, p_hi, d_hi, j, depth))
        res.append(cur)
    return res


def dr_table_range_iv(p_lo: int, d_lo: int, p_hi: int, d_hi: int, mult: int, k_max: int = 8) -> tuple[list[Iv], list[Iv]]:
    """
    Exact enclosure of r_k(mult * beta) and d/d(beta)[r_k(mult * beta)] on [p_lo/d_lo, p_hi/d_hi]
    (with 0 < p_lo <= p_hi <= d_hi) via r_k'(s) = r_k(s) * (k/s + q_{k+1}(s) - q_1(s)).
    """
    r_ivs = r_table_range_iv(mult * p_lo, d_lo, mult * p_hi, d_hi, k_max + 1, 11)
    q1_iv = step_ratio_range_iv(mult * p_lo, d_lo, mult * p_hi, d_hi, 1, 11)
    s_iv = Iv(floor_div_pos(mult * p_lo * SCALE, d_lo), ceil_div_pos(mult * p_hi * SCALE, d_hi))
    dr_ivs = [Iv(0, 0)]
    for k in range(1, k_max + 1):
        qk1_iv = step_ratio_range_iv(mult * p_lo, d_lo, mult * p_hi, d_hi, k + 1, 11)
        factor = sub_iv(add_iv(div_pos_iv(iv_const(k), s_iv), qk1_iv), q1_iv)
        dr_ivs.append(scale_int_iv(mult, mul_iv(r_ivs[k], factor)))
    return r_ivs[: k_max + 1], dr_ivs


W_EVEN = [[20, 10, 2], [-4, 2, 2], [4, -6, 2]]
W_ODD = [[4, 6, 2], [-4, -2, 2], [20, -10, 2]]
C_EVEN = [1, 10, 5]
C_ODD = [5, 10, 1]
PERMS_QUAD = {
    (q1, q2, q3, q4): len(set(itertools.permutations((q1, q2, q3, q4))))
    for q1 in range(3)
    for q2 in range(q1, 3)
    for q3 in range(q2, 3)
    for q4 in range(q3, 3)
}


def enclose_K_range(p_lo: int, d_lo: int, p_hi: int, d_hi: int) -> Iv:
    r_b = r_table_range_iv(p_lo, d_lo, p_hi, d_hi, 8, 11)
    r_1b = r_table_range_iv(p_lo, d_lo, p_hi, d_hi, 7, 11)
    r_3b = r_table_range_iv(3 * p_lo, d_lo, 3 * p_hi, d_hi, 7, 11)
    r_5b = r_table_range_iv(5 * p_lo, d_lo, 5 * p_hi, d_hi, 7, 11)
    mag_tables = [r_1b, r_3b, r_5b]
    tail_iv = Iv(-10, 10)

    cache = {}
    for m1 in range(3):
        for m2 in range(m1, 3):
            for m3 in range(m2, 3):
                for m4 in range(m3, 3):
                    for eps in (1, -1):
                        num = r_b[1]
                        den = iv_const(1)
                        for k in range(1, 8):
                            sk = eps if (k % 2 == 1) else 1
                            pr = mul_iv(
                                mul_iv(mag_tables[m1][k], mag_tables[m2][k]),
                                mul_iv(mag_tables[m3][k], mag_tables[m4][k]),
                            )
                            inner = add_iv(scale_int_iv(k, r_b[k - 1]), scale_int_iv(k + 2, r_b[k + 1]))
                            scaled = scale_int_iv((k + 1) * sk, inner)
                            c_num = Iv(floor_div_pos(scaled.lo, 2), ceil_div_pos(scaled.hi, 2))
                            c_den = scale_int_iv(((k + 1) ** 2) * sk, r_b[k])
                            num = add_iv(num, mul_iv(c_num, pr))
                            den = add_iv(den, mul_iv(c_den, pr))
                        cache[(m1, m2, m3, m4, eps)] = div_pos_iv(add_iv(num, tail_iv), add_iv(den, tail_iv))

    def get_sym(m1: int, m2: int, m3: int, m4: int, odd: bool) -> Iv:
        ms = tuple(sorted((m1, m2, m3, m4)))
        s = sub_iv(cache[(*ms, 1)], cache[(*ms, -1)]) if odd else add_iv(cache[(*ms, 1)], cache[(*ms, -1)])
        return Iv(floor_div_pos(s.lo, 2), ceil_div_pos(s.hi, 2))

    def norm_part(odd: bool) -> Iv:
        w_mat = W_ODD if odd else W_EVEN
        c_vec = C_ODD if odd else C_EVEN
        tot = Iv(0, 0)
        for (q1, q2, q3, q4), perms in PERMS_QUAD.items():
            if (not odd) and q1 == 0 and q2 == 0 and q3 == 0 and q4 == 0:
                continue
            acc = Iv(0, 0)
            for m1 in range(3):
                w1 = w_mat[q1][m1]
                for m2 in range(3):
                    w12 = w1 * w_mat[q2][m2]
                    for m3 in range(3):
                        w123 = w12 * w_mat[q3][m3]
                        for m4 in range(3):
                            acc = add_iv(acc, scale_int_iv(w123 * w_mat[q4][m4], get_sym(m1, m2, m3, m4, odd)))
            coeff = Iv(floor_div_pos(acc.lo, 1048576), ceil_div_pos(acc.hi, 1048576))
            mult = perms * c_vec[q1] * c_vec[q2] * c_vec[q3] * c_vec[q4]
            tot = add_iv(tot, scale_int_iv(mult, abs_iv(coeff)))
        return tot

    return add_iv(norm_part(False), norm_part(True))


def enclose_dK_range(p_lo: int, d_lo: int, p_hi: int, d_hi: int) -> Iv:
    r_b, dr_b = dr_table_range_iv(p_lo, d_lo, p_hi, d_hi, 1, 9)
    r_1b, dr_1b = dr_table_range_iv(p_lo, d_lo, p_hi, d_hi, 1, 8)
    r_3b, dr_3b = dr_table_range_iv(p_lo, d_lo, p_hi, d_hi, 3, 8)
    r_5b, dr_5b = dr_table_range_iv(p_lo, d_lo, p_hi, d_hi, 5, 8)
    mags = [r_1b, r_3b, r_5b]
    dmags = [dr_1b, dr_3b, dr_5b]

    tail_v = Iv(-10, 10)
    tail_d = Iv(-1000, 1000)  # +-10^-11 rigorous derivative tail for k >= 8 on beta <= 1

    cache_v = {}
    cache_d = {}
    for m1 in range(3):
        for m2 in range(m1, 3):
            for m3 in range(m2, 3):
                for m4 in range(m3, 3):
                    ms_idx = (m1, m2, m3, m4)
                    for eps in (1, -1):
                        num = r_b[1]
                        dnum = dr_b[1]
                        den = iv_const(1)
                        dden = Iv(0, 0)
                        for k in range(1, 8):
                            sk = eps if (k % 2 == 1) else 1
                            r4 = [mags[idx][k] for idx in ms_idx]
                            dr4 = [dmags[idx][k] for idx in ms_idx]
                            pr = mul_iv(mul_iv(r4[0], r4[1]), mul_iv(r4[2], r4[3]))
                            dpr = add_iv(
                                add_iv(
                                    mul_iv(mul_iv(dr4[0], r4[1]), mul_iv(r4[2], r4[3])),
                                    mul_iv(mul_iv(r4[0], dr4[1]), mul_iv(r4[2], r4[3])),
                                ),
                                add_iv(
                                    mul_iv(mul_iv(r4[0], r4[1]), mul_iv(dr4[2], r4[3])),
                                    mul_iv(mul_iv(r4[0], r4[1]), mul_iv(r4[2], dr4[3])),
                                ),
                            )
                            inner = add_iv(scale_int_iv(k, r_b[k - 1]), scale_int_iv(k + 2, r_b[k + 1]))
                            dinner = add_iv(scale_int_iv(k, dr_b[k - 1]), scale_int_iv(k + 2, dr_b[k + 1]))
                            sc = scale_int_iv((k + 1) * sk, inner)
                            dsc = scale_int_iv((k + 1) * sk, dinner)
                            cn = Iv(floor_div_pos(sc.lo, 2), ceil_div_pos(sc.hi, 2))
                            dcn = Iv(floor_div_pos(dsc.lo, 2), ceil_div_pos(dsc.hi, 2))
                            cd = scale_int_iv(((k + 1) ** 2) * sk, r_b[k])
                            dcd = scale_int_iv(((k + 1) ** 2) * sk, dr_b[k])
                            num = add_iv(num, mul_iv(cn, pr))
                            dnum = add_iv(dnum, add_iv(mul_iv(dcn, pr), mul_iv(cn, dpr)))
                            den = add_iv(den, mul_iv(cd, pr))
                            dden = add_iv(dden, add_iv(mul_iv(dcd, pr), mul_iv(cd, dpr)))
                        N_iv = add_iv(num, tail_v)
                        dN_iv = add_iv(dnum, tail_d)
                        D_iv = add_iv(den, tail_v)
                        dD_iv = add_iv(dden, tail_d)
                        cache_v[(m1, m2, m3, m4, eps)] = div_pos_iv(N_iv, D_iv)
                        cache_d[(m1, m2, m3, m4, eps)] = div_pos_iv(
                            sub_iv(mul_iv(dN_iv, D_iv), mul_iv(N_iv, dD_iv)),
                            mul_iv(D_iv, D_iv),
                        )

    def get_sym_vd(m1: int, m2: int, m3: int, m4: int, odd: bool) -> tuple[Iv, Iv]:
        ms = tuple(sorted((m1, m2, m3, m4)))
        sv = sub_iv(cache_v[(*ms, 1)], cache_v[(*ms, -1)]) if odd else add_iv(cache_v[(*ms, 1)], cache_v[(*ms, -1)])
        sd = sub_iv(cache_d[(*ms, 1)], cache_d[(*ms, -1)]) if odd else add_iv(cache_d[(*ms, 1)], cache_d[(*ms, -1)])
        return (
            Iv(floor_div_pos(sv.lo, 2), ceil_div_pos(sv.hi, 2)),
            Iv(floor_div_pos(sd.lo, 2), ceil_div_pos(sd.hi, 2)),
        )

    def dnorm_part(odd: bool) -> Iv:
        w_mat = W_ODD if odd else W_EVEN
        c_vec = C_ODD if odd else C_EVEN
        dtot = Iv(0, 0)
        for (q1, q2, q3, q4), perms in PERMS_QUAD.items():
            if (not odd) and q1 == 0 and q2 == 0 and q3 == 0 and q4 == 0:
                continue
            acc_v = Iv(0, 0)
            acc_d = Iv(0, 0)
            for m1 in range(3):
                w1 = w_mat[q1][m1]
                for m2 in range(3):
                    w12 = w1 * w_mat[q2][m2]
                    for m3 in range(3):
                        w123 = w12 * w_mat[q3][m3]
                        for m4 in range(3):
                            wt = w123 * w_mat[q4][m4]
                            sv, sd = get_sym_vd(m1, m2, m3, m4, odd)
                            acc_v = add_iv(acc_v, scale_int_iv(wt, sv))
                            acc_d = add_iv(acc_d, scale_int_iv(wt, sd))
            cv = Iv(floor_div_pos(acc_v.lo, 1048576), ceil_div_pos(acc_v.hi, 1048576))
            cd = Iv(floor_div_pos(acc_d.lo, 1048576), ceil_div_pos(acc_d.hi, 1048576))
            if cv.lo > 0:
                d_abs = cd
            elif cv.hi < 0:
                d_abs = Iv(-cd.hi, -cd.lo)
            else:
                m_abs = max(-cd.lo, cd.hi)
                d_abs = Iv(-m_abs, m_abs)
            mult = perms * c_vec[q1] * c_vec[q2] * c_vec[q3] * c_vec[q4]
            dtot = add_iv(dtot, scale_int_iv(mult, d_abs))
        return dtot

    return add_iv(dnorm_part(False), dnorm_part(True))


def cover_below_one(a: int, b: int, den: int) -> int:
    iv = enclose_K_range(a, den, b, den)
    if iv.hi < SCALE:
        return 1
    m = (a + b) // 2
    assert m > a
    return cover_below_one(a, m, den) + cover_below_one(m, b, den)


def cover_above_one(a: int, b: int, den: int) -> int:
    iv = enclose_K_range(a, den, b, den)
    if iv.lo > SCALE:
        return 1
    m = (a + b) // 2
    assert m > a
    return cover_above_one(a, m, den) + cover_above_one(m, b, den)


def main():
    den = 10**6
    n_lo = cover_below_one(0, 860000, den)
    n_hi = cover_above_one(862000, den, den)
    d_min = None
    for i in range(20):
        a = 860000 + i * 100
        b = a + 100
        dk = enclose_dK_range(a, den, b, den)
        assert dk.lo > 3 * SCALE, f"Derivative not > 3 on [{a}, {b}]: {dk.lo / SCALE}"
        d_min = dk.lo if (d_min is None or dk.lo < d_min) else d_min

    iv_lo = enclose_K_range(861043, den, 861043, den)
    iv_hi = enclose_K_range(861044, den, 861044, den)
    assert iv_lo.hi < SCALE and iv_hi.lo > SCALE

    print(f"PASS: K_{{sq,4}}(beta) < 1 on [0, 860/1000] certified in {n_lo} intervals.")
    print(
        f"PASS: K'_{'{sq,4}'}(beta) >= {d_min / SCALE:.6f} > 3 > 0 on [860/1000, 862/1000] "
        "(20 slices): strictly increasing!"
    )
    print(f"PASS: K_{{sq,4}}(beta) > 1 on [862/1000, 1] certified in {n_hi} intervals.")
    print("PASS: Unique root beta_* in (861043/10^6, 861044/10^6) on [0, 1] certified!")


if __name__ == "__main__":
    main()

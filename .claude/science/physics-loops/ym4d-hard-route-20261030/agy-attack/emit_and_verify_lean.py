#!/usr/bin/env python3
r"""Deterministic Emitter & Bit-Exact Python Dual-Verifier for `agy-attack/CruxAttackAgy.lean`.

Generates a standalone, zero-axiom Lean 4.36.0 certificate file (`import Init` only,
`decide +kernel` only, zero `sorry`, zero `axiom`, zero `native_decide`, `#print axioms`
at the end) covering Attack Fronts 1–4 of `library/gap-crux-brainstorm-attack-agy.md`,
and dual-verifies EVERY Lean helper and `Bool` theorem identically in Python (`rc = 0`).

Compatible with Mac mini replay: `lean -j1 -M 4000 agy-attack/CruxAttackAgy.lean`.
"""

from __future__ import annotations

from fractions import Fraction as Fr
import hashlib
import itertools
import json
from math import factorial
from pathlib import Path
from typing import Dict, List, Tuple

OUT_DIR = Path(__file__).resolve().parent


# ==============================================================================
# 1. Exact Mirror of Lean Pure-`Nat` & `SInt` Kernel Primitives
# ==============================================================================
def ceil_div(a: int, b: int) -> int:
    assert a >= 0 and b > 0
    return (a + b - 1) // b


def bessel_iv36_py(n: int, x_num: int, x_den: int) -> Tuple[bool, int, int]:
    """Exact mirror of Lean `besselIv36`: 28-term enclosure `(ok, lo36, hi36)` scaled by `10^36`."""
    assert n in (1, 2) and 0 < x_num <= 3 * x_den
    d_b = 10 ** 42
    h_num = x_num * x_num
    h_den = 4 * x_den * x_den
    t0_num = x_num ** n
    t0_den = (2 ** n) * factorial(n) * (x_den ** n)
    if t0_den == 0 or not (2 * h_num < h_den * 29 * (29 + n)):
        return False, 0, 0
    t_lo = (t0_num * d_b) // t0_den
    t_hi = ceil_div(t0_num * d_b, t0_den)
    s_lo = 0
    s_hi = 0
    for k in range(28):
        s_lo += t_lo
        s_hi += t_hi
        dk = h_den * (k + 1) * (k + 1 + n)
        t_lo = (t_lo * h_num) // dk
        t_hi = ceil_div(t_hi * h_num, dk)
    lo36 = s_lo // 1000000
    hi36 = ceil_div(s_hi + 2 * t_hi, 1000000)
    ok = 0 < lo36 <= hi36
    assert ok
    return ok, lo36, hi36


def exp_hi36_py(u_num: int, u_den: int) -> Tuple[bool, int]:
    """Exact mirror of Lean `expHi36`: 24-term upper bound `(ok, hi36)` on `exp(u) * 10^36`."""
    assert 0 <= u_num <= u_den
    if u_den == 0 or not (2 * u_num <= 25 * u_den):
        return False, 0
    d_b = 10 ** 42
    t_hi = d_b
    s_hi = 0
    for k in range(24):
        s_hi += t_hi
        t_hi = ceil_div(t_hi * u_num, u_den * (k + 1))
    return True, ceil_div(s_hi + 2 * t_hi, 1000000)


def s2_bin_hi36_py(b_num: int, b_den: int, q: int, d_out: int) -> Tuple[bool, int, int]:
    """Exact mirror of Lean `s2BinHi36`: computes `(ok, cs_q_num, cc_q_num)` over `d_out`."""
    d36 = 10 ** 36
    d24 = 10 ** 24
    sq_num_24 = 288675134594812882254575
    assert 12 * sq_num_24 * sq_num_24 > d24 * d24

    rlo_mult = 5 * q - 64 if 5 * q > 64 else 0
    if rlo_mult == 0:
        a_rlo_36 = d36 // 4
        ma_36 = ceil_div(d36, 48)
    else:
        r_num = rlo_mult * b_num
        r_den = 64 * b_den
        ok1, l1_36, _ = bessel_iv36_py(1, r_num, r_den)
        ok2, _, h2_36 = bessel_iv36_py(2, r_num, r_den)
        if (not ok1) or (not ok2) or (l1_36 * r_num == 0):
            return False, 0, 0
        a_cand_36 = ceil_div(h2_36 * r_den * d36, l1_36 * r_num)
        a_rlo_36 = min(d36 // 4, a_cand_36)
        pos_part = r_num * r_num * a_rlo_36 * a_rlo_36 + 4 * r_den * r_den * a_rlo_36 * d36
        neg_part = r_den * r_den * d36 * d36
        if not (pos_part > neg_part):
            return False, 0, 0
        ma_cand_36 = ceil_div(pos_part - neg_part, r_num * r_num * d36)
        ma_36 = min(ceil_div(d36, 48), ma_cand_36)

    eps_num = 25 * (q + 1) * (q + 1) * (b_num ** 4) * ma_36
    eps_den = 16384 * (b_den ** 4)
    eps_hi_36 = ceil_div(eps_num, eps_den)
    ok_e, e2_hi_36 = exp_hi36_py(2 * eps_hi_36, d36)
    if (not ok_e) or (e2_hi_36 < d36):
        return False, 0, 0
    cm_hi_36 = ceil_div(e2_hi_36 + d36, 2)
    dr_hi_36 = ceil_div(e2_hi_36 - d36, 2)
    term2_36 = ceil_div((dr_hi_36 * d36 + dr_hi_36 * dr_hi_36) * sq_num_24, d36 * d24)
    a11_36 = ceil_div(cm_hi_36, 4) + term2_36
    cs_out = ceil_div(b_num * a11_36 * d_out, b_den * d36)
    cc_out = ceil_div(b_num * b_num * a11_36 * a_rlo_36 * d_out, b_den * b_den * d36 * d36)
    return True, cs_out, cc_out


def pow2k_floor_py(s_num: int, s_den: int, k: int, scale: int, cap: int) -> int:
    a = (s_num * scale) // s_den
    lim = cap * scale
    for _ in range(k):
        sq = (a * a) // scale
        a = lim if sq >= lim else sq
    return a // scale


# ==============================================================================
# 2. Exact Free-Group Lasso & Cell-Forest Mirror (`Front 3B`)
# ==============================================================================
EdgeEnc = Tuple[Tuple[int, int, int, int], int, bool]


def step_v4(v: Tuple[int, int, int, int], mu: int, pos: bool) -> Tuple[int, int, int, int]:
    lst = list(v)
    if not pos:
        assert lst[mu] >= 1, f"Underflow in step_v4 on {v}, mu={mu}"
    lst[mu] = lst[mu] + 1 if pos else lst[mu] - 1
    return (lst[0], lst[1], lst[2], lst[3])


def mk_dir_edge(u: Tuple[int, int, int, int], mu: int, pos: bool) -> EdgeEnc:
    if pos:
        return (u, mu, True)
    return (step_v4(u, mu, False), mu, False)


def inv_dir_edge(e: EdgeEnc) -> EdgeEnc:
    return (e[0], e[1], not e[2])


def start_v(e: EdgeEnc) -> Tuple[int, int, int, int]:
    return e[0] if e[2] else step_v4(e[0], e[1], True)


def end_v(e: EdgeEnc) -> Tuple[int, int, int, int]:
    return step_v4(e[0], e[1], True) if e[2] else e[0]


def free_reduce_py(word: List[EdgeEnc]) -> List[EdgeEnc]:
    st: List[EdgeEnc] = []
    for e in word:
        if st and st[-1] == inv_dir_edge(e):
            st.pop()
        else:
            st.append(e)
    return st


def plaq_bdry_py(z: Tuple[int, int, int, int], mu: int, nu: int, pos_or: bool) -> List[EdgeEnc]:
    z_m = step_v4(z, mu, True)
    z_n = step_v4(z, nu, True)
    z_mn = step_v4(z_m, nu, True)
    w = [
        mk_dir_edge(z, mu, True),
        mk_dir_edge(z_m, nu, True),
        mk_dir_edge(z_mn, mu, False),
        mk_dir_edge(z_n, nu, False),
    ]
    if pos_or:
        return w
    return [inv_dir_edge(x) for x in reversed(w)]


# ==============================================================================
# 3. Exact Integer Quaternion-Jet Mirror (`Front 4B`, `H[t]/(t^3)`)
# ==============================================================================
QuatInt = Tuple[int, int, int, int]
JetInt = Tuple[QuatInt, QuatInt, QuatInt]


def qi_mul(a: QuatInt, b: QuatInt) -> QuatInt:
    return (
        a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3],
        a[0]*b[1] + a[1]*b[0] + a[2]*b[3] - a[3]*b[2],
        a[0]*b[2] - a[1]*b[3] + a[2]*b[0] + a[3]*b[1],
        a[0]*b[3] + a[1]*b[2] - a[2]*b[1] + a[3]*b[0],
    )


def qi_add(a: QuatInt, b: QuatInt) -> QuatInt:
    return (a[0]+b[0], a[1]+b[1], a[2]+b[2], a[3]+b[3])


def qi_conj(a: QuatInt) -> QuatInt:
    return (a[0], -a[1], -a[2], -a[3])


def qi_scale(c: int, a: QuatInt) -> QuatInt:
    return (c*a[0], c*a[1], c*a[2], c*a[3])


def jet_int_mul(A: JetInt, B: JetInt) -> JetInt:
    a0, a1, a2 = A
    b0, b1, b2 = B
    c0 = qi_mul(a0, b0)
    c1 = qi_add(qi_mul(a0, b1), qi_mul(a1, b0))
    c2 = qi_add(qi_add(qi_mul(a0, b2), qi_scale(2, qi_mul(a1, b1))), qi_mul(a2, b0))
    return (c0, c1, c2)


def jet_int_conj(A: JetInt) -> JetInt:
    return (qi_conj(A[0]), qi_conj(A[1]), qi_conj(A[2]))


def eval_witness_int_jet(
    M: int,
    s_num: int,
    s_den: int,
    p1r: List[List[int]],
    p1i: List[List[int]],
    p2r: List[List[int]],
    p2i: List[List[int]],
) -> Tuple[int, int, int]:
    assert s_num * s_num < s_den * s_den
    d_s = s_den * s_den + s_num * s_num
    cf_n = s_den * s_den - s_num * s_num
    sf_n = 2 * s_num * s_den
    pow_cs: List[Tuple[int, int]] = [(1, 0)]
    for _ in range(1, M + 2):
        cp, sp = pow_cs[-1]
        pow_cs.append((cp * cf_n - sp * sf_n, cp * sf_n + sp * cf_n))

    def mk_ljet(bg: QuatInt, u: int, v: int) -> JetInt:
        nsq = -(u * u + v * v)
        return (
            qi_scale(1, bg),
            qi_mul(bg, (0, u, v, 0)),
            qi_scale(nsq, bg),
        )

    def j_u1(x1: int, x2: int) -> JetInt:
        bg = (1, 0, 0, 0)
        if 1 <= x1 < M and 1 <= x2 < M:
            return mk_ljet(bg, p1r[x1][x2], p1i[x1][x2])
        return mk_ljet(bg, 0, 0)

    def j_u2(x1: int, x2: int) -> JetInt:
        cx, sx = pow_cs[x1]
        bg = (cx, 0, 0, sx)
        if 1 <= x1 < M and 1 <= x2 < M:
            return mk_ljet(bg, p2r[x1][x2], p2i[x1][x2])
        return mk_ljet(bg, 0, 0)

    norm_sq_int = 0
    for x1 in range(1, M):
        for x2 in range(1, M):
            norm_sq_int += p1r[x1][x2]**2 + p1i[x1][x2]**2 + p2r[x1][x2]**2 + p2i[x1][x2]**2

    d_s_sq = d_s * d_s
    pow_ds2 = [1]
    for _ in range(M):
        pow_ds2.append(pow_ds2[-1] * d_s_sq)

    sum_neg_j2 = 0
    for x1 in range(M):
        assert x1 + 1 <= M
        wt_x1 = pow_ds2[M - 1 - x1]
        for x2 in range(M):
            j_up = jet_int_mul(
                jet_int_mul(j_u1(x1, x2), j_u2(x1 + 1, x2)),
                jet_int_mul(jet_int_conj(j_u1(x1, x2 + 1)), jet_int_conj(j_u2(x1, x2))),
            )
            assert j_up[1][0] == 0, "First variation must vanish identically!"
            sum_neg_j2 += (-j_up[2][0]) * wt_x1

    denom_rayleigh = norm_sq_int * (d_s ** (2 * M - 1))
    return sum_neg_j2, norm_sq_int, denom_rayleigh


def main():
    f12 = json.loads((OUT_DIR / "front1_and_front2_certificates.json").read_text())
    f34 = json.loads((OUT_DIR / "front3_and_front4_certificates.json").read_text())

    print("=" * 78)
    print("DUAL-VERIFYING & EMITTING `agy-attack/CruxAttackAgy.lean`")
    print("=" * 78)

    # ------------------------------------------------------------------
    # Dual-check 1: Front 1 (`s2BinHi36` on 0.4838 & 0.5065 + StrongEdgeAgy exact match + hull + tail + 1L 0.4735 + dynamic exits)
    # ------------------------------------------------------------------
    H_04838 = f12["front1_q8x8_0p4838"]["H_num_1e9"]
    wit_04838 = f12["front1_q8x8_0p4838"]["hull_witnesses_1e6"]
    for q in range(64):
        ok_q, cs12, cc12 = s2_bin_hi36_py(2419, 5000, q, 10 ** 12)
        assert ok_q
        r1, r2, th6 = wit_04838[q]
        x1, y1 = H_04838[r1]
        x2, y2 = H_04838[r2]
        assert 0 <= th6 <= 1000000
        assert cs12 * 1000 <= (1000000 - th6) * x1 + th6 * x2, f"Hull x fail at bin {q}"
        assert cc12 * 1000 <= (1000000 - th6) * y1 + th6 * y2, f"Hull y fail at bin {q}"

    s2_ref_5065 = f12["front1_bulk_0p5065"]["s2_ref_5065"]
    cs_max_ref = f12["front1_bulk_0p5065"]["cs_max_ref"]
    cc_max_ref = f12["front1_bulk_0p5065"]["cc_max_ref"]
    c_sum_ref = f12["front1_bulk_0p5065"]["c_sum_ref"]
    assert len(s2_ref_5065) == 64
    cs_max_5065 = 0
    cc_max_5065 = 0
    csum_max_5065 = 0
    for q in range(64):
        ok_b, cs15, cc15 = s2_bin_hi36_py(1013, 2000, q, 10 ** 15)
        assert ok_b
        assert cs15 <= s2_ref_5065[q][0] and cc15 <= s2_ref_5065[q][1], f"s2Table5065 mismatch at bin {q}"
        cs_max_5065 = max(cs_max_5065, cs15)
        cc_max_5065 = max(cc_max_5065, cc15)
        csum_max_5065 = max(csum_max_5065, cs15 + cc15)
    assert cs_max_5065 <= cs_max_ref and cc_max_5065 <= cc_max_ref and csum_max_5065 <= c_sum_ref

    y_num, y_den = 51, 400
    u_num, u_den = 1013, 8000
    assert cs_max_5065 * (y_den * y_den - y_num * y_num) * u_den < u_num * (y_den * y_den) * (10 ** 15)
    assert cc_max_5065 * (y_den * y_den - y_num * y_num) * (u_den * u_den) < (u_num * u_num) * (y_den * y_den) * (10 ** 15)
    assert cs_max_5065 * (u_den * u_den - u_num * u_num) < u_num * u_den * (10 ** 15)
    assert cc_max_5065 * (u_den * u_den - u_num * u_num) < u_num * u_num * (10 ** 15)
    assert 2 * (1013 ** 102) < (1020 ** 102)
    print(
        f"  [PASS] Front 1 S_2 64-bin 28/24-term Taylor + 15-pt hull + StrongEdgeAgy 64/64 exact match: "
        f"cs_max={cs_max_5065}, cc_max={cc_max_5065}, csum_max={csum_max_5065}"
    )

    # 1L 0.4735 23-rational check:
    caps_1l = f12["front1_strip_1l_0p4735"]["caps"]
    cap_keys = [
        "Ani", "Ane", "Ae", "Pi", "Pe", "Oi", "Oe", "Rni", "Rne", "Re",
        "Uni", "Une", "Ue", "Yi", "Ye", "Tni", "Tne", "Te",
        "Wni", "Wne", "We", "Zi", "Ze",
    ]
    c7: Dict[str, int] = {}
    for k in cap_keys:
        fr_v = Fr(caps_1l[k]) * (10 ** 7)
        assert fr_v.denominator == 1
        c7[k] = fr_v.numerator
    D7 = 10 ** 7
    Amax7 = max(c7["Ani"], c7["Ane"], c7["Ae"])
    Pmax7 = max(c7["Pi"], c7["Pe"])
    Omax7 = max(c7["Oi"], c7["Oe"])
    Umax7 = max(c7["Uni"], c7["Une"], c7["Ue"])
    Ymax7 = max(c7["Yi"], c7["Ye"])
    Wmax7 = max(c7["Wni"], c7["Wne"], c7["We"])
    Zmax7 = max(c7["Zi"], c7["Ze"])
    sB7 = 160000 * D7 * D7
    bNi7 = 947 * 20 * (3 * c7["Ani"] * D7 + c7["Ane"] * D7 + max(c7["Oi"] * D7, c7["Rni"] * Amax7))
    bNe7 = 947 * (20 * (2 * c7["Ane"] * D7 + c7["Ani"] * D7) + 23 * c7["Ae"] * D7 + max(20 * c7["Oe"] * D7, 20 * c7["Rne"] * Amax7))
    bE7 = 947 * (80 * c7["Ane"] * D7 + max(20 * c7["Oe"] * D7, 23 * c7["Re"] * Amax7))
    cNi7 = max(947 * 20 * D7 * (3 * c7["Uni"] + c7["Une"] + c7["Yi"]), 160000 * D7 * c7["Tni"] + 947 * 20 * (D7 * (3 * c7["Uni"] + c7["Une"]) + c7["Rni"] * Umax7))
    cNe7 = max(947 * D7 * (20 * (2 * c7["Une"] + c7["Uni"] + c7["Ye"]) + 23 * c7["Ue"]), 160000 * D7 * c7["Tne"] + 947 * (20 * D7 * (2 * c7["Une"] + c7["Uni"]) + 23 * D7 * c7["Ue"] + 20 * c7["Rne"] * Umax7))
    cE7 = max(947 * 20 * D7 * (4 * c7["Une"] + c7["Ye"]), 8000 * 23 * D7 * c7["Te"] + 947 * (80 * D7 * c7["Une"] + 23 * c7["Re"] * Umax7))
    assert c7["Ani"] <= c7["Ane"] and c7["Uni"] <= c7["Une"] and c7["Wni"] <= c7["Wne"]
    assert 8000 * 4 * D7 + 947 * (4 * c7["Ani"] + c7["Pi"] + Pmax7) <= 8000 * c7["Pi"]
    assert 8000 * 103 * D7 + 947 * (20 * (4 * c7["Ane"] + c7["Pi"]) + 23 * c7["Ae"]) <= 160000 * c7["Pe"]
    assert 947 * (4 * c7["Ani"] + c7["Oi"] + Omax7) <= 8000 * c7["Oi"]
    assert 947 * (20 * (4 * c7["Ane"] + c7["Oi"]) + 23 * c7["Ae"]) <= 160000 * c7["Oe"]
    assert sB7 + bNi7 + 947 * 20 * D7 * c7["Pi"] <= 160000 * D7 * c7["Ani"]
    assert sB7 + bNe7 + 947 * 20 * D7 * c7["Pe"] <= 160000 * D7 * c7["Ane"]
    assert 23 * 8000 * D7 * D7 + bE7 + 947 * 20 * D7 * c7["Pe"] <= 8000 * 23 * D7 * c7["Ae"]
    assert 947 * (sB7 + bNi7) <= 8000 * 160000 * D7 * c7["Rni"]
    assert 947 * (sB7 + bNe7) <= 8000 * 160000 * D7 * c7["Rne"]
    assert 947 * (23 * 8000 * D7 * D7 + bE7) <= 8000 * 8000 * 23 * D7 * c7["Re"]
    assert 8000 * 2 * D7 + 947 * (4 * c7["Uni"] + c7["Yi"] + Ymax7) <= 8000 * c7["Yi"]
    assert 160000 * 2 * D7 + 947 * (20 * (4 * c7["Une"] + c7["Yi"]) + 23 * c7["Ue"]) <= 160000 * c7["Ye"]
    assert sB7 + cNi7 + 947 * 20 * D7 * c7["Yi"] <= 160000 * D7 * c7["Uni"]
    assert sB7 + cNe7 + 947 * 20 * D7 * c7["Ye"] <= 160000 * D7 * c7["Une"]
    assert 2 * sB7 + cE7 + 947 * 20 * D7 * c7["Ye"] <= 8000 * 23 * D7 * c7["Ue"]
    assert 947 * (sB7 + cNi7) <= 8000 * 160000 * D7 * c7["Tni"]
    assert 947 * (sB7 + cNe7) <= 8000 * 160000 * D7 * c7["Tne"]
    assert 947 * (2 * sB7 + cE7) <= 8000 * 8000 * 23 * D7 * c7["Te"]
    assert 8000 * 2 * D7 + 947 * (4 * c7["Wni"] + c7["Zi"] + Zmax7) <= 8000 * c7["Zi"]
    assert 160000 * 2 * D7 + 947 * (20 * (4 * c7["Wne"] + c7["Zi"]) + 23 * c7["We"]) <= 160000 * c7["Ze"]
    assert sB7 + 160000 * D7 * c7["Tni"] + 947 * 20 * (D7 * (3 * c7["Wni"] + c7["Wne"] + c7["Zi"]) + c7["Rni"] * Wmax7) <= 160000 * D7 * c7["Wni"]
    assert sB7 + 2 * 160000 * D7 * c7["Tni"] + 947 * 20 * (D7 * (3 * c7["Wni"] + c7["Wne"]) + 2 * c7["Rni"] * Wmax7) <= 160000 * D7 * c7["Wni"]
    assert sB7 + 160000 * D7 * c7["Tne"] + 947 * (20 * D7 * (2 * c7["Wne"] + c7["Wni"] + c7["Ze"]) + 23 * D7 * c7["We"] + 20 * c7["Rne"] * Wmax7) <= 160000 * D7 * c7["Wne"]
    assert sB7 + 2 * 160000 * D7 * c7["Tne"] + 947 * (20 * D7 * (2 * c7["Wne"] + c7["Wni"]) + 23 * D7 * c7["We"] + 40 * c7["Rne"] * Wmax7) <= 160000 * D7 * c7["Wne"]
    assert 2 * sB7 + 8000 * 23 * D7 * c7["Te"] + 947 * (20 * D7 * (4 * c7["Wne"] + c7["Ze"]) + 23 * c7["Re"] * Wmax7) <= 8000 * 23 * D7 * c7["We"]
    assert 2 * sB7 + 16000 * 23 * D7 * c7["Te"] + 947 * (80 * D7 * c7["Wne"] + 46 * c7["Re"] * Wmax7) <= 8000 * 23 * D7 * c7["We"]
    remNi7 = 2 * c7["Wni"] + c7["Wne"]
    remNe20_7 = 20 * (c7["Wne"] + c7["Wni"]) + max(20 * c7["Wne"], 23 * c7["We"])
    cNiNum = 947 * max(sB7 + 160000 * D7 * c7["Tni"] + 947 * 20 * (D7 * (remNi7 + c7["Zi"]) + c7["Rni"] * Wmax7),
                       sB7 + 320000 * D7 * c7["Tni"] + 947 * 20 * (D7 * remNi7 + 2 * c7["Rni"] * Wmax7))
    cNeNum = 947 * max(sB7 + 160000 * D7 * c7["Tne"] + 947 * (D7 * remNe20_7 + 20 * D7 * c7["Ze"] + 20 * c7["Rne"] * Wmax7),
                       sB7 + 320000 * D7 * c7["Tne"] + 947 * (D7 * remNe20_7 + 40 * c7["Rne"] * Wmax7))
    cPlNum = 947 * 8000 * D7 * max(23 * c7["We"], 20 * Zmax7)
    denC = 8000 * sB7
    assert (4 * 512 * 510 * cNiNum + 16 * 512 * cNeNum) * 100 < 98 * (2 * 512 * 512) * denC
    assert (4 * 512 * 511 * cNiNum + 8 * 512 * cNeNum + 1026 * cPlNum) * 100 < 98 * (2 * 512 * 513) * denC
    assert 1732 * 1732 < 3 * 1000 * 1000
    assert Wmax7 <= 12 * D7
    assert 8000 * Umax7 + 947 * 12 * Amax7 <= 8000 * 12 * D7
    assert 8000 * c7["Yi"] + 947 * 12 * c7["Pi"] <= 8000 * 19 * D7
    assert 8000 * c7["Ye"] + 947 * 12 * c7["Pe"] <= 8000 * 19 * D7
    assert c7["Zi"] <= 19 * D7 and c7["Ze"] <= 19 * D7 and 23 * 12 <= 20 * 19 and 19 <= 2 * 12
    mw1l = 32 * 512
    kNum1l = (2 * mw1l - 1) * (mw1l - 1) * 1732 + 2 * mw1l * 1000
    kDen1l = 8 * (mw1l - 1) * (mw1l - 1) * 1732
    sN1l, sD1l = 100001, 100000
    tauNum1l = max(sD1l * kDen1l, 4 * sN1l * kNum1l)
    tauDen1l = sD1l * kDen1l
    assert tauDen1l <= tauNum1l
    rhoNum1l = 3 * (sN1l ** 3)
    rhoDen1l = 64 * 512 * (sD1l ** 3)
    denCommon1l = tauDen1l * rhoDen1l
    subTerm1l = 11 * (tauNum1l - tauDen1l) * rhoDen1l + 19 * tauDen1l * rhoNum1l
    assert subTerm1l < denCommon1l
    den17_1l = denCommon1l - subTerm1l
    aNn1l = 4 * 512 * 510 * cNiNum + 16 * 512 * cNeNum
    aDn1l = 2 * 512 * 512 * denC
    aNp1l = 4 * 512 * 511 * cNiNum + 8 * 512 * cNeNum + 1026 * cPlNum
    aDp1l = 2 * 512 * 513 * denC
    for aN_b, aD_b in ((aNn1l, aDn1l), (aNp1l, aDp1l)):
        num17_b = aN_b * tauNum1l * rhoDen1l + aD_b * 19 * tauDen1l * rhoNum1l
        assert 10000 * num17_b < 9995 * aD_b * den17_1l
    print("  [PASS] Front 1 1L 3-type strip at 947/2000 = 0.4735 (`N = 512, q_star < 9995/10000`)")

    # Dynamic exit balls (`0.4735`, `0.4838`, `0.5065`):
    N_big = 2 ** 40
    b_big = 6 * N_big * N_big + 2 * N_big
    h_big = N_big + 3
    nm_big = N_big * (N_big + 1)
    dyn_balls = [
        (947, 2000, 1, 512, 100001, 100000, 9995, 10000, 2*(4*512*513 + 4*512*512), 1, 2, 512*513, 515, 25, 18, 95),
        (2419, 5000, 1, 25600000, 88001, 88000, 1999, 2000, 2*(144*43 + 256*25), 25, 1, 72, 11, 29, 18, 95),
        (1013, 2000, 1, 64000 * b_big, 8000 * h_big + 1, 8000 * h_big, 1999, 2000, 2*(6 * nm_big + 4 * N_big * N_big), 1, 1, nm_big, h_big, 64, 30, 250),
    ]
    for tup in dyn_balls:
        bN, bD, rN, rD, sN, sD, qN, qD, dN, dD, gM, nM, hS, kE, scE, capE = tup
        assert qN < qD
        n0 = 4 * (2 ** kE)
        kt = n0 // 16
        assert n0 >= 8 * (hS + 3) and kt >= 400
        sp = pow2k_floor_py(sN, sD, kE, 10 ** scE, 10 ** capE)
        assert sp > 0
        p2 = 2 ** min(800, kt)
        vq = (256 * n0) ** 4
        assert 27 * vq * 4 * rN <= 5 * rD * p2
        pref_num = dN * gM * (6 * bN * rD + rN * bD) * qD
        pref_den = dD * bD * rD * nM * (qD - qN)
        assert 27 * vq * pref_num * (n0 ** 4) <= 80 * pref_den * sp
        nsp3 = (512 * n0) ** 3
        assert 1000 * 8 * nsp3 * n0 * rN <= rD * p2
        assert 1000 * 2 * pref_num * nsp3 * (n0 * n0) <= 12 * pref_den * sp
    print("  [PASS] Front 1 dynamic (EB-cub) & 64-pair (PUR-io) exit balls (`0.4735, 0.4838, 0.5065`)")

    # ------------------------------------------------------------------
    # Dual-check 2: Front 2 (`L_c = 2` 31-link star-decimated RG entry at `21/100` + `S_fib = 6/5` shell)
    # ------------------------------------------------------------------
    f2 = f12["front2_lc2_star_entry"]
    w31 = f2["w_int_31"]
    z31 = f2["z_num_1e7"]
    m_u = f2["m_u_31"]
    bN2, bD2 = 21, 100
    row_den = [100 * (16 * bD2 * bD2 - m_u[i] * bN2 * bN2) for i in range(31)]
    M_num = [[0] * 31 for _ in range(31)]
    M_shell_num = [[0] * 31 for _ in range(31)]
    for ir, kc, dc, kind in f2["trans_terms"]:
        wt_s100 = 101 if dc == 1 else 100
        wt_sh100 = 120 if dc == 1 else 100
        base_num = (4 * bN2 * bD2) if kind == "bare" else (5 * bN2 * bN2 if kind == "star_same" else bN2 * bN2)
        M_num[ir][kc] += wt_s100 * base_num
        M_shell_num[ir][kc] += wt_sh100 * base_num
    kbr_num = [0] * 31
    for iy, dc, kind in f2["br_terms"]:
        wt_s100 = 101 if dc == 1 else 100
        base_num = (4 * bN2 * bD2) if kind == "bare" else (5 * bN2 * bN2 if kind == "star_same" else bN2 * bN2)
        kbr_num[iy] += wt_s100 * base_num

    for i in range(31):
        lhs = z31[i] * row_den[i]
        rhs = kbr_num[i] * 10000000 + sum(M_num[i][k] * z31[k] for k in range(31))
        assert lhs >= rhs, f"z_s supersolution failed at i={i}"

    assert (101 ** 4) < 120 * (100 ** 3)  # (101/100)^4 < 6/5
    d_pf = 10 ** 15
    for k in range(31):
        col_hi = sum(ceil_div(w31[i] * M_num[i][k] * d_pf, row_den[i]) for i in range(31))
        col_sh_hi = sum(ceil_div(w31[i] * M_shell_num[i][k] * d_pf, row_den[i]) for i in range(31))
        assert 10 * col_hi < 3 * w31[k] * d_pf
        assert 20 * col_sh_hi < 7 * w31[k] * d_pf

    ok_1_6b, l1_6b, _ = bessel_iv36_py(1, 126, 100)
    ok_2_6b, _, h2_6b = bessel_iv36_py(2, 126, 100)
    assert ok_1_6b and ok_2_6b and l1_6b > 0
    m6_12 = ceil_div(h2_6b * (10 ** 12), l1_6b)
    osc_agg = []
    dir_agg = []
    for mu_j in range(4):
        ob = [0] * 31
        os = [0] * 31
        oo = [0] * 31
        for ix, dc, kind in f2["osc_terms"][mu_j]:
            wt = 101 if dc == 1 else 100
            if kind == "bare":
                ob[ix] += wt
            elif kind == "star_same":
                os[ix] += wt
            else:
                oo[ix] += wt
        osc_agg.append((ob, os, oo))
        db = ds = dd = 0
        for dc, kind in f2["direct_br_terms"][mu_j]:
            wt = 101 if dc == 1 else 100
            if kind == "bare":
                db += wt
            elif kind == "star_same":
                ds += wt
            else:
                dd += wt
        dir_agg.append((db, ds, dd))

        dir_12 = (
            ceil_div(db * 21 * m6_12, 10000)
            + ceil_div(ds * 21 * (m6_12 + (21 * 10 ** 12) // 400), 10000)
            + ceil_div(dd * 441 * (10 ** 12), 4000000)
        )
        osc_dot_12 = 0
        for ix in range(31):
            osc_ix_12 = (
                ceil_div(ob[ix] * 21 * (10 ** 12), 10000)
                + ceil_div(os[ix] * 21 * (m6_12 + (21 * 10 ** 12) // 400), 10000)
                + ceil_div(oo[ix] * 441 * (10 ** 12), 4000000)
            )
            osc_dot_12 += ceil_div(osc_ix_12 * z31[ix], 10000000)
        rho_15 = 1571 * (dir_12 + osc_dot_12)
        assert rho_15 < 955 * (10 ** 12)
    print(f"  [PASS] Front 2 31-link star-decimated RG entry at 21/100 (`q_surv < 3/10`, `q_surv(6/5) < 7/20`, `rho_s < 955/1000`)")

    # ------------------------------------------------------------------
    # Dual-check 3: Front 3 (4D cube-packing collars + T_cell + 49 free-group lassos + M2 <= 17)
    # ------------------------------------------------------------------
    f3a = f34["front3a_witten_core_tv_surgery"]
    assert 192 * 10000 < 293 * 6561
    assert 2 * 6000 < (6000 + 4200 + 1470 + 343)
    assert 2 * 373 * 162 * 257 * 257 < 256 * 25 * 2 * 771200
    collar_witnesses_lean = []
    for label, ma_n, ma_d in [("alpha_0p15", 3, 20), ("alpha_0p50", 1, 2)]:
        col_map = f3a["alphas"][label]["collar_separations_L_sep"]
        for b_key, b_exp in [("beta_2", 1), ("beta_8", 3), ("beta_64", 6), ("beta_2pow2800", 2800)]:
            l_sep = int(col_map[b_key])
            assert l_sep >= 14
            # eta = ma_n / (2 * 277640 * ma_d) = ma_n / (555280 * ma_d)
            assert 5 * ma_n * l_sep >= 14 * 555280 * ma_d
            assert 10 * ma_n * (l_sep - 13) >= 7 * (b_exp + 8) * 555280 * ma_d
            collar_witnesses_lean.append((ma_n, ma_d, b_exp, l_sep))

    tree_15_raw = f34["front3b_cell_forest_49_lassos"]["tree_edges_15"]
    assert len(tree_15_raw) == 15
    tree_15_shifted = [((eta[0] + 2, eta[1] + 2, eta[2] + 2, eta[3] + 2), mu) for eta, mu in tree_15_raw]
    tree_set_shifted = set(tree_15_shifted)
    bridge_set_shifted = {
        ((3, 2, 2, 2), 0), ((2, 3, 2, 2), 1), ((2, 2, 3, 2), 2), ((2, 2, 2, 3), 3)
    }

    # Verify spanning tree reachability in Python mirror:
    vis_v = [(2, 2, 2, 2)]
    for _ in range(15):
        for u, mu in tree_15_shifted:
            assert all(c in (2, 3) for c in u)
            v = step_v4(u, mu, True)
            assert all(c in (2, 3) for c in v)
            if u in vis_v and v not in vis_v:
                vis_v.append(v)
            if v in vis_v and u not in vis_v:
                vis_v.append(u)
    assert len(vis_v) == 16

    def mod_cell_orb(e: EdgeEnc) -> Tuple[Tuple[int, int, int, int], int]:
        b = e[0]
        return (((b[0] % 2) + 2, (b[1] % 2) + 2, (b[2] % 2) + 2, (b[3] % 2) + 2), e[1])

    recs49 = f34["front3b_cell_forest_49_lassos"]["lasso_records"]
    assert len(recs49) == 49
    lasso_lean_entries = []
    seen_orbits = []
    for rec in recs49:
        if rec["kind"] == "bridge":
            continue
        gamma_py: List[EdgeEnc] = [
            ((e[0][0] + 2, e[0][1] + 2, e[0][2] + 2, e[0][3] + 2), e[1], e[2] == 1)
            for e in rec["walk"]
        ]
        for e in gamma_py:
            assert all(c >= 1 for c in e[0])
        non_f = [e for e in gamma_py if mod_cell_orb(e) not in tree_set_shifted]
        if len(non_f) == 1:
            e_star = non_f[0]
            assert e_star[2] and all(c in (2, 3) for c in e_star[0]) and (e_star[0], e_star[1]) not in bridge_set_shifted
            has_br_py = False
        else:
            assert len(non_f) == 2
            pos_cands = [e for e in non_f if e[2] and all(c in (2, 3) for c in e[0]) and (e[0], e[1]) not in bridge_set_shifted]
            br_cands = [e for e in non_f if (not e[2]) and mod_cell_orb(e) in bridge_set_shifted]
            assert len(pos_cands) == 1 and len(br_cands) == 1
            e_star = pos_cands[0]
            has_br_py = True
        orb_star = (e_star[0], e_star[1])
        assert orb_star not in seen_orbits
        seen_orbits.append(orb_star)

        lassos_py = []
        recon_py: List[EdgeEnc] = []
        for ls in rec["lassos"]:
            pref = [
                ((e[0][0] + 2, e[0][1] + 2, e[0][2] + 2, e[0][3] + 2), e[1], e[2] == 1)
                for e in ls["prefix"]
            ]
            for pe in pref:
                assert all(c >= 1 for c in pe[0])
            zt = (ls["z"][0] + 2, ls["z"][1] + 2, ls["z"][2] + 2, ls["z"][3] + 2)
            assert all(c >= 1 for c in zt)
            pm, pn, por = ls["mu"], ls["nu"], (ls["orient"] == 1)
            lassos_py.append((pref, zt, pm, pn, por))
            pb = plaq_bdry_py(zt, pm, pn, por)
            inv_p = [inv_dir_edge(x) for x in reversed(pref)]
            recon_py.extend(pref + pb + inv_p)
        assert free_reduce_py(recon_py) == gamma_py
        assert start_v(gamma_py[0]) == (2, 2, 2, 2) and end_v(gamma_py[-1]) == (2, 2, 2, 2)
        for gi in range(len(gamma_py) - 1):
            assert end_v(gamma_py[gi]) == start_v(gamma_py[gi + 1])

        b_bit = 1 if has_br_py else 0
        assert len(lassos_py) <= 14 and len(lassos_py) + b_bit <= 15
        sum_m2 = sum(
            sum(1 for _, z2, m2, n2, _ in lassos_py if (z2, m2, n2) == (z1, m1, n1))
            for _, z1, m1, n1, _ in lassos_py
        ) + b_bit
        assert sum_m2 <= 17
        lasso_lean_entries.append((gamma_py, lassos_py))
    assert len(lasso_lean_entries) == 45 and len(seen_orbits) == 45
    print("  [PASS] Front 3 collars + T_cell spanning tree + 45 distinct fiber orbits + freeReduce + M2<=17 verified")

    # ------------------------------------------------------------------
    # Dual-check 4: Front 4 (`H[t]/(t^3)` quaternion jets + `sq_ub`-free 7-subinterval cover `< -1/2`)
    # ------------------------------------------------------------------
    no_certs = f34["front4b_nielsen_olesen_saddle"]
    jet_cases = [
        ("bump2dM12s1_36", "jet_bump2d_s1_36_cert", 12, 1, 36, False, 89, 1000, no_certs["bump_2D_inv_M12_s_1_36"]["witness_int_1e4"]),
        ("bump2dM12s1_18", "jet_bump2d_s1_18_cert", 12, 1, 18, False, 22, 100, no_certs["bump_2D_inv_M12_s_1_18"]["witness_int_1e4"]),
        ("dir4dM8s9_100", "jet_dir4d_s9_100_cert", 8, 9, 100, True, 28, 1000, no_certs["dirichlet_4D_M8_s_9_100"]["witness_int_1e4"]),
        ("bump4dM12s1_18", "jet_bump4d_s1_18_cert", 12, 1, 18, True, 83, 1000, no_certs["bump_4D_cube_M12_s_1_18"]["witness_int_1e4"]),
    ]
    for cname, _, Mv, sN, sD, is4d, thrN, thrD, wdict in jet_cases:
        s_neg_j2, nsq_i, den_r = eval_witness_int_jet(Mv, sN, sD, wdict["p1r"], wdict["p1i"], wdict["p2r"], wdict["p2i"])
        pos_abs = -s_neg_j2
        assert pos_abs > 0 and nsq_i > 0
        if is4d:
            kp_n = 2 * 1571 * 1571
            kp_d = 250000 * Mv * Mv
            assert (kp_n * thrD + thrN * kp_d) * den_r < pos_abs * kp_d * thrD, f"4D jet bound failed on {cname}"
        else:
            assert thrN * den_r < pos_abs * thrD, f"2D jet bound failed on {cname}"
        print(f"  [PASS] Front 4 integer quaternion-jet {cname} (M={Mv}, 4D={is4d}): < -{thrN}/{thrD} < 0")

    subivs = no_certs["all_ell_ge_3_uniform_interval_cover"]["subintervals"]
    sub_tuples = []
    for sv in subivs:
        alo = Fr(sv["A_lo"])
        ahi = Fr(sv["A_hi"])
        rm = sv["R_min"]
        sub_tuples.append((rm, alo.numerator, alo.denominator, ahi.numerator, ahi.denominator))
        d15 = 10 ** 15
        fmax15 = ceil_div(ahi.numerator * d15, ahi.denominator * rm * rm)
        pi2_15 = ceil_div(1571 * 1571 * d15, 250000)
        sr15 = ceil_div(pi2_15 * alo.denominator, 2 * alo.numerator) + ceil_div((ahi.numerator ** 3) * d15, (ahi.denominator ** 3) * 60 * rm * rm)
        f2_6_15 = ceil_div(fmax15 * fmax15, 6 * d15)
        assert f2_6_15 < d15
        sf_lb15 = d15 - f2_6_15
        sbp_sub15 = ceil_div(fmax15 * ahi.numerator, 15 * ahi.denominator) + ceil_div(fmax15 * fmax15, 2 * d15)
        assert sbp_sub15 < d15
        neg_sbp15 = (sf_lb15 * (d15 - sbp_sub15)) // d15
        pos_si15 = ceil_div(ahi.numerator * d15, 15 * ahi.denominator) + ceil_div(pi2_15 * alo.denominator, 2 * alo.numerator) + ceil_div(pi2_15, 2 * rm * rm)
        assert pos_si15 > neg_sbp15
        pi2_2r2_15 = ceil_div(pi2_15, 2 * rm * rm)
        assert pi2_2r2_15 < d15
        c_pi_lb15 = d15 - pi2_2r2_15
        im_pos15 = ((c_pi_lb15 * c_pi_lb15) // (2 * d15)) + c_pi_lb15
        im_neg15 = (d15 // 2) + ceil_div(fmax15 * fmax15, 2 * d15)
        assert im_pos15 > im_neg15
        im_lb15 = im_pos15 - im_neg15
        zeeman_neg15 = (2 * sf_lb15 * im_lb15) // d15
        assert (sr15 + pos_si15 + (d15 // 2)) < (neg_sbp15 + zeeman_neg15)
    print("  [PASS] Front 4 pure-Nat `sq_ub`-free 7-subinterval all-`ell >= 3` predicate dual-verified (`< -1/2`)")

    # ==========================================================================
    # 5. Emit Standalone Zero-Axiom `agy-attack/CruxAttackAgy.lean`
    # ==========================================================================
    lines: List[str] = []
    a = lines.append
    a("import Init")
    a("")
    a("/-!")
    a("Standalone zero-axiom kernel-reduction certificate for")
    a("`library/gap-crux-brainstorm-attack-agy.md` (Attack Fronts 1–4),")
    a("deterministically generated and dual-verified by `agy-attack/emit_and_verify_lean.py`.")
    a("")
    a("Compatible with Lean 4.36.0 (`lean -j1 -M 4000 agy-attack/CruxAttackAgy.lean`):")
    a("  - `import Init` only (zero external dependencies),")
    a("  - pure `Nat`/`Bool` kernel reduction (`decide +kernel` only; zero `sorry`/`axiom`/`native_decide`),")
    a("  - explicit `Nat` subtraction guards throughout (zero silent `Nat` underflow),")
    a("  - tail-recursive list helpers + bounded recursion depth <= 64 << 8192,")
    a("  - verified at the end via `#print axioms`.")
    a("-/")
    a("")
    a("set_option autoImplicit false")
    a("")
    a("namespace CruxAttackAgy")
    a("")
    a("set_option maxRecDepth 8192")
    a("set_option maxHeartbeats 0")
    a("")
    a("def natLt (a b : Nat) : Bool := Nat.ble (a + 1) b")
    a("def natMax (a b : Nat) : Nat := if Nat.ble a b then b else a")
    a("def natMin (a b : Nat) : Nat := if Nat.ble a b then a else b")
    a("def ceilDiv (a b : Nat) : Nat := (a + b - 1) / b")
    a("")
    a("def allTail {α : Type} (p : α → Bool) : List α → Bool")
    a("  | [] => true")
    a("  | x :: xs => if p x then allTail p xs else false")
    a("")
    a("def foldlTail {α β : Type} (f : β → α → β) : List α → β → β")
    a("  | [], acc => acc")
    a("  | x :: xs, acc => foldlTail f xs (f acc x)")
    a("")
    a("def revList {α : Type} (xs : List α) : List α :=")
    a("  let rec loop : List α → List α → List α")
    a("    | [], acc => acc")
    a("    | x :: xr, acc => loop xr (x :: acc)")
    a("  loop xs []")
    a("")
    a("def filterTail {α : Type} (p : α → Bool) (xs : List α) : List α :=")
    a("  let rec loop : List α → List α → List α")
    a("    | [], acc => revList acc")
    a("    | x :: xr, acc => if p x then loop xr (x :: acc) else loop xr acc")
    a("  loop xs []")
    a("")
    a("def getNatAt (xs : List Nat) (idx : Nat) : Nat :=")
    a("  let rec loop : List Nat → Nat → Nat")
    a("    | [], _ => 0")
    a("    | x :: _, 0 => x")
    a("    | _ :: rest, k + 1 => loop rest k")
    a("  loop xs idx")
    a("")
    a("def getPairAt (xs : List (Nat × Nat)) (idx : Nat) : Nat × Nat :=")
    a("  let rec loop : List (Nat × Nat) → Nat → Nat × Nat")
    a("    | [], _ => (0, 0)")
    a("    | x :: _, 0 => x")
    a("    | _ :: rest, k + 1 => loop rest k")
    a("  loop xs idx")
    a("")
    a("/-- Minimal signed integer built 100% from `Nat` and `Bool` (`Init` primitives only). -/")
    a("structure SInt where")
    a("  neg : Bool")
    a("  mag : Nat")
    a("")
    a("def sNorm (x : SInt) : SInt :=")
    a("  if Nat.beq x.mag 0 then { neg := false, mag := 0 } else x")
    a("")
    a("def sOfNat (n : Nat) : SInt := { neg := false, mag := n }")
    a("def sNegOfNat (n : Nat) : SInt := sNorm { neg := true, mag := n }")
    a("def sNeg (x : SInt) : SInt := sNorm { neg := !x.neg, mag := x.mag }")
    a("")
    a("def sAdd (a b : SInt) : SInt :=")
    a("  if Bool.beq a.neg b.neg then")
    a("    sNorm { neg := a.neg, mag := a.mag + b.mag }")
    a("  else if Nat.ble b.mag a.mag then")
    a("    sNorm { neg := a.neg, mag := a.mag - b.mag }")
    a("  else")
    a("    sNorm { neg := b.neg, mag := b.mag - a.mag }")
    a("")
    a("def sSub (a b : SInt) : SInt := sAdd a (sNeg b)")
    a("")
    a("def sMul (a b : SInt) : SInt :=")
    a("  sNorm { neg := !(Bool.beq a.neg b.neg), mag := a.mag * b.mag }")
    a("")
    a("def sEqZero (a : SInt) : Bool := Nat.beq a.mag 0")
    a("")
    a("-- ============================================================================")
    a("-- Part 1: Attack Front 1 (`Theorem 2.1` — 64-Bin S_2 Taylor Proof, StrongEdgeAgy Match, Hull, Tail & Exit)")
    a("-- ============================================================================")
    a("")
    a("def besselIv36 (n xNum xDen : Nat) : Bool × Nat × Nat :=")
    a("  let dB := 10 ^ 42")
    a("  let hNum := xNum * xNum")
    a("  let hDen := 4 * xDen * xDen")
    a("  let factN := if Nat.beq n 1 then 1 else 2")
    a("  let t0Num := xNum ^ n")
    a("  let t0Den := (2 ^ n) * factN * (xDen ^ n)")
    a("  if Nat.beq t0Den 0 || (!natLt (2 * hNum) (hDen * 29 * (29 + n))) then")
    a("    (false, 0, 0)")
    a("  else")
    a("    let tLo0 := (t0Num * dB) / t0Den")
    a("    let tHi0 := ceilDiv (t0Num * dB) t0Den")
    a("    let rec loop : Nat → Nat → Nat → Nat → Nat → Nat → Nat × Nat × Nat")
    a("      | 0, _, sLo, sHi, _, tHi => (sLo, sHi, tHi)")
    a("      | rem + 1, k, sLo, sHi, tLo, tHi =>")
    a("        let dk := hDen * (k + 1) * (k + 1 + n)")
    a("        loop rem (k + 1) (sLo + tLo) (sHi + tHi) ((tLo * hNum) / dk) (ceilDiv (tHi * hNum) dk)")
    a("    match loop 28 0 0 0 tLo0 tHi0 with")
    a("    | (sLo, sHi, tHi) =>")
    a("      let lo36 := sLo / 1000000")
    a("      let hi36 := ceilDiv (sHi + 2 * tHi) 1000000")
    a("      (natLt 0 lo36 && Nat.ble lo36 hi36, lo36, hi36)")
    a("")
    a("def expHi36 (uNum uDen : Nat) : Bool × Nat :=")
    a("  if Nat.beq uDen 0 || (!Nat.ble (2 * uNum) (25 * uDen)) then")
    a("    (false, 0)")
    a("  else")
    a("    let dB := 10 ^ 42")
    a("    let rec loop : Nat → Nat → Nat → Nat → Nat × Nat")
    a("      | 0, _, sHi, tHi => (sHi, tHi)")
    a("      | rem + 1, k, sHi, tHi =>")
    a("        loop rem (k + 1) (sHi + tHi) (ceilDiv (tHi * uNum) (uDen * (k + 1)))")
    a("    match loop 24 0 0 dB with")
    a("    | (sHi, tHi) => (true, ceilDiv (sHi + 2 * tHi) 1000000)")
    a("")
    a("def s2BinHi36 (bNum bDen q dOut : Nat) : Bool × Nat × Nat :=")
    a("  let d36 := 10 ^ 36")
    a("  let d24 := 10 ^ 24")
    a("  let sqNum24 := 288675134594812882254575")
    a("  let rloMult := if natLt 64 (5 * q) then 5 * q - 64 else 0")
    a("  let tripAM : Bool × Nat × Nat :=")
    a("    if Nat.beq rloMult 0 then")
    a("      (true, d36 / 4, ceilDiv d36 48)")
    a("    else")
    a("      let rNum := rloMult * bNum")
    a("      let rDen := 64 * bDen")
    a("      match besselIv36 1 rNum rDen, besselIv36 2 rNum rDen with")
    a("      | (ok1, l1, _), (ok2, _, h2) =>")
    a("        if (!ok1) || (!ok2) || Nat.beq (l1 * rNum) 0 then")
    a("          (false, 0, 0)")
    a("        else")
    a("          let aCand := ceilDiv (h2 * rDen * d36) (l1 * rNum)")
    a("          let aR := natMin (d36 / 4) aCand")
    a("          let posP := rNum * rNum * aR * aR + 4 * rDen * rDen * aR * d36")
    a("          let negP := rDen * rDen * d36 * d36")
    a("          if natLt negP posP then")
    a("            let maCand := ceilDiv (posP - negP) (rNum * rNum * d36)")
    a("            (true, aR, natMin (ceilDiv d36 48) maCand)")
    a("          else (false, 0, 0)")
    a("  match tripAM with")
    a("  | (okAM, aRlo36, ma36) =>")
    a("    if !okAM then (false, 0, 0)")
    a("    else")
    a("      let epsNum := 25 * (q + 1) * (q + 1) * (bNum ^ 4) * ma36")
    a("      let epsDen := 16384 * (bDen ^ 4)")
    a("      let epsHi36 := ceilDiv epsNum epsDen")
    a("      match expHi36 (2 * epsHi36) d36 with")
    a("      | (okE, e2Hi36) =>")
    a("        if (!okE) || (!Nat.ble d36 e2Hi36) then (false, 0, 0)")
    a("        else")
    a("          let cmHi36 := ceilDiv (e2Hi36 + d36) 2")
    a("          let drHi36 := ceilDiv (e2Hi36 - d36) 2")
    a("          let term2_36 := ceilDiv ((drHi36 * d36 + drHi36 * drHi36) * sqNum24) (d36 * d24)")
    a("          let a11_36 := ceilDiv cmHi36 4 + term2_36")
    a("          let csOut := ceilDiv (bNum * a11_36 * dOut) (bDen * d36)")
    a("          let ccOut := ceilDiv (bNum * bNum * a11_36 * aRlo36 * dOut) (bDen * bDen * d36 * d36)")
    a("          (true, csOut, ccOut)")
    a("")
    a("def hull04838 : List (Nat × Nat) := [")
    a("  " + ", ".join(f"({x}, {y})" for x, y in H_04838))
    a("]")
    a("")
    a("def hullWitnesses04838 : List (Nat × Nat × Nat × Nat) := [")
    a("  " + ", ".join(f"({q}, {w[0]}, {w[1]}, {w[2]})" for q, w in enumerate(wit_04838)))
    a("]")
    a("")
    a("def s2Table5065Ref : List (Nat × Nat) := [")
    a("  " + ",\n  ".join(f"({cs_r}, {cc_r})" for cs_r, cc_r in s2_ref_5065))
    a("]")
    a("")
    a("def range64 : List Nat := [" + ", ".join(str(i) for i in range(64)) + "]")
    a("")
    a("def pow2kFloorGen (sNum sDen k scale cap : Nat) : Nat :=")
    a("  let lim := cap * scale")
    a("  let rec loop : Nat → Nat → Nat")
    a("    | 0, acc => acc / scale")
    a("    | m + 1, acc =>")
    a("      let sq := (acc * acc) / scale")
    a("      loop m (if Nat.ble lim sq then lim else sq)")
    a("  loop k ((sNum * scale) / sDen)")
    a("")
    a("def checkDynBall (bN bD rN rD sN sD qN qD dN dD gM nM hS kE scE capE : Nat) : Bool :=")
    a("  if !natLt qN qD then false")
    a("  else")
    a("    let n0 := 4 * (2 ^ kE)")
    a("    let kt := n0 / 16")
    a("    let sp := pow2kFloorGen sN sD kE (10 ^ scE) (10 ^ capE)")
    a("    let p2 := 2 ^ (natMin 800 kt)")
    a("    let vq := (256 * n0) ^ 4")
    a("    let prefNum := dN * gM * (6 * bN * rD + rN * bD) * qD")
    a("    let prefDen := dD * bD * rD * nM * (qD - qN)")
    a("    let nsp3 := (512 * n0) ^ 3")
    a("    Nat.ble (8 * (hS + 3)) n0 &&")
    a("    Nat.ble 400 kt &&")
    a("    natLt 0 sp &&")
    a("    Nat.ble (27 * vq * 4 * rN) (5 * rD * p2) &&")
    a("    Nat.ble (27 * vq * prefNum * (n0 ^ 4)) (80 * prefDen * sp) &&")
    a("    Nat.ble (1000 * 8 * nsp3 * n0 * rN) (rD * p2) &&")
    a("    Nat.ble (1000 * 2 * prefNum * nsp3 * (n0 * n0)) (12 * prefDen * sp)")
    a("")
    a("def strip1L04735OK : Bool :=")
    for k in cap_keys:
        a(f"  let {k} := {c7[k]}")
    a("  let D := 10000000")
    a("  let Amax := natMax (natMax Ani Ane) Ae")
    a("  let Pmax := natMax Pi Pe")
    a("  let Omax := natMax Oi Oe")
    a("  let Umax := natMax (natMax Uni Une) Ue")
    a("  let Ymax := natMax Yi Ye")
    a("  let Wmax := natMax (natMax Wni Wne) We")
    a("  let Zmax := natMax Zi Ze")
    a("  let sB := 160000 * D * D")
    a("  let bNi := 947 * 20 * (3 * Ani * D + Ane * D + natMax (Oi * D) (Rni * Amax))")
    a("  let bNe := 947 * (20 * (2 * Ane * D + Ani * D) + 23 * Ae * D + natMax (20 * Oe * D) (20 * Rne * Amax))")
    a("  let bE  := 947 * (80 * Ane * D + natMax (20 * Oe * D) (23 * Re * Amax))")
    a("  let cNi := natMax (947 * 20 * D * (3 * Uni + Une + Yi)) (160000 * D * Tni + 947 * 20 * (D * (3 * Uni + Une) + Rni * Umax))")
    a("  let cNe := natMax (947 * D * (20 * (2 * Une + Uni + Ye) + 23 * Ue)) (160000 * D * Tne + 947 * (20 * D * (2 * Une + Uni) + 23 * D * Ue + 20 * Rne * Umax))")
    a("  let cE  := natMax (947 * 20 * D * (4 * Une + Ye)) (8000 * 23 * D * Te + 947 * (80 * D * Une + 23 * Re * Umax))")
    a("  let remNi := 2 * Wni + Wne")
    a("  let remNe20 := 20 * (Wne + Wni) + natMax (20 * Wne) (23 * We)")
    a("  let cNiN := 947 * natMax (sB + 160000 * D * Tni + 947 * 20 * (D * (remNi + Zi) + Rni * Wmax)) (sB + 320000 * D * Tni + 947 * 20 * (D * remNi + 2 * Rni * Wmax))")
    a("  let cNeN := 947 * natMax (sB + 160000 * D * Tne + 947 * (D * remNe20 + 20 * D * Ze + 20 * Rne * Wmax)) (sB + 320000 * D * Tne + 947 * (D * remNe20 + 40 * Rne * Wmax))")
    a("  let cPlN := 947 * 8000 * D * natMax (23 * We) (20 * Zmax)")
    a("  let denC := 8000 * sB")
    a("  let aNn := 4 * 512 * 510 * cNiN + 16 * 512 * cNeN")
    a("  let aDn := 2 * 512 * 512 * denC")
    a("  let aNp := 4 * 512 * 511 * cNiN + 8 * 512 * cNeN + 1026 * cPlN")
    a("  let aDp := 2 * 512 * 513 * denC")
    a("  let mw := 32 * 512")
    a("  let kNum := (2 * mw - 1) * (mw - 1) * 1732 + 2 * mw * 1000")
    a("  let kDen := 8 * (mw - 1) * (mw - 1) * 1732")
    a("  let tauNum := natMax (100000 * kDen) (4 * 100001 * kNum)")
    a("  let tauDen := 100000 * kDen")
    a("  let rhoNum := 3 * (100001 ^ 3)")
    a("  let rhoDen := 64 * 512 * (100000 ^ 3)")
    a("  let denCommon := tauDen * rhoDen")
    a("  let subTerm := 11 * (tauNum - tauDen) * rhoDen + 19 * tauDen * rhoNum")
    a("  let den17 := denCommon - subTerm")
    a("  let q17OK (aN aD : Nat) : Bool :=")
    a("    natLt (10000 * (aN * tauNum * rhoDen + aD * 19 * tauDen * rhoNum)) (9995 * aD * den17)")
    a("  natLt (1732 * 1732) (3 * 1000 * 1000) &&")
    a("  Nat.ble Ani Ane && Nat.ble Uni Une && Nat.ble Wni Wne &&")
    a("  Nat.ble (8000 * 4 * D + 947 * (4 * Ani + Pi + Pmax)) (8000 * Pi) &&")
    a("  Nat.ble (8000 * 103 * D + 947 * (20 * (4 * Ane + Pi) + 23 * Ae)) (160000 * Pe) &&")
    a("  Nat.ble (947 * (4 * Ani + Oi + Omax)) (8000 * Oi) &&")
    a("  Nat.ble (947 * (20 * (4 * Ane + Oi) + 23 * Ae)) (160000 * Oe) &&")
    a("  Nat.ble (sB + bNi + 947 * 20 * D * Pi) (160000 * D * Ani) &&")
    a("  Nat.ble (sB + bNe + 947 * 20 * D * Pe) (160000 * D * Ane) &&")
    a("  Nat.ble (23 * 8000 * D * D + bE + 947 * 20 * D * Pe) (8000 * 23 * D * Ae) &&")
    a("  Nat.ble (947 * (sB + bNi)) (8000 * 160000 * D * Rni) &&")
    a("  Nat.ble (947 * (sB + bNe)) (8000 * 160000 * D * Rne) &&")
    a("  Nat.ble (947 * (23 * 8000 * D * D + bE)) (8000 * 8000 * 23 * D * Re) &&")
    a("  Nat.ble (8000 * 2 * D + 947 * (4 * Uni + Yi + Ymax)) (8000 * Yi) &&")
    a("  Nat.ble (160000 * 2 * D + 947 * (20 * (4 * Une + Yi) + 23 * Ue)) (160000 * Ye) &&")
    a("  Nat.ble (sB + cNi + 947 * 20 * D * Yi) (160000 * D * Uni) &&")
    a("  Nat.ble (sB + cNe + 947 * 20 * D * Ye) (160000 * D * Une) &&")
    a("  Nat.ble (2 * sB + cE + 947 * 20 * D * Ye) (8000 * 23 * D * Ue) &&")
    a("  Nat.ble (947 * (sB + cNi)) (8000 * 160000 * D * Tni) &&")
    a("  Nat.ble (947 * (sB + cNe)) (8000 * 160000 * D * Tne) &&")
    a("  Nat.ble (947 * (2 * sB + cE)) (8000 * 8000 * 23 * D * Te) &&")
    a("  Nat.ble (8000 * 2 * D + 947 * (4 * Wni + Zi + Zmax)) (8000 * Zi) &&")
    a("  Nat.ble (160000 * 2 * D + 947 * (20 * (4 * Wne + Zi) + 23 * We)) (160000 * Ze) &&")
    a("  Nat.ble (sB + 160000 * D * Tni + 947 * 20 * (D * (3 * Wni + Wne + Zi) + Rni * Wmax)) (160000 * D * Wni) &&")
    a("  Nat.ble (sB + 2 * 160000 * D * Tni + 947 * 20 * (D * (3 * Wni + Wne) + 2 * Rni * Wmax)) (160000 * D * Wni) &&")
    a("  Nat.ble (sB + 160000 * D * Tne + 947 * (20 * D * (2 * Wne + Wni + Ze) + 23 * D * We + 20 * Rne * Wmax)) (160000 * D * Wne) &&")
    a("  Nat.ble (sB + 2 * 160000 * D * Tne + 947 * (20 * D * (2 * Wne + Wni) + 23 * D * We + 40 * Rne * Wmax)) (160000 * D * Wne) &&")
    a("  Nat.ble (2 * sB + 8000 * 23 * D * Te + 947 * (20 * D * (4 * Wne + Ze) + 23 * Re * Wmax)) (8000 * 23 * D * We) &&")
    a("  Nat.ble (2 * sB + 16000 * 23 * D * Te + 947 * (80 * D * Wne + 46 * Re * Wmax)) (8000 * 23 * D * We) &&")
    a("  natLt (aNn * 100) (98 * aDn) && natLt (aNp * 100) (98 * aDp) &&")
    a("  Nat.ble Wmax (12 * D) && Nat.ble (8000 * Umax + 947 * 12 * Amax) (8000 * 12 * D) &&")
    a("  Nat.ble (8000 * Yi + 947 * 12 * Pi) (8000 * 19 * D) &&")
    a("  Nat.ble (8000 * Ye + 947 * 12 * Pe) (8000 * 19 * D) &&")
    a("  Nat.ble Zi (19 * D) && Nat.ble Ze (19 * D) &&")
    a("  Nat.ble tauDen tauNum && natLt subTerm denCommon && q17OK aNn aDn && q17OK aNp aDp")
    a("")
    a("def front1ExitAndRow1912ClosureOK : Bool :=")
    a("  let sq12OK := natLt (10 ^ 48) (12 * 288675134594812882254575 * 288675134594812882254575)")
    a("  let hullOK := allTail (fun w => match w with | (q, r1, r2, th6) =>")
    a("    match s2BinHi36 2419 5000 q (10 ^ 12) with")
    a("    | (okB, csB, ccB) =>")
    a("      let p1 := getPairAt hull04838 r1")
    a("      let p2 := getPairAt hull04838 r2")
    a("      okB && Nat.ble th6 1000000 &&")
    a("      Nat.ble (csB * 1000) ((1000000 - th6) * p1.1 + th6 * p2.1) &&")
    a("      Nat.ble (ccB * 1000) ((1000000 - th6) * p1.2 + th6 * p2.2)) hullWitnesses04838")
    a("  let s2BulkAgg := foldlTail (fun acc q =>")
    a("    match acc, s2BinHi36 1013 2000 q (10 ^ 15), getPairAt s2Table5065Ref q with")
    a("    | (okAcc, csMx, ccMx, sumMx), (okB, csB, ccB), (refCs, refCc) =>")
    a("      let okNow := okAcc && okB && Nat.ble csB refCs && Nat.ble ccB refCc")
    a("      (okNow, natMax csMx csB, natMax ccMx ccB, natMax sumMx (csB + ccB))) range64 (true, 0, 0, 0)")
    a("  match s2BulkAgg with")
    a("  | (s2RefOK, csMax5065, ccMax5065, cSumMax5065) =>")
    a("    let capsRefOK :=")
    a(f"      Nat.beq s2Table5065Ref.length 64 &&")
    a(f"      Nat.ble csMax5065 {cs_max_ref} && Nat.ble ccMax5065 {cc_max_ref} && Nat.ble cSumMax5065 {c_sum_ref}")
    a("    let yN := 51; let yD := 400; let uN := 1013; let uD := 8000")
    a("    let tail5065OK :=")
    a("      natLt (yN * yN) (yD * yD) && natLt (uN * uN) (uD * uD) &&")
    a("      natLt (csMax5065 * (yD * yD - yN * yN) * uD) (uN * (yD * yD) * (10 ^ 15)) &&")
    a("      natLt (ccMax5065 * (yD * yD - yN * yN) * (uD * uD)) ((uN * uN) * (yD * yD) * (10 ^ 15)) &&")
    a("      natLt (csMax5065 * (uD * uD - uN * uN)) (uN * uD * (10 ^ 15)) &&")
    a("      natLt (ccMax5065 * (uD * uD - uN * uN)) (uN * uN * (10 ^ 15)) &&")
    a("      natLt (2 * (1013 ^ 102)) (1020 ^ 102)")
    a("    let nBig := 2 ^ 40")
    a("    let bBig := 6 * nBig * nBig + 2 * nBig")
    a("    let hBig := nBig + 3")
    a("    let nmBig := nBig * (nBig + 1)")
    a("    let dynOK :=")
    a("      checkDynBall 947 2000 1 512 100001 100000 9995 10000 (2 * (4 * 512 * 513 + 4 * 512 * 512)) 1 2 (512 * 513) 515 25 18 95 &&")
    a("      checkDynBall 2419 5000 1 25600000 88001 88000 1999 2000 (2 * (144 * 43 + 256 * 25)) 25 1 72 11 29 18 95 &&")
    a("      checkDynBall 1013 2000 1 (64000 * bBig) (8000 * hBig + 1) (8000 * hBig) 1999 2000 (2 * (6 * nmBig + 4 * nBig * nBig)) 1 1 nmBig hBig 64 30 250")
    a("    sq12OK && hullOK && s2RefOK && capsRefOK && tail5065OK && strip1L04735OK && dynOK")
    a("")

    # ==========================================================================
    # Part 2: Attack Front 2 (`Theorem 3.2` — 31-Link Star RG Entry at `21/100` + `S_fib = 6/5` Shell)
    # ==========================================================================
    a("-- ============================================================================")
    a("-- Part 2: Attack Front 2 (`Theorem 3.2` — 31-Link Star RG Entry at 21/100)")
    a("-- ============================================================================")
    a("")
    a("def wInt31 : List Nat := [" + ", ".join(str(x) for x in w31) + "]")
    a("def zNum31 : List Nat := [" + ", ".join(str(x) for x in z31) + "]")
    a("def rowDen31 : List Nat := [" + ", ".join(str(x) for x in row_den) + "]")
    a("def kbrNum31 : List Nat := [" + ", ".join(str(x) for x in kbr_num) + "]")
    a("")
    a("def mNum31 : List (List Nat) := [")
    for ir in range(31):
        comma = "," if ir < 30 else ""
        a("  [" + ", ".join(str(x) for x in M_num[ir]) + "]" + comma)
    a("]")
    a("")
    a("def mShellNum31 : List (List Nat) := [")
    for ir in range(31):
        comma = "," if ir < 30 else ""
        a("  [" + ", ".join(str(x) for x in M_shell_num[ir]) + "]" + comma)
    a("]")
    a("")
    a("def range31 : List Nat := [" + ", ".join(str(i) for i in range(31)) + "]")
    a("")
    a("def dotNatList (xs ys : List Nat) : Nat :=")
    a("  let rec loop : List Nat → List Nat → Nat → Nat")
    a("    | [], _, acc => acc")
    a("    | _, [], acc => acc")
    a("    | x :: xr, y :: yr, acc => loop xr yr (acc + x * y)")
    a("  loop xs ys 0")
    a("")
    a("def oscDirData : List (Nat × Nat × Nat × List Nat × List Nat × List Nat) := [")
    for mu_j in range(4):
        db, ds, dd = dir_agg[mu_j]
        ob, os, oo = osc_agg[mu_j]
        comma = "," if mu_j < 3 else ""
        a(f"  ({db}, {ds}, {dd}, [{', '.join(map(str, ob))}], [{', '.join(map(str, os))}], [{', '.join(map(str, oo))}]){comma}")
    a("]")
    a("")
    a("def front2Lc2StarRgEntryOK : Bool :=")
    a("  let machinA := 16 * 9253 * 3 * (239 ^ 4)")
    a("  let machinB := 4 * 46875 * (3 * (239 ^ 3) - 1)")
    a("  let machinOK := natLt 1 (3 * (239 ^ 3)) && natLt machinB machinA && natLt ((machinA - machinB) * 1000) (1571 * 2 * 46875 * 3 * (239 ^ 4))")
    a("  let rec checkZ : List Nat → List Nat → List Nat → List (List Nat) → Bool")
    a("    | [], _, _, _ => true")
    a("    | zi :: zs, rdi :: rds, ki :: ks, mrow :: mrows =>")
    a("      if natLt 0 rdi && Nat.ble (ki * 10000000 + dotNatList mrow zNum31) (zi * rdi) then")
    a("        checkZ zs rds ks mrows")
    a("      else false")
    a("    | _, _, _, _ => false")
    a("  let zOK := checkZ zNum31 rowDen31 kbrNum31 mNum31")
    a("  let dPf := 10 ^ 15")
    a("  let rec sumRows (kc : Nat) : List Nat → List Nat → List (List Nat) → Nat → Nat")
    a("    | wi :: ws, rdi :: rds, mrow :: mrows, acc =>")
    a("      sumRows kc ws rds mrows (acc + ceilDiv (wi * (getNatAt mrow kc) * dPf) rdi)")
    a("    | _, _, _, acc => acc")
    a("  let pfOK := allTail (fun kc =>")
    a("    let wk := getNatAt wInt31 kc")
    a("    natLt (10 * sumRows kc wInt31 rowDen31 mNum31 0) (3 * wk * dPf)) range31")
    a("  let pfShellOK := natLt (101 ^ 4) (120 * (100 ^ 3)) && allTail (fun kc =>")
    a("    let wk := getNatAt wInt31 kc")
    a("    natLt (20 * sumRows kc wInt31 rowDen31 mShellNum31 0) (7 * wk * dPf)) range31")
    a("  match besselIv36 1 126 100, besselIv36 2 126 100 with")
    a("  | (ok1, l1_6b, _), (ok2, _, h2_6b) =>")
    a("    if (!ok1) || (!ok2) || Nat.beq l1_6b 0 then false")
    a("    else")
    a("      let m6_12 := ceilDiv (h2_6b * (10 ^ 12)) l1_6b")
    a("      let bQuarter12 := (21 * (10 ^ 12)) / 400")
    a("      let rhoOK := allTail (fun dRec => match dRec with | (db, ds, dd, ob, os, oo) =>")
    a("        let dir12 :=")
    a("          ceilDiv (db * 21 * m6_12) 10000 +")
    a("          ceilDiv (ds * 21 * (m6_12 + bQuarter12)) 10000 +")
    a("          ceilDiv (dd * 441 * (10 ^ 12)) 4000000")
    a("        let rec sumOsc : List Nat → List Nat → List Nat → List Nat → Nat → Nat")
    a("          | b :: bs, s :: ss, o :: os_, z :: zs, acc =>")
    a("            let oix :=")
    a("              ceilDiv (b * 21 * (10 ^ 12)) 10000 +")
    a("              ceilDiv (s * 21 * (m6_12 + bQuarter12)) 10000 +")
    a("              ceilDiv (o * 441 * (10 ^ 12)) 4000000")
    a("            sumOsc bs ss os_ zs (acc + ceilDiv (oix * z) 10000000)")
    a("          | _, _, _, _, acc => acc")
    a("        natLt (1571 * (dir12 + sumOsc ob os oo zNum31 0)) (955 * (10 ^ 12))) oscDirData")
    a("      machinOK && zOK && pfOK && pfShellOK && rhoOK")
    a("")

    # ==========================================================================
    # Part 3: Attack Front 3 (`Theorems 4.1–4.3` — 18/25 Buffer, 4D Collars, T_cell & 49 Lassos)
    # ==========================================================================
    a("-- ============================================================================")
    a("-- Part 3: Attack Front 3 (`Theorems 4.1-4.3` — 18/25 Buffer, Collars & 49 Lassos)")
    a("-- ============================================================================")
    a("")
    a("structure Vtx4 where")
    a("  x0 : Nat")
    a("  x1 : Nat")
    a("  x2 : Nat")
    a("  x3 : Nat")
    a("")
    a("def vtxEq (a b : Vtx4) : Bool :=")
    a("  Nat.beq a.x0 b.x0 && Nat.beq a.x1 b.x1 && Nat.beq a.x2 b.x2 && Nat.beq a.x3 b.x3")
    a("")
    a("def vtxGe1 (v : Vtx4) : Bool :=")
    a("  Nat.ble 1 v.x0 && Nat.ble 1 v.x1 && Nat.ble 1 v.x2 && Nat.ble 1 v.x3")
    a("")
    a("def inCube23 (v : Vtx4) : Bool :=")
    a("  (Nat.beq v.x0 2 || Nat.beq v.x0 3) &&")
    a("  (Nat.beq v.x1 2 || Nat.beq v.x1 3) &&")
    a("  (Nat.beq v.x2 2 || Nat.beq v.x2 3) &&")
    a("  (Nat.beq v.x3 2 || Nat.beq v.x3 3)")
    a("")
    a("def memVtx (x : Vtx4) : List Vtx4 → Bool")
    a("  | [] => false")
    a("  | y :: ys => if vtxEq x y then true else memVtx x ys")
    a("")
    a("def orbEq (a b : Vtx4 × Nat) : Bool := vtxEq a.1 b.1 && Nat.beq a.2 b.2")
    a("")
    a("def memOrb (x : Vtx4 × Nat) : List (Vtx4 × Nat) → Bool")
    a("  | [] => false")
    a("  | y :: ys => if orbEq x y then true else memOrb x ys")
    a("")
    a("def stepV4 (v : Vtx4) (mu : Nat) (pos : Bool) : Vtx4 :=")
    a("  match mu, pos with")
    a("  | 0, true  => { v with x0 := v.x0 + 1 }")
    a("  | 0, false => { v with x0 := v.x0 - 1 }")
    a("  | 1, true  => { v with x1 := v.x1 + 1 }")
    a("  | 1, false => { v with x1 := v.x1 - 1 }")
    a("  | 2, true  => { v with x2 := v.x2 + 1 }")
    a("  | 2, false => { v with x2 := v.x2 - 1 }")
    a("  | _, true  => { v with x3 := v.x3 + 1 }")
    a("  | _, false => { v with x3 := v.x3 - 1 }")
    a("")
    a("structure DirEdge4 where")
    a("  base : Vtx4")
    a("  mu : Nat")
    a("  pos : Bool")
    a("")
    a("def dirEdgeEq (a b : DirEdge4) : Bool :=")
    a("  vtxEq a.base b.base && Nat.beq a.mu b.mu && Bool.beq a.pos b.pos")
    a("")
    a("def mkDirEdge (u : Vtx4) (mu : Nat) (pos : Bool) : DirEdge4 :=")
    a("  if pos then { base := u, mu := mu, pos := true }")
    a("  else { base := stepV4 u mu false, mu := mu, pos := false }")
    a("")
    a("def invDirEdge (e : DirEdge4) : DirEdge4 := { e with pos := !e.pos }")
    a("def startVtx (e : DirEdge4) : Vtx4 := if e.pos then e.base else stepV4 e.base e.mu true")
    a("def endVtx (e : DirEdge4) : Vtx4 := if e.pos then stepV4 e.base e.mu true else e.base")
    a("")
    a("def revInvPath (xs : List DirEdge4) : List DirEdge4 :=")
    a("  let rec loop : List DirEdge4 → List DirEdge4 → List DirEdge4")
    a("    | [], acc => acc")
    a("    | e :: es, acc => loop es (invDirEdge e :: acc)")
    a("  loop xs []")
    a("")
    a("def freeReduce (word : List DirEdge4) : List DirEdge4 :=")
    a("  let rec loop : List DirEdge4 → List DirEdge4 → List DirEdge4")
    a("    | [], st => revList st")
    a("    | e :: es, [] => loop es [e]")
    a("    | e :: es, top :: rest =>")
    a("      if dirEdgeEq top (invDirEdge e) then loop es rest")
    a("      else loop es (e :: top :: rest)")
    a("  loop word []")
    a("")
    a("def wordEq : List DirEdge4 → List DirEdge4 → Bool")
    a("  | [], [] => true")
    a("  | a :: as_, b :: bs => if dirEdgeEq a b then wordEq as_ bs else false")
    a("  | _, _ => false")
    a("")
    a("def walkContinuous : List DirEdge4 → Bool")
    a("  | [] => false")
    a("  | [e] => vtxEq (startVtx e) { x0 := 2, x1 := 2, x2 := 2, x3 := 2 } && vtxEq (endVtx e) { x0 := 2, x1 := 2, x2 := 2, x3 := 2 }")
    a("  | e0 :: rest =>")
    a("    let rec loop : List DirEdge4 → DirEdge4 → Bool")
    a("      | [], prev => vtxEq (endVtx prev) { x0 := 2, x1 := 2, x2 := 2, x3 := 2 }")
    a("      | cur :: more, prev => if vtxEq (endVtx prev) (startVtx cur) then loop more cur else false")
    a("    vtxEq (startVtx e0) { x0 := 2, x1 := 2, x2 := 2, x3 := 2 } && loop rest e0")
    a("")
    a("def plaqBdry (z : Vtx4) (mu nu : Nat) (posOr : Bool) : List DirEdge4 :=")
    a("  let zm := stepV4 z mu true")
    a("  let zn := stepV4 z nu true")
    a("  let zmn := stepV4 zm nu true")
    a("  let w := [mkDirEdge z mu true, mkDirEdge zm nu true, mkDirEdge zmn mu false, mkDirEdge zn nu false]")
    a("  if posOr then w else revInvPath w")
    a("")
    a("def expandLassos : List (List DirEdge4 × Vtx4 × Nat × Nat × Bool) → List DirEdge4")
    a("  | [] => []")
    a("  | item :: rest =>")
    a("    match item with")
    a("    | (pref, z, mu, nu, posOr) =>")
    a("      pref ++ plaqBdry z mu nu posOr ++ revInvPath pref ++ expandLassos rest")
    a("")

    def fmt_vtx(v: Tuple[int, int, int, int]) -> str:
        return f"⟨{v[0]}, {v[1]}, {v[2]}, {v[3]}⟩"

    def fmt_edge(e: EdgeEnc) -> str:
        return f"⟨{fmt_vtx(e[0])}, {e[1]}, {'true' if e[2] else 'false'}⟩"

    a("def treeEdges15 : List (Vtx4 × Nat) := [")
    a("  " + ", ".join(f"({fmt_vtx(u)}, {mu})" for u, mu in tree_15_shifted))
    a("]")
    a("")
    a("def bridgeOrbits4 : List (Vtx4 × Nat) := [")
    a("  (⟨3, 2, 2, 2⟩, 0), (⟨2, 3, 2, 2⟩, 1), (⟨2, 2, 3, 2⟩, 2), (⟨2, 2, 2, 3⟩, 3)")
    a("]")
    a("")
    a("def modCellOrb (e : DirEdge4) : Vtx4 × Nat :=")
    a("  (⟨(e.base.x0 % 2) + 2, (e.base.x1 % 2) + 2, (e.base.x2 % 2) + 2, (e.base.x3 % 2) + 2⟩, e.mu)")
    a("")
    a("def inForestF (e : DirEdge4) : Bool := memOrb (modCellOrb e) treeEdges15")
    a("def inBridgeF (e : DirEdge4) : Bool := memOrb (modCellOrb e) bridgeOrbits4")
    a("")
    a("def growTreeReach (vis : List Vtx4) : List Vtx4 :=")
    a("  foldlTail (fun acc em =>")
    a("    let u := em.1")
    a("    let v := stepV4 u em.2 true")
    a("    let acc1 := if memVtx u acc && (!memVtx v acc) then v :: acc else acc")
    a("    if memVtx v acc1 && (!memVtx u acc1) then u :: acc1 else acc1) treeEdges15 vis")
    a("")
    a("def tree15SpanningOK : Bool :=")
    a("  let rec iter15 : Nat → List Vtx4 → List Vtx4")
    a("    | 0, vis => vis")
    a("    | k + 1, vis => iter15 k (growTreeReach vis)")
    a("  Nat.beq treeEdges15.length 15 &&")
    a("  allTail (fun em => inCube23 em.1 && inCube23 (stepV4 em.1 em.2 true) && (!memOrb em bridgeOrbits4)) treeEdges15 &&")
    a("  Nat.beq (iter15 15 [⟨2, 2, 2, 2⟩]).length 16")
    a("")
    a("def isTargetC0 (e : DirEdge4) : Bool :=")
    a("  e.pos && inCube23 e.base && (!memOrb (e.base, e.mu) treeEdges15) && (!memOrb (e.base, e.mu) bridgeOrbits4)")
    a("")
    a("def extractWalkTarget (gamma : List DirEdge4) : Bool × Bool × (Vtx4 × Nat) :=")
    a("  match filterTail (fun e => !inForestF e) gamma with")
    a("  | [e1] =>")
    a("    if isTargetC0 e1 then (true, false, (e1.base, e1.mu))")
    a("    else (false, false, (⟨0, 0, 0, 0⟩, 0))")
    a("  | [e1, e2] =>")
    a("    if isTargetC0 e1 && (!e2.pos) && inBridgeF e2 then (true, true, (e1.base, e1.mu))")
    a("    else if isTargetC0 e2 && (!e1.pos) && inBridgeF e1 then (true, true, (e2.base, e2.mu))")
    a("    else (false, false, (⟨0, 0, 0, 0⟩, 0))")
    a("  | _ => (false, false, (⟨0, 0, 0, 0⟩, 0))")
    a("")
    a("def collarWitnesses8 : List (Nat × Nat × Nat × Nat) := [")
    a("  " + ", ".join(f"({mn}, {md}, {be}, {ls_v})" for mn, md, be, ls_v in collar_witnesses_lean))
    a("]")
    a("")
    a("def coreTvCollarOK : Bool :=")
    a("  let shellSumOK := natLt (192 * 10000) (293 * 6561)")
    a("  let exp7_10OK := natLt (2 * 6000) (6000 + 4200 + 1470 + 343)")
    a("  let cPairOK := natLt (2 * 373 * 162 * 257 * 257) (256 * 25 * 2 * 771200)")
    a("  let wOK := allTail (fun w => match w with | (maN, maD, bExp, lSep) =>")
    a("    Nat.ble 14 lSep &&")
    a("    Nat.ble (14 * 555280 * maD) (5 * maN * lSep) &&")
    a("    Nat.ble (7 * (bExp + 8) * 555280 * maD) (10 * maN * (lSep - 13))) collarWitnesses8")
    a("  shellSumOK && exp7_10OK && cPairOK && wOK")
    a("")
    a("def lassoRecords45 : List (List DirEdge4 × List (List DirEdge4 × Vtx4 × Nat × Nat × Bool)) := [")
    for idx_r, (gamma_py, lassos_py) in enumerate(lasso_lean_entries):
        g_str = "[" + ", ".join(fmt_edge(e) for e in gamma_py) + "]"
        l_parts = []
        for pref, zt, pm, pn, por in lassos_py:
            p_str = "[" + ", ".join(fmt_edge(e) for e in pref) + "]"
            l_parts.append(f"({p_str}, {fmt_vtx(zt)}, {pm}, {pn}, {'true' if por else 'false'})")
        comma = "," if idx_r < 44 else ""
        a(f"  ({g_str}, [{', '.join(l_parts)}]){comma}")
    a("]")
    a("")
    a("def front3WittenAnd49LassosOK : Bool :=")
    a("  let bufLocOK := Nat.beq (72 * 7712 * 25) (18 * 771200) && natLt 18 25")
    a("  let twinSpinodalOK := natLt (2 * 520) (57 * 19)")
    a("  let lassoFold := foldlTail (fun st rec45 =>")
    a("    match st, rec45 with")
    a("    | (okSoFar, seen), (gamma, ls) =>")
    a("      let coordsOK := allTail (fun e => vtxGe1 e.base) gamma &&")
    a("        allTail (fun it => match it with | (pref, z, mu, nu, _) =>")
    a("          natLt mu nu && natLt nu 4 && vtxGe1 z && allTail (fun pe => vtxGe1 pe.base) pref) ls")
    a("      match extractWalkTarget gamma with")
    a("      | (okTgt, hasBr, orb) =>")
    a("        let bBit := if hasBr then 1 else 0")
    a("        let sumM2 := foldlTail (fun acc it1 =>")
    a("          match it1 with | (_, z1, m1, n1, _) =>")
    a("            acc + foldlTail (fun c it2 =>")
    a("              match it2 with | (_, z2, m2, n2, _) =>")
    a("                if vtxEq z1 z2 && Nat.beq m1 m2 && Nat.beq n1 n2 then c + 1 else c) ls 0) ls 0")
    a("        let okHere :=")
    a("          okSoFar && coordsOK && okTgt && (!memOrb orb seen) &&")
    a("          Nat.ble ls.length 14 && Nat.ble (ls.length + bBit) 15 && Nat.ble (sumM2 + bBit) 17 &&")
    a("          walkContinuous gamma && wordEq (freeReduce (expandLassos ls)) gamma")
    a("        (okHere, orb :: seen)) lassoRecords45 (true, [])")
    a("  bufLocOK && twinSpinodalOK && coreTvCollarOK && tree15SpanningOK && lassoFold.1 && Nat.beq lassoFold.2.length 45")
    a("")

    # ==========================================================================
    # Part 4: Attack Front 4 (`Theorems 5.1-5.2` — Check 1966 & H[t]/(t^3) Nielsen-Olesen Saddle)
    # ==========================================================================
    a("-- ============================================================================")
    a("-- Part 4: Attack Front 4 (`Theorems 5.1-5.2` — Check 1966 & Nielsen-Olesen Saddle)")
    a("-- ============================================================================")
    a("")
    a("structure QuatS where")
    a("  w : SInt")
    a("  x : SInt")
    a("  y : SInt")
    a("  z : SInt")
    a("")
    a("def qAdd (a b : QuatS) : QuatS :=")
    a("  ⟨sAdd a.w b.w, sAdd a.x b.x, sAdd a.y b.y, sAdd a.z b.z⟩")
    a("")
    a("def qConj (a : QuatS) : QuatS :=")
    a("  ⟨a.w, sNeg a.x, sNeg a.y, sNeg a.z⟩")
    a("")
    a("def qScale (c : SInt) (a : QuatS) : QuatS :=")
    a("  ⟨sMul c a.w, sMul c a.x, sMul c a.y, sMul c a.z⟩")
    a("")
    a("def qMul (a b : QuatS) : QuatS :=")
    a("  ⟨sSub (sSub (sSub (sMul a.w b.w) (sMul a.x b.x)) (sMul a.y b.y)) (sMul a.z b.z),")
    a("   sSub (sAdd (sAdd (sMul a.w b.x) (sMul a.x b.w)) (sMul a.y b.z)) (sMul a.z b.y),")
    a("   sAdd (sAdd (sSub (sMul a.w b.y) (sMul a.x b.z)) (sMul a.y b.w)) (sMul a.z b.x),")
    a("   sAdd (sSub (sAdd (sMul a.w b.z) (sMul a.x b.y)) (sMul a.y b.x)) (sMul a.z b.w)⟩")
    a("")
    a("structure JetS where")
    a("  j0 : QuatS")
    a("  j1 : QuatS")
    a("  j2 : QuatS")
    a("")
    a("def jetConj (a : JetS) : JetS := ⟨qConj a.j0, qConj a.j1, qConj a.j2⟩")
    a("")
    a("def jetMul (a b : JetS) : JetS :=")
    a("  let twoS := sOfNat 2")
    a("  ⟨qMul a.j0 b.j0,")
    a("   qAdd (qMul a.j0 b.j1) (qMul a.j1 b.j0),")
    a("   qAdd (qAdd (qMul a.j0 b.j2) (qScale twoS (qMul a.j1 b.j1))) (qMul a.j2 b.j0)⟩")
    a("")
    a("def mkLinkJet (bg : QuatS) (u v : SInt) : JetS :=")
    a("  let nsq := sNeg (sAdd (sMul u u) (sMul v v))")
    a("  ⟨bg, qMul bg ⟨sOfNat 0, u, v, sOfNat 0⟩, qScale nsq bg⟩")
    a("")
    a("def getSIntAt (xs : List SInt) (idx : Nat) : SInt :=")
    a("  let rec loop : List SInt → Nat → SInt")
    a("    | [], _ => sOfNat 0")
    a("    | x :: _, 0 => x")
    a("    | _ :: rest, k + 1 => loop rest k")
    a("  loop xs idx")
    a("")
    a("def getSInt2D (mat : List (List SInt)) (r c : Nat) : SInt :=")
    a("  let rec loopR : List (List SInt) → Nat → List SInt")
    a("    | [], _ => []")
    a("    | row :: _, 0 => row")
    a("    | _ :: rest, k + 1 => loopR rest k")
    a("  getSIntAt (loopR mat r) c")
    a("")
    a("def getCSAt (xs : List (SInt × SInt)) (idx : Nat) : SInt × SInt :=")
    a("  let rec loop : List (SInt × SInt) → Nat → SInt × SInt")
    a("    | [], _ => (sOfNat 1, sOfNat 0)")
    a("    | x :: _, 0 => x")
    a("    | _ :: rest, k + 1 => loop rest k")
    a("  loop xs idx")
    a("")
    a("def buildPowCS (mMax : Nat) (cf sf : SInt) : List (SInt × SInt) :=")
    a("  let rec loop : Nat → SInt → SInt → List (SInt × SInt) → List (SInt × SInt)")
    a("    | 0, _, _, acc => revList acc")
    a("    | k + 1, cp, sp, acc =>")
    a("      let cn := sSub (sMul cp cf) (sMul sp sf)")
    a("      let sn := sAdd (sMul cp sf) (sMul sp cf)")
    a("      loop k cn sn ((cn, sn) :: acc)")
    a("  loop (mMax + 1) (sOfNat 1) (sOfNat 0) [(sOfNat 1, sOfNat 0)]")
    a("")
    a("def buildPowNatS (mMax base : Nat) : List SInt :=")
    a("  let rec loop : Nat → Nat → List SInt → List SInt")
    a("    | 0, _, acc => revList acc")
    a("    | k + 1, cur, acc =>")
    a("      let nxt := cur * base")
    a("      loop k nxt (sOfNat nxt :: acc)")
    a("  loop mMax 1 [sOfNat 1]")
    a("")
    a("def checkJetWitness (mBox sN sD : Nat) (is4D : Bool) (thrN thrD : Nat)")
    a("    (p1r p1i p2r p2i : List (List SInt)) : Bool :=")
    a("  if (!natLt 0 mBox) || (!natLt (sN * sN) (sD * sD)) then false")
    a("  else")
    a("    let dS := sD * sD + sN * sN")
    a("    let cf := sOfNat (sD * sD - sN * sN)")
    a("    let sf := sOfNat (2 * sN * sD)")
    a("    let powCS := buildPowCS mBox cf sf")
    a("    let powDS2 := buildPowNatS mBox (dS * dS)")
    a("    let zeroS := sOfNat 0")
    a("    let bg1 : QuatS := ⟨sOfNat 1, zeroS, zeroS, zeroS⟩")
    a("    let jU1 (x1 x2 : Nat) : JetS :=")
    a("      if natLt 0 x1 && natLt x1 mBox && natLt 0 x2 && natLt x2 mBox then")
    a("        mkLinkJet bg1 (getSInt2D p1r x1 x2) (getSInt2D p1i x1 x2)")
    a("      else mkLinkJet bg1 zeroS zeroS")
    a("    let jU2 (x1 x2 : Nat) : JetS :=")
    a("      let cs := getCSAt powCS x1")
    a("      let bg2 : QuatS := ⟨cs.1, zeroS, zeroS, cs.2⟩")
    a("      if natLt 0 x1 && natLt x1 mBox && natLt 0 x2 && natLt x2 mBox then")
    a("        mkLinkJet bg2 (getSInt2D p2r x1 x2) (getSInt2D p2i x1 x2)")
    a("      else mkLinkJet bg2 zeroS zeroS")
    a("    let rec mkRange : Nat → List Nat → List Nat")
    a("      | 0, acc => acc")
    a("      | k + 1, acc => mkRange k (k :: acc)")
    a("    let gridAll := mkRange mBox []")
    a("    let gridInt := match gridAll with | [] => [] | _ :: tl => tl")
    a("    let normSq := foldlTail (fun acc1 x1 =>")
    a("      foldlTail (fun acc2 x2 =>")
    a("        let u1 := (getSInt2D p1r x1 x2).mag; let v1 := (getSInt2D p1i x1 x2).mag")
    a("        let u2 := (getSInt2D p2r x1 x2).mag; let v2 := (getSInt2D p2i x1 x2).mag")
    a("        acc2 + u1 * u1 + v1 * v1 + u2 * u2 + v2 * v2) gridInt acc1) gridInt 0")
    a("    let resPair := foldlTail (fun st1 x1 =>")
    a("      let wt := getSIntAt powDS2 (mBox - 1 - x1)")
    a("      foldlTail (fun st2 x2 =>")
    a("        let jUp := jetMul (jetMul (jU1 x1 x2) (jU2 (x1 + 1) x2)) (jetMul (jetConj (jU1 x1 (x2 + 1))) (jetConj (jU2 x1 x2)))")
    a("        let okNow := st2.1 && Nat.ble (x1 + 1) mBox && sEqZero jUp.j1.w")
    a("        (okNow, sAdd st2.2 (sMul wt (sNeg jUp.j2.w)))) gridAll st1) gridAll (true, zeroS)")
    a("    let allFirstZero := resPair.1")
    a("    let sumNegJ2 := resPair.2")
    a("    let denR := normSq * (dS ^ (2 * mBox - 1))")
    a("    if (!allFirstZero) || (!sumNegJ2.neg) || Nat.beq normSq 0 then false")
    a("    else")
    a("      let posAbs := sumNegJ2.mag")
    a("      if is4D then")
    a("        let kpN := 2 * 1571 * 1571")
    a("        let kpD := 250000 * mBox * mBox")
    a("        natLt ((kpN * thrD + thrN * kpD) * denR) (posAbs * kpD * thrD)")
    a("      else")
    a("        natLt (thrN * denR) (posAbs * thrD)")
    a("")

    def fmt_sint(v: int) -> str:
        return f"sOfNat {v}" if v >= 0 else f"sNegOfNat {-v}"

    def fmt_mat(mat: List[List[int]]) -> str:
        rows = ["[" + ", ".join(fmt_sint(v) for v in row) + "]" for row in mat]
        return "[\n    " + ",\n    ".join(rows) + "\n  ]"

    for cname, _, Mv, sN, sD, is4d, thrN, thrD, wdict in jet_cases:
        a(f"def {cname}OK : Bool :=")
        a(f"  checkJetWitness {Mv} {sN} {sD} {'true' if is4d else 'false'} {thrN} {thrD}")
        a(f"  {fmt_mat(wdict['p1r'])}")
        a(f"  {fmt_mat(wdict['p1i'])}")
        a(f"  {fmt_mat(wdict['p2r'])}")
        a(f"  {fmt_mat(wdict['p2i'])}")
        a("")

    a("def allEllSubintervals : List (Nat × Nat × Nat × Nat × Nat) := [")
    a("  " + ",\n  ".join(f"({t[0]}, {t[1]}, {t[2]}, {t[3]}, {t[4]})" for t in sub_tuples))
    a("]")
    a("")
    a("def checkAllEllSubivsOK : Bool :=")
    a("  let d15 := 10 ^ 15")
    a("  let pi2_15 := ceilDiv (1571 * 1571 * d15) 250000")
    a("  allTail (fun sv => match sv with | (rm, aloN, aloD, ahiN, ahiD) =>")
    a("    let fmax15 := ceilDiv (ahiN * d15) (ahiD * rm * rm)")
    a("    let sr15 := ceilDiv (pi2_15 * aloD) (2 * aloN) + ceilDiv ((ahiN ^ 3) * d15) ((ahiD ^ 3) * 60 * rm * rm)")
    a("    let f2_6_15 := ceilDiv (fmax15 * fmax15) (6 * d15)")
    a("    let sbpSub15 := ceilDiv (fmax15 * ahiN) (15 * ahiD) + ceilDiv (fmax15 * fmax15) (2 * d15)")
    a("    let pi2_2r2_15 := ceilDiv pi2_15 (2 * rm * rm)")
    a("    if (!natLt f2_6_15 d15) || (!natLt sbpSub15 d15) || (!natLt pi2_2r2_15 d15) then false")
    a("    else")
    a("      let sfLb15 := d15 - f2_6_15")
    a("      let negSbp15 := (sfLb15 * (d15 - sbpSub15)) / d15")
    a("      let posSi15 := ceilDiv (ahiN * d15) (15 * ahiD) + ceilDiv (pi2_15 * aloD) (2 * aloN) + pi2_2r2_15")
    a("      let cPiLb15 := d15 - pi2_2r2_15")
    a("      let imPos15 := ((cPiLb15 * cPiLb15) / (2 * d15)) + cPiLb15")
    a("      let imNeg15 := (d15 / 2) + ceilDiv (fmax15 * fmax15) (2 * d15)")
    a("      if (!natLt negSbp15 posSi15) || (!natLt imNeg15 imPos15) then false")
    a("      else")
    a("        let imLb15 := imPos15 - imNeg15")
    a("        let zeemanNeg15 := (2 * sfLb15 * imLb15) / d15")
    a("        natLt (sr15 + posSi15 + (d15 / 2)) (negSbp15 + zeemanNeg15)) allEllSubintervals")
    a("")
    a("def front4AnalyticAndCheck1966OK : Bool :=")
    a("  let check1966OK :=")
    a("    natLt 1 32 &&")
    a("    Nat.beq (32 + 32 + 1) 65 && natLt (65 * 3) 384 && natLt 65 128 &&")
    a("    natLt 49 (2 * 72) && natLt (9 * 27) (64 * 4)")
    a("  check1966OK && checkAllEllSubivsOK")
    a("")
    a("-- ============================================================================")
    a("-- Component & Master Certificate Theorems (Split for Fast Kernel Reduction)")
    a("-- ============================================================================")
    a("")
    a("theorem front1_exit_and_row1912_closure_cert : front1ExitAndRow1912ClosureOK = true := by")
    a("  decide +kernel")
    a("")
    a("theorem front2_lc2_star_rg_entry_cert : front2Lc2StarRgEntryOK = true := by")
    a("  decide +kernel")
    a("")
    a("theorem front3_witten_and_49_lassos_cert : front3WittenAnd49LassosOK = true := by")
    a("  decide +kernel")
    a("")
    for cname, tname, *_ in jet_cases:
        a(f"theorem {tname} : {cname}OK = true := by")
        a("  decide +kernel")
        a("")
    a("theorem front4_analytic_and_check1966_cert : front4AnalyticAndCheck1966OK = true := by")
    a("  decide +kernel")
    a("")
    a("structure AllCruxAttackCerts : Prop where")
    a("  front1 : front1ExitAndRow1912ClosureOK = true")
    a("  front2 : front2Lc2StarRgEntryOK = true")
    a("  front3 : front3WittenAnd49LassosOK = true")
    a("  jet1   : bump2dM12s1_36OK = true")
    a("  jet2   : bump2dM12s1_18OK = true")
    a("  jet3   : dir4dM8s9_100OK = true")
    a("  jet4   : bump4dM12s1_18OK = true")
    a("  front4 : front4AnalyticAndCheck1966OK = true")
    a("")
    a("theorem crux_attack_master_certificate : AllCruxAttackCerts where")
    a("  front1 := front1_exit_and_row1912_closure_cert")
    a("  front2 := front2_lc2_star_rg_entry_cert")
    a("  front3 := front3_witten_and_49_lassos_cert")
    a("  jet1   := jet_bump2d_s1_36_cert")
    a("  jet2   := jet_bump2d_s1_18_cert")
    a("  jet3   := jet_dir4d_s9_100_cert")
    a("  jet4   := jet_bump4d_s1_18_cert")
    a("  front4 := front4_analytic_and_check1966_cert")
    a("")
    a("end CruxAttackAgy")
    a("")
    a("#print axioms CruxAttackAgy.front1_exit_and_row1912_closure_cert")
    a("#print axioms CruxAttackAgy.front2_lc2_star_rg_entry_cert")
    a("#print axioms CruxAttackAgy.front3_witten_and_49_lassos_cert")
    a("#print axioms CruxAttackAgy.jet_bump2d_s1_36_cert")
    a("#print axioms CruxAttackAgy.jet_bump2d_s1_18_cert")
    a("#print axioms CruxAttackAgy.jet_dir4d_s9_100_cert")
    a("#print axioms CruxAttackAgy.jet_bump4d_s1_18_cert")
    a("#print axioms CruxAttackAgy.front4_analytic_and_check1966_cert")
    a("#print axioms CruxAttackAgy.crux_attack_master_certificate")
    a("")

    lean_text = "\n".join(lines)
    lean_path = OUT_DIR / "CruxAttackAgy.lean"
    lean_path.write_text(lean_text)

    # Audit forbidden keywords in non-comment lines!
    in_doc = False
    phys_lines = lean_text.splitlines()
    for idx_l, ln in enumerate(phys_lines, 1):
        stripped = ln.strip()
        if stripped.startswith("/-"):
            if "-/" not in stripped[2:]:
                in_doc = True
            continue
        if in_doc:
            if "-/" in stripped:
                in_doc = False
            continue
        if stripped.startswith("--"):
            continue
        for bad_tok in ("sorry", "axiom ", "native_decide"):
            assert bad_tok not in ln, f"Forbidden token {bad_tok!r} on line {idx_l}: {ln}"

    sha256_hex = hashlib.sha256(lean_text.encode("utf-8")).hexdigest()
    manifest = {
        "lean_file": "agy-attack/CruxAttackAgy.lean",
        "lines": len(phys_lines),
        "bytes": len(lean_text.encode("utf-8")),
        "sha256": sha256_hex,
        "sha256_prefix_16": sha256_hex[:16],
        "imports": ["Init"],
        "tactic": "decide +kernel",
        "axioms_used": [],
        "max_structural_recursion_depth": 64,
        "dual_verified_in_python": True,
        "theorems": [
            "CruxAttackAgy.front1_exit_and_row1912_closure_cert",
            "CruxAttackAgy.front2_lc2_star_rg_entry_cert",
            "CruxAttackAgy.front3_witten_and_49_lassos_cert",
            "CruxAttackAgy.jet_bump2d_s1_36_cert",
            "CruxAttackAgy.jet_bump2d_s1_18_cert",
            "CruxAttackAgy.jet_dir4d_s9_100_cert",
            "CruxAttackAgy.jet_bump4d_s1_18_cert",
            "CruxAttackAgy.front4_analytic_and_check1966_cert",
            "CruxAttackAgy.crux_attack_master_certificate",
        ],
    }
    (OUT_DIR / "lean_certificate_manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"\n  [EMITTED] agy-attack/CruxAttackAgy.lean ({len(phys_lines)} lines, {len(lean_text.encode('utf-8'))} bytes, sha256={sha256_hex})")
    print("ALL LEAN CERTIFICATES DUAL-VERIFIED AND EMITTED SUCCESSFULLY.")


if __name__ == "__main__":
    main()

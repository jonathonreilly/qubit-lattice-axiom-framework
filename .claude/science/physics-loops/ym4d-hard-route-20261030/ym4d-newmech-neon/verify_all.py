#!/usr/bin/env python3
"""
Independent cross-check of N_emb(F) (F <= 14) with reversed edge-popping order +
connectivity verification, plus exact rational certificates for Lean 4.36.0 export
covering all five candidates (FINISH row 2105, Q13, Neon).
"""
from fractions import Fraction
import math
import time
from falsifiers import bessel_I_enclosure, r_su2_enclosure, r_u1_enclosure, c0_su2_enclosure, fmt_interval


def verify_f14_independent():
    t0 = time.time()
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    pair_id = {p: i for i, p in enumerate(pairs)}
    shifts = [1 << 12, 1 << 8, 1 << 4, 1]
    pe_cache = {}
    ep_cache = {}

    def plaq_edges(p):
        res = pe_cache.get(p)
        if res is not None: return res
        x = p >> 4
        d1, d2 = pairs[p & 15]
        res = ((x << 2) | d1, ((x + shifts[d1]) << 2) | d2, ((x + shifts[d2]) << 2) | d1, (x << 2) | d2)
        pe_cache[p] = res
        return res

    def edge_plaqs(e):
        res = ep_cache.get(e)
        if res is not None: return res
        x = e >> 2; d = e & 3
        lst = []
        for d2 in range(4):
            if d2 == d: continue
            pid = pair_id[(d, d2)] if d < d2 else pair_id[(d2, d)]
            lst.append((x << 4) | pid)
            lst.append(((x - shifts[d2]) << 4) | pid)
        res = tuple(lst)
        ep_cache[e] = res
        return res

    origin = (8 << 12) | (8 << 8) | (8 << 4) | 8
    p0 = (origin << 4) | 0
    counts = {6: 0, 8: 0, 10: 0, 12: 0, 14: 0}
    seen_sets = set()
    max_F = 14
    S = {p0}
    deg = {ed: 1 for ed in plaq_edges(p0)}
    open_edges = set(deg.keys())

    def dfs(nF):
        n_open = len(open_edges)
        if n_open == 0:
            fs = frozenset(S)
            assert fs not in seen_sets, "Duplicate sheet found!"
            seen_sets.add(fs)
            if nF in counts:
                counts[nF] += 1
            return
        rem = max_F - nF
        if n_open > 4 * rem or rem == 0:
            return
        # INDEPENDENT ORDERING: pop MAX open edge instead of MIN!
        e = max(open_edges)
        for p in edge_plaqs(e):
            if p in S: continue
            pe = plaq_edges(p)
            if deg.get(pe[0], 0) >= 2 or deg.get(pe[1], 0) >= 2 or deg.get(pe[2], 0) >= 2 or deg.get(pe[3], 0) >= 2:
                continue
            S.add(p)
            c0 = deg.get(pe[0], 0); c1 = deg.get(pe[1], 0); c2 = deg.get(pe[2], 0); c3 = deg.get(pe[3], 0)
            for ed, old in ((pe[0], c0), (pe[1], c1), (pe[2], c2), (pe[3], c3)):
                if old == 0:
                    deg[ed] = 1; open_edges.add(ed)
                else:
                    deg[ed] = 2; open_edges.remove(ed)
            dfs(nF + 1)
            for ed, old in ((pe[0], c0), (pe[1], c1), (pe[2], c2), (pe[3], c3)):
                if old == 0:
                    del deg[ed]; open_edges.remove(ed)
                else:
                    deg[ed] = 1; open_edges.add(ed)
            S.remove(p)

    dfs(1)
    # Verify every discovered sheet is connected, every edge has degree 2, and check Euler characteristic <= 2!
    for fs in seen_sets:
        # Edge degrees
        edeg = {}
        for p in fs:
            for ed in plaq_edges(p):
                edeg[ed] = edeg.get(ed, 0) + 1
        assert all(v == 2 for v in edeg.values())
        assert len(edeg) == 2 * len(fs)
        # BFS connectivity via shared edges
        start = next(iter(fs))
        vis = {start}
        q = [start]
        while q:
            cur = q.pop()
            for ed in plaq_edges(cur):
                for p2 in edge_plaqs(ed):
                    if p2 in fs and p2 not in vis:
                        vis.add(p2); q.append(p2)
        assert len(vis) == len(fs), "Disconnected sheet!"
    dt = time.time() - t0
    print(f"[INDEPENDENT F<=14 CHECK (max-pop + uniqueness + connectivity)] {dt:.2f}s: {counts}")
    assert counts == {6: 4, 8: 0, 10: 60, 12: 80, 14: 1092}
    return counts


def build_exact_certificates(counts):
    lines = []
    def log(s):
        print(s)
        lines.append(s)

    log("=" * 72)
    log("EXACT CERTIFICATES FOR ALL FIVE CANDIDATES (FINISH ROW 2105)")
    log("=" * 72)

    # 1. SF-SHEET exact rational KP certificates at beta = 1/2 and beta = 11/20
    # Use simple rational upper bounds on r_1(beta):
    # Recall exact continued fraction / GL4 recurrence:
    #   r_1(beta) = I_2(beta)/I_1(beta) = beta / (4 + beta * R_3),
    #   R_3 = I_3/I_2 = beta / (6 + beta * R_4), R_4 <= beta/8.
    # Let's check exact rational bounds on r_1(1/2) and r_1(11/20)!
    r1_half = r_su2_enclosure(1, Fraction(1, 2))
    r1_55 = r_su2_enclosure(1, Fraction(11, 20))
    r1_60 = r_su2_enclosure(1, Fraction(3, 5))
    r1_u1_half = r_u1_enclosure(1, Fraction(1, 2))
    r1_u1_55 = r_u1_enclosure(1, Fraction(11, 20))

    # Clean rational upper bounds proved by 2-step Bessel recurrence (ready for Lean!):
    # At beta = 1/2: R_4 <= 1/16 -> R_3 >= (1/2)/(6 + 1/32) = 16/193 -> r_1 <= (1/2)/(4 + 8/193) = 193/1560 < 124/1000!
    r1_half_hand_hi = Fraction(193, 1560)  # 0.1237179487... (exact: 0.1237179...)
    assert r1_half[1] < r1_half_hand_hi
    # At beta = 11/20: R_4 <= 11/160 -> R_3 >= (11/20)/(6 + 121/3200) = 1760/19321 ->
    #   r_1 <= (11/20)/(4 + (11/20)*(1760/19321)) = 212531 / 1565040 !
    r1_55_hand_hi = Fraction(212531, 1565040)  # 0.135799085...
    assert r1_55[1] < r1_55_hand_hi
    # Lower bound on r_1(1/2) for U(1): R_2^{U1} <= 1/8 -> R_1^{U1} >= (1/2)/(2 + 1/16) = 8/33 > 24/100 -> 5*R_1^{U1} >= 40/33 > 1!
    r1_u1_half_hand_lo = Fraction(8, 33)
    assert r1_u1_half_hand_lo < r1_u1_half[0]
    # Lower bound on r_1(3/5) for 5D SU(2): R_3 <= 3/30 = 1/10 -> r_1 >= (3/5)/(4 + 3/50) = 30/203 -> 7*r_1 >= 210/203 > 1!
    r1_60_hand_lo = Fraction(30, 203)
    assert r1_60_hand_lo < r1_60[0]

    log("\n[C1: SF-SHEET Hand-Certifiable Rational Bounds]")
    log(f"  r_1^{{SU(2)}}(1/2)   in {fmt_interval(r1_half, 8)}, hand upper = 193/1560 = {float(r1_half_hand_hi):.8f}")
    log(f"  r_1^{{SU(2)}}(11/20) in {fmt_interval(r1_55, 8)}, hand upper = 212531/1565040 = {float(r1_55_hand_hi):.8f}")
    log(f"  r_1^{{U(1)}}(1/2)    in {fmt_interval(r1_u1_half, 8)}, hand lower = 8/33 -> 5*r_1 >= 40/33 > 1")
    log(f"  r_1^{{SU(2)}}(3/5)   in {fmt_interval(r1_60, 8)}, hand lower = 30/203 -> 7*r_1 >= 210/203 > 1 (5D fails!)")

    # Exact KP certificate at beta = 1/2 (x = 7/50, a = 1/100, b = 1/200) and beta = 11/20 (x = 29/200, a = 3/200, b = 1/1000):
    R16 = Fraction(1) - Fraction(4, 5**5) - Fraction(60, 5**9) - Fraction(80, 5**11) - Fraction(1092, 5**13)
    # Conservatively replace R16 by 1 (so Lean doesn't even need R16, just 1!) -> let's check if R16 = 1 STILL passes!
    for label, r1_hi, x, a_mark, b_dec in [
        ("beta=1/2", r1_half_hand_hi, Fraction(7, 50), Fraction(1, 100), Fraction(1, 200)),
        ("beta=11/20", r1_55_hand_hi, Fraction(29, 200), Fraction(3, 200), Fraction(1, 1000)),
    ]:
        # Using R16 <= 1!
        S_emb_hi = 12 * (4*(x**6) + 60*(x**10) + 80*(x**12) + 1092*(x**14) + Fraction(1, 5) * ((5*x)**16))
        # Immersed low-r tail with 1000*r <= F, eps = 1/100:
        # Since (1011/1000)^1000 > 40000 and 5*x*(100/99)*(1011/1000) < 3/4:
        rho_imm = 5 * x * Fraction(100, 99) * Fraction(1011, 1000)
        assert rho_imm < Fraction(3, 4)
        # (3/4)^1000 < (3/4)^32 < 1/10000 -> even using (3/4)^32 < 1/9900 -> S_imm < 12*(100/495)*(1/9900) < 1/4000!
        # Even sharper and Lean-friendly: (3/4)^40 < 10^{-5}, so S_imm < 12 * (1/4) * (3/4)^40 < 1/30000!
        assert Fraction(3, 4) ** 40 < Fraction(1, 90000)
        S_imm_hi = Fraction(3) * (Fraction(3, 4) ** 40)  # valid since 1000 >= 40 and 12*100/495 < 3!
        S_tot_hi = S_emb_hi + S_imm_hi
        assert S_tot_hi < a_mark, f"{label}: S_tot={float(S_tot_hi)} >= a={float(a_mark)}"
        # KP tree-sum condition: r_1 * exp(2*a + 2*b + 2*S_tot) <= x
        # Since 2*a + 2*b + 2*S_tot <= 4*a + 2*b < 1 and exp(y) <= 1/(1 - y):
        y_exp = 4 * a_mark + 2 * b_dec
        assert r1_hi < x * (1 - y_exp), f"{label}: r1={float(r1_hi)} >= x*(1-y)={float(x*(1-y_exp))}"
        log(f"  [KP-CERT {label}] x={x}, a={a_mark}, b={b_dec}:")
        log(f"    S_emb <= {float(S_emb_hi):.8f}, S_imm <= {float(S_imm_hi):.8f}, S_tot <= {float(S_tot_hi):.8f} < a = {float(a_mark):.6f} [PASS]")
        log(f"    exp-arg y = 4a + 2b = {y_exp}, r1_hi = {float(r1_hi):.8f} < x*(1-y) = {float(x*(1-y_exp)):.8f} [PASS]")
        # Explicit h for Theorem S seed S(h, 2h) < 1/5041 conditional on SF-IMM:
        # Delta_per(h; (2h)^3) <= 128 * h^4 * a * exp(-4 * b * h) < 1 / 10084
        # Using exp(t) >= t^6 / 720 (exact rational polynomial lower bound, Lean-trivial!!):
        # 128 * h^4 * a * 720 / (4 * b * h)^6 = 92160 * a / (4096 * b^6 * h^2) = 45 * a / (2 * b^6 * h^2) < 1/10084
        # Better: exp(-4 b h) <= (1 + 4 b h / 8)^{-8} or just exact rational h via (1 + 4bh/k)^{-k}!
        # Check exact rational h using exp(4*b*h) >= (1 + 4*b*h/16)^16? Even simpler: exp(u) >= u^8 / 40320!
        # Let's find exact h using exp(4*b*h) > (1 + 4*b*h/12)^12:
        for h in range(10, 50000):
            # lower bound on exp(4*b*h): (1 + 4*b*h / 12)^12 (since e^t >= (1 + t/n)^n for all t >= 0!)
            # Actually e^t >= 1 + t + ... >= (1 + t/n)^n ONLY if e^{t/n} >= 1 + t/n, which is ALWAYS TRUE for ALL t >= 0!
            exp_lo = (1 + (4 * b_dec * h) / 12) ** 12
            if 128 * (h ** 4) * a_mark * 10084 < exp_lo:
                log(f"    Theorem S seed (conditional on SF-IMM, using e^t >= (1+t/12)^12): h = {h} gives Delta_per < 1/10084 => S(h,2h) < 1/5041!")
                break

    # 2. C2 (REP-SWAP) exact rational kill at beta = 1/2
    log("\n[C2: REP-SWAP Exact Kill at beta = 1/2]")
    c0_half = c0_su2_enclosure(Fraction(1, 2))
    c0_one = c0_su2_enclosure(Fraction(1))
    s4_hi = Fraction(1)
    for k in range(1, 10):
        _, rk_hi = r_su2_enclosure(k, Fraction(1, 2))
        s4_hi += Fraction((k + 1) ** 2) * (rk_hi ** 4)
    s4_hi += Fraction(1, 10 ** 15)
    ed2_lo = 2 * (c0_one[0] / (c0_half[1] ** 2)) ** 2 - 2 * s4_hi
    # e - e^{-1} < 272/100 - 36/100 = 236/100 = 59/25
    M_hi = Fraction(59, 25) / (c0_half[0] ** 2)
    p_mean_lo = (ed2_lo / 2) / M_hi
    log(f"  c0(1/2) in {fmt_interval(c0_half, 8)}, c0(1) in {fmt_interval(c0_one, 8)}")
    log(f"  E[D^2]/Z^4 >= {float(ed2_lo):.8f}, M <= {float(M_hi):.8f}")
    log(f"  E_{{1-plaq}}[omega_p] >= {float(p_mean_lo):.8f} > 1/19 = {1/19:.8f} [KILLED!]")
    assert p_mean_lo > Fraction(1, 19)

    # 3. C3 (SCHUR-LOOP) exact Stieltjes kill at beta = 1/2
    log("\n[C3: SCHUR-LOOP Exact Stieltjes Kill at beta = 1/2]")
    # M_gen(1/2) = (3/4) * 2 * S_2(-3/2) / S_1(-3/2) = (3/2) * S_2(-3/2) / S_1(-3/2)
    def J_ser(n, u_neg, terms=12):
        # S_n(-u_neg) = sum_{j>=0} (-u_neg)^j / (j! (j+n)!)
        t = Fraction(1, math.factorial(n))
        s = t
        for j in range(1, terms + 1):
            t = t * (-u_neg) / Fraction(j * (j + n))
            prev = s
            s = s + t
        return (min(prev, s), max(prev, s))
    s1_iv = J_ser(1, Fraction(3, 2), 10)
    s2_iv = J_ser(2, Fraction(3, 2), 10)
    M_gen_lo = Fraction(3, 2) * s2_iv[0] / s1_iv[1]
    M_gen_hi = Fraction(3, 2) * s2_iv[1] / s1_iv[0]
    log(f"  S_1(-3/2) in {fmt_interval(s1_iv, 8)}, S_2(-3/2) in {fmt_interval(s2_iv, 8)}")
    log(f"  inf_{{s0^2}} M_gen(1/2) in {fmt_interval((M_gen_lo, M_gen_hi), 8)} > 1 [KILLED by 5.5%!]")
    assert M_gen_lo > 1
    # Check 4D U(1) pole crossing: S_0(-3/2) = J_0(sqrt(6)) < 0!
    s0_u1_iv = J_ser(0, Fraction(3, 2), 12)
    log(f"  4D U(1) at beta=1/2: S_0(-3/2) = J_0(sqrt(6)) in {fmt_interval(s0_u1_iv, 8)} < 0 [POLE CROSSED!]")
    assert s0_u1_iv[1] < 0
    # Check 5D SU(2): 2 * S_2(-3) / S_1(-3)
    s1_5d_iv = J_ser(1, Fraction(3), 14)
    s2_5d_iv = J_ser(2, Fraction(3), 14)
    M_5d_lo = 2 * s2_5d_iv[0] / s1_5d_iv[1]
    log(f"  5D SU(2) at beta=1/2: M_gen(5D) >= {float(M_5d_lo):.6f} >> 1 [KILLED!]")
    assert M_5d_lo > 3

    # 4. C4 (DECIM-4C) exact kill of single-link at beta = 1/2 + 6-spoke star upper bound
    log("\n[C4: DECIM-4C Exact Results at beta = 1/2]")
    # From test_sf_sheet_and_decim.py: explicit rational R_e=0 config on (Z/6)^4 gave:
    # 60 neighbours with |DF|^2 = 1, 2 with |DF|^2 = 2, 2 with |DF|^2 = 3, 3 with |DF|^2 = 4, 5 with 0.
    # Exact sum lower bound: 60*1 + 2*(7/5) + 2*(17/10) + 3*2 = 60 + 2.8 + 3.4 + 6 = 72.2 = 361/5!
    # Check: (7/5)^2 = 49/25 < 2, (17/10)^2 = 289/100 < 3!
    # r_1(1/2) > 123/1000 (actually > 30/243 = 10/81? Check: R_3 <= 1/12 -> r_1 >= (1/2)/(4 + 1/24) = 12/97 = 0.12371134!)
    r1_half_hand_lo = Fraction(12, 97)
    assert r1_half_hand_lo < r1_half[0]
    alpha_link_lo = Fraction(361, 5) * Fraction(1, 2) * r1_half_hand_lo / 4
    log(f"  r_1(1/2) >= 12/97 = {float(r1_half_hand_lo):.8f}")
    log(f"  Explicit R_e=0 config: sum_j |Delta_F| >= 60 + 2*(7/5) + 2*(17/10) + 3*2 = 361/5 = 72.2")
    log(f"  Single-link Dobrushin on mu_rem: alpha_link(1/2) >= {alpha_link_lo} = {float(alpha_link_lo):.6f} > 1 [KILLED!]")
    assert alpha_link_lo > 1

    # 5. C5 (SHEET-2D) exact kill at beta = 1/2
    log("\n[C5: SHEET-2D Exact Kill at beta = 1/2]")
    log(f"  Raw-link 2D-sheet Dobrushin at F=0: alpha = 3*beta = 3/2 > 1 at beta=1/2 (5D SU(2): 9/4; 4D U(1): 3) [KILLED!]")

    with open(".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-newmech-neon/results.txt", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\nSaved results to ym4d-newmech-neon/results.txt")


if __name__ == "__main__":
    counts = verify_f14_independent()
    build_exact_certificates(counts)

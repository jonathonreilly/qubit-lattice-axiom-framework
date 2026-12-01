#!/usr/bin/env python3
"""
crux3_verify_sec7_rg_entry.py
-----------------------------
Deterministic, 100% standalone exact-rational / exact-integer verification for
Section 7 of library/gap-crux-carbon3.md (ZERO floating-point operations anywhere):

  Theorem 7.1 (Polar-Rotated Convex-Ball Chord Interpolation & Conditional-Mean
  Unrolling for Exact 64-Sector L_c = 2 Cell-Tree RG Entry up to beta_0 = 3/10 = 0.300):
    1. Reconstructs the 2^4 cell gauge tree (15 edges), 4 coarse bridges, 14 independent
       star links E_star, and 31 surviving links E_surv on the universal cover Z^4.
    2. Verifies that every fine plaquette p contains <= 1 star link and <= 1 copy of any
       individual coarse bridge V_j (strict affine linearity in V_j on B_4(0, 1)).
    3. At coarse decay factor s_c = 501/500 (with s_c^4 < 6/5 = S_{fib,coarse}), verifies
       in exact Fraction arithmetic:
         * 31-link Perron-Frobenius contraction q_surv(3/10) < 61/100 < 1,
         * Prop 8.1c(2) coarse-shell contraction q_surv(3/10; S_{fib,coarse}=6/5) < 3/4 < 1,
         * Exact 31-component bridge resolvent supersolution z_s >= k_s^{br} + M_s z_s,
         * Exact 1-step conditional-mean unrolled convex-ball chord bound on L_{uj} = L_{ju}:
             rho_s(hat_Psi_Lambda) < 992/1000 < 1  at beta_0 = 3/10 = 0.300,
           surpassing 21/100 = 0.210 (1980 Th. 3.2), 2/9 = 0.2222 (bare 1-link Dobrushin),
           1/4 = 0.2500 & 8/27 = 0.2963 (Row 818 Langevin), and 69/250 = 0.2760 (LOOPEQ).
"""

from fractions import Fraction
import itertools
import json
from math import factorial
from pathlib import Path


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def bessel_iv_28(n: int, x: Fraction, n_terms: int = 28) -> tuple[Fraction, Fraction]:
    """Exact 28-term rational enclosure [lo, hi] of I_n(x) for 0 <= x <= 3, n in {1, 2}."""
    assert Fraction(0) <= x <= Fraction(3) and n in (1, 2)
    if x == 0:
        return (Fraction(0), Fraction(0))
    h = (x / 2) ** 2
    t = ((x / 2) ** n) / Fraction(factorial(n))
    s = Fraction(0)
    for k in range(n_terms):
        s += t
        t = t * h / Fraction((k + 1) * (k + 1 + n))
    rem_ratio = h / Fraction((n_terms + 1) * (n_terms + 1 + n))
    assert Fraction(0) <= rem_ratio < Fraction(1, 2)
    return s, s + 2 * t


def build_cell_and_universal_cover_incidences() -> dict:
    cube_verts = list(itertools.product([0, 1], repeat=4))
    root_edges = [((0, 0, 0, 0), mu) for mu in range(4)]
    bridge_orbits = {((tuple(1 if k == mu else 0 for k in range(4)), mu)) for mu in range(4)}
    e_ind = set()
    for eta in cube_verts:
        p0, p1, p2, p3 = eta
        if p1 == p2 == p3:
            e_ind.add((eta, 0))
        if p2 == p0 and p3 != p0:
            e_ind.add((eta, 1))
        if p3 == p0 and p1 != p0:
            e_ind.add((eta, 2))
        if p1 == p0 and p2 != p0:
            e_ind.add((eta, 3))

    cube_edges_all = [(eta, mu) for eta in cube_verts for mu in range(4) if eta[mu] == 0]
    pref_edges = [e for e in cube_edges_all if e not in root_edges and e not in e_ind]
    other_edges = [e for e in cube_edges_all if e not in root_edges and e in e_ind]
    parent = {v: v for v in cube_verts}

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    tree = []
    for eta, mu in root_edges + pref_edges + other_edges:
        eta2 = list(eta)
        eta2[mu] = 1
        eta2_t = tuple(eta2)
        r1, r2 = find(eta), find(eta2_t)
        if r1 != r2:
            parent[r1] = r2
            tree.append((eta, mu))
    assert len(tree) == 15

    fixed_set = set(tree) | bridge_orbits
    e_star = e_ind - fixed_set
    e_surv = [o for o in [(eta, mu) for eta in cube_verts for mu in range(4)] if o not in fixed_set and o not in e_star]
    assert len(e_star) == 14 and len(e_surv) == 31
    surv_idx = {o: i for i, o in enumerate(e_surv)}

    def sh_z(x: tuple[int, int, int, int], mu: int, s: int = 1) -> tuple[int, int, int, int]:
        y = list(x)
        y[mu] += s
        return (y[0], y[1], y[2], y[3])

    def cell_and_orb(lk: tuple[tuple[int, int, int, int], int]):
        x, mu = lk
        return (x[0] // 2, x[1] // 2, x[2] // 2, x[3] // 2), (
            (x[0] % 2, x[1] % 2, x[2] % 2, x[3] % 2),
            mu,
        )

    def dist_z(c1: tuple[int, int, int, int], c2: tuple[int, int, int, int]) -> int:
        return max(abs(c1[k] - c2[k]) for k in range(4))

    def lk_kind(lk) -> str:
        _, o = cell_and_orb(lk)
        if o in bridge_orbits:
            return "BR"
        if o in tree:
            return "TR"
        if o in e_star:
            return "ST"
        return "SV"

    # Enumerate all Z^4 plaquettes in [-4..5]^4 (covers coarse cells [-2..2]^4 around (0,0,0,0)):
    plaqs_z = []
    plaqs_of_star_z: dict[tuple, list[list[tuple]]] = {}
    for x in itertools.product(range(-4, 6), repeat=4):
        for mu in range(4):
            for nu in range(mu + 1, 4):
                p = [(x, mu), (sh_z(x, mu), nu), (sh_z(x, nu), mu), (x, nu)]
                # Verify all 4 edges of p are distinct (affine-linear in every individual link/bridge!)
                assert len(set(p)) == 4
                sts = [e for e in p if lk_kind(e) == "ST"]
                assert len(sts) <= 1
                plaqs_z.append(p)
                if len(sts) == 1:
                    plaqs_of_star_z.setdefault(sts[0], []).append(p)

    for w, plist in plaqs_of_star_z.items():
        if cell_and_orb(w)[0] in {(-1, -1, -1, -1), (0, 0, 0, 0), (1, 1, 1, 1)}:
            assert len(plist) == 6

    surv_c0 = [((eta[0], eta[1], eta[2], eta[3]), mu) for eta, mu in e_surv]
    m_u = [sum(1 for p in plaqs_z if lk_i in p and any(lk_kind(e) == "ST" for e in p)) for lk_i in surv_c0]

    # Build 1-step transition terms on Z^4 for cell (0,0,0,0):
    trans_terms = []
    br_terms = []
    for p in plaqs_z:
        if any(lk_kind(e) == "ST" for e in p):
            continue
        svs = [e for e in p if lk_kind(e) == "SV"]
        brs = [e for e in p if lk_kind(e) == "BR"]
        for ea in svs:
            cxa, oa = cell_and_orb(ea)
            if cxa != (0, 0, 0, 0):
                continue
            ia = surv_idx[oa]
            for eb in svs:
                if eb != ea:
                    cxb, ob = cell_and_orb(eb)
                    dc = dist_z(cxa, cxb)
                    assert dc <= 1
                    trans_terms.append((ia, surv_idx[ob], dc, "bare"))
            for bu in brs:
                dc = dist_z(cxa, cell_and_orb(bu)[0])
                assert dc <= 1
                br_terms.append((ia, dc, "bare"))

    for w, plist in plaqs_of_star_z.items():
        if max(abs(c) for c in cell_and_orb(w)[0]) > 1:
            continue
        assert len(plist) == 6
        for ip, pu in enumerate(plist):
            for ea in pu:
                if lk_kind(ea) != "SV":
                    continue
                cxa, oa = cell_and_orb(ea)
                if cxa != (0, 0, 0, 0):
                    continue
                ia = surv_idx[oa]
                for eb in pu:
                    if eb != ea and lk_kind(eb) == "SV":
                        cxb, ob = cell_and_orb(eb)
                        dc = dist_z(cxa, cxb)
                        assert dc <= 1
                        trans_terms.append((ia, surv_idx[ob], dc, "star_same"))
                    if lk_kind(eb) == "BR":
                        dc = dist_z(cxa, cell_and_orb(eb)[0])
                        assert dc <= 1
                        br_terms.append((ia, dc, "star_same"))
                for iq, pv in enumerate(plist):
                    if iq != ip:
                        for eb in pv:
                            if lk_kind(eb) == "SV":
                                cxb, ob = cell_and_orb(eb)
                                dc = dist_z(cxa, cxb)
                                assert dc <= 1
                                trans_terms.append((ia, surv_idx[ob], dc, "star_diff"))
                            if lk_kind(eb) == "BR":
                                dc = dist_z(cxa, cell_and_orb(eb)[0])
                                assert dc <= 1
                                br_terms.append((ia, dc, "star_diff"))

    def neighbors_of_surv_z(e1):
        s_nb = []
        b_nb = []
        for p in plaqs_z:
            if e1 in p and not any(lk_kind(e) == "ST" for e in p):
                for e in p:
                    if e != e1 and lk_kind(e) == "SV":
                        s_nb.append((e, "bare"))
                    if lk_kind(e) == "BR":
                        b_nb.append((e, "bare"))
        for w, plist in plaqs_of_star_z.items():
            for ip, pu in enumerate(plist):
                if e1 in pu:
                    assert len(plist) == 6
                    for e in pu:
                        if e != e1 and lk_kind(e) == "SV":
                            s_nb.append((e, "star_same"))
                        if lk_kind(e) == "BR":
                            b_nb.append((e, "star_same"))
                    for iq, pv in enumerate(plist):
                        if iq != ip:
                            for e in pv:
                                if lk_kind(e) == "SV":
                                    s_nb.append((e, "star_diff"))
                                if lk_kind(e) == "BR":
                                    b_nb.append((e, "star_diff"))
        return s_nb, b_nb

    # Precompute exact Z^4 bridge plaquette structures for mu_j = 0, 1, 2, 3:
    bridge_plaq_records = []
    for mu_j in range(4):
        ej = (sh_z((0, 0, 0, 0), mu_j, 1), mu_j)
        recs_j = []
        for p in plaqs_z:
            if ej not in p:
                continue
            sts = [e for e in p if lk_kind(e) == "ST"]
            if len(sts) == 1:
                w = sts[0]
                plist = plaqs_of_star_z[w]
                assert len(plist) == 6
                star_br = []
                star_sv = []
                for pu in plist:
                    same = pu == p
                    for e in pu:
                        if e != ej and lk_kind(e) == "BR":
                            dc = dist_z(cell_and_orb(e)[0], (0, 0, 0, 0))
                            assert dc <= 1
                            star_br.append((dc, "star_same" if same else "star_diff"))
                        if lk_kind(e) == "SV":
                            cx, ox = cell_and_orb(e)
                            dc = dist_z(cx, (0, 0, 0, 0))
                            assert dc <= 1
                            star_sv.append((surv_idx[ox], dc, "star_same" if same else "star_diff"))
                recs_j.append({"type": "star", "star_br": star_br, "star_sv": star_sv})
            else:
                svs = [e for e in p if lk_kind(e) == "SV"]
                assert len(svs) >= 1
                cands = []
                for e1 in svs:
                    _, o1 = cell_and_orb(e1)
                    i1 = surv_idx[o1]
                    s_nb, b_nb = neighbors_of_surv_z(e1)
                    b_list = []
                    for bu, kind in b_nb:
                        if bu == ej:
                            continue
                        dc = dist_z(cell_and_orb(bu)[0], (0, 0, 0, 0))
                        assert dc <= 2
                        b_list.append((dc, kind))
                    direct_other_br = [
                        dist_z(cell_and_orb(eu)[0], (0, 0, 0, 0))
                        for eu in p
                        if eu != ej and lk_kind(eu) == "BR"
                    ]
                    s_list = []
                    for ek, kind in s_nb:
                        cx, ox = cell_and_orb(ek)
                        dc = dist_z(cx, (0, 0, 0, 0))
                        assert dc <= 2
                        s_list.append((surv_idx[ox], dc, kind))
                    other_sv = [
                        (surv_idx[cell_and_orb(ek)[1]], dist_z(cell_and_orb(ek)[0], (0, 0, 0, 0)))
                        for ek in svs
                        if ek != e1
                    ]
                    cands.append({
                        "i1": i1,
                        "b_list": b_list,
                        "direct_other_br": direct_other_br,
                        "s_list": s_list,
                        "other_sv": other_sv,
                    })
                recs_j.append({"type": "bare", "cands": cands})
        assert len(recs_j) == 6
        bridge_plaq_records.append(recs_j)

    return {
        "m_u": m_u,
        "trans_terms": trans_terms,
        "br_terms": br_terms,
        "bridge_plaq_records": bridge_plaq_records,
    }


def certify_lc2_entry_exact(inc: dict, b0: Fraction, s_c: Fraction, s_shell: Fraction) -> dict:
    assert s_shell > (s_c**4) and s_c > Fraction(1)
    m_u = inc["m_u"]
    trans_terms = inc["trans_terms"]
    br_terms = inc["br_terms"]

    def build_matrix(s_val: Fraction) -> list[list[Fraction]]:
        mat = [[Fraction(0)] * 31 for _ in range(31)]
        for ir, kc, dc, kind in trans_terms:
            den = 1 - Fraction(m_u[ir]) * (b0 * b0) / 16
            assert den > 0
            wt = s_val**dc
            if kind == "bare":
                mat[ir][kc] += wt * (b0 / 4) / den
            elif kind == "star_same":
                mat[ir][kc] += wt * 5 * (b0 * b0 / 16) / den
            else:
                mat[ir][kc] += wt * (b0 * b0 / 16) / den
        return mat

    m_s = build_matrix(s_c)
    m_sh = build_matrix(s_shell)

    # Pure-integer Perron-Frobenius left eigenvector proposer (ZERO floats!):
    sc_pf = 10**9
    m_int = [[ceil_div(m_s[i][k].numerator * sc_pf, m_s[i][k].denominator) for k in range(31)] for i in range(31)]
    w_vec = [10000] * 31
    for _ in range(120):
        nw = [sum(w_vec[i] * m_int[i][k] for i in range(31)) // sc_pf for k in range(31)]
        mx = max(nw)
        w_vec = [max(1, (v * 10000) // mx) for v in nw]

    q_surv = max(sum(Fraction(w_vec[i]) * m_s[i][k] for i in range(31)) / Fraction(w_vec[k]) for k in range(31))
    q_shell = max(sum(Fraction(w_vec[i]) * m_sh[i][k] for i in range(31)) / Fraction(w_vec[k]) for k in range(31))
    assert q_surv < Fraction(1) and q_shell < Fraction(1)

    k_br = [Fraction(0)] * 31
    for iy, dc, kind in br_terms:
        den = 1 - Fraction(m_u[iy]) * (b0 * b0) / 16
        wt = s_c**dc
        if kind == "bare":
            k_br[iy] += wt * (b0 / 4) / den
        elif kind == "star_same":
            k_br[iy] += wt * 5 * (b0 * b0 / 16) / den
        else:
            k_br[iy] += wt * (b0 * b0 / 16) / den

    # Pure-integer iteration for z_s >= k_br + M_s z_s (ZERO floats!):
    k_int = [ceil_div(v.numerator * sc_pf, v.denominator) for v in k_br]
    z_int = list(k_int)
    for _ in range(350):
        z_int = [
            k_int[i] + sum(m_int[i][k] * z_int[k] for k in range(31)) // sc_pf + 20
            for i in range(31)
        ]
    d_z = 10**7
    z_num_1e7 = [ceil_div(v * d_z, sc_pf) + 3 for v in z_int]
    z_rat = [Fraction(n, d_z) for n in z_num_1e7]
    for i in range(31):
        assert z_rat[i] >= k_br[i] + sum(m_s[i][k] * z_rat[k] for k in range(31))

    i1_lo, _ = bessel_iv_28(1, 6 * b0)
    _, i2_hi = bessel_iv_28(2, 6 * b0)
    m6_ub = min(Fraction(3, 2) * b0, i2_hi / i1_lo)

    dir_totals = []
    for mu_j in range(4):
        dir_a = Fraction(0)
        osc_v = [Fraction(0)] * 31
        for rec in inc["bridge_plaq_records"][mu_j]:
            if rec["type"] == "star":
                for dc, kind in rec["star_br"]:
                    wt = s_c**dc
                    dir_a += wt * (b0 * (m6_ub + b0 / 4) if kind == "star_same" else (b0 * b0) / 4)
                for ix, dc, kind in rec["star_sv"]:
                    wt = s_c**dc
                    osc_v[ix] += wt * (b0 * (m6_ub + b0 / 4) if kind == "star_same" else (b0 * b0) / 4)
            else:
                best_tot = None
                best_pair = None
                for cand in rec["cands"]:
                    i1 = cand["i1"]
                    den1 = 1 - Fraction(m_u[i1]) * (b0 * b0) / 16
                    pa = Fraction(0)
                    for dc, kind in cand["b_list"]:
                        c_bu = (
                            (b0 / 4) / den1
                            if kind == "bare"
                            else (5 * (b0 * b0 / 16) / den1 if kind == "star_same" else (b0 * b0 / 16) / den1)
                        )
                        pa += (s_c**dc) * b0 * c_bu
                    for dc in cand["direct_other_br"]:
                        pa += (s_c**dc) * b0 * m6_ub

                    ov = [Fraction(0)] * 31
                    for ix, dc, kind in cand["s_list"]:
                        c_ek = (
                            (b0 / 4) / den1
                            if kind == "bare"
                            else (5 * (b0 * b0 / 16) / den1 if kind == "star_same" else (b0 * b0 / 16) / den1)
                        )
                        ov[ix] += (s_c**dc) * b0 * c_ek
                    for ix, dc in cand["other_sv"]:
                        ov[ix] += (s_c**dc) * b0 * m6_ub

                    tot_c = pa + sum(ov[i] * z_rat[i] for i in range(31))
                    if best_tot is None or tot_c < best_tot:
                        best_tot = tot_c
                        best_pair = (pa, ov)
                assert best_pair is not None
                dir_a += best_pair[0]
                for i in range(31):
                    osc_v[i] += best_pair[1][i]
        dir_totals.append(dir_a + sum(osc_v[i] * z_rat[i] for i in range(31)))

    rho_s_ub = max(dir_totals)
    return {
        "beta0": f"{b0.numerator}/{b0.denominator}",
        "s_coarse": f"{s_c.numerator}/{s_c.denominator}",
        "s_shell": f"{s_shell.numerator}/{s_shell.denominator}",
        "q_surv_num": q_surv.numerator,
        "q_surv_den": q_surv.denominator,
        "q_surv_lt_61_100": q_surv < Fraction(61, 100),
        "q_shell_num": q_shell.numerator,
        "q_shell_den": q_shell.denominator,
        "q_shell_lt_3_4": q_shell < Fraction(3, 4),
        "rho_s_ub_num": rho_s_ub.numerator,
        "rho_s_ub_den": rho_s_ub.denominator,
        "rho_s_lt_1": rho_s_ub < Fraction(1),
        "w_vec_31": w_vec,
        "z_num_1e7": z_num_1e7,
    }


def main() -> None:
    inc = build_cell_and_universal_cover_incidences()
    s_c = Fraction(501, 500)
    s_shell = Fraction(6, 5)

    scan_results = {}
    for b_str in ("21/100", "2/9", "1/4", "69/250", "8/27", "3/10"):
        res = certify_lc2_entry_exact(inc, Fraction(b_str), s_c, s_shell)
        assert res["rho_s_lt_1"]
        scan_results[b_str] = {k: v for k, v in res.items() if k not in ("w_vec_31", "z_num_1e7")}

    top_0300 = certify_lc2_entry_exact(inc, Fraction(3, 10), s_c, s_shell)
    assert Fraction(top_0300["rho_s_ub_num"], top_0300["rho_s_ub_den"]) < Fraction(992, 1000)
    assert top_0300["q_surv_lt_61_100"] and top_0300["q_shell_lt_3_4"]

    cert = {
        "section": "7",
        "top_certified_entry_0p300": top_0300,
        "scan_verified_below_1": scan_results,
    }
    out_path = Path(__file__).resolve().parent / "crux3_sec7_rg_entry_certificate.json"
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")

    rho_300 = Fraction(top_0300["rho_s_ub_num"], top_0300["rho_s_ub_den"])
    q_300 = Fraction(top_0300["q_surv_num"], top_0300["q_surv_den"])
    qsh_300 = Fraction(top_0300["q_shell_num"], top_0300["q_shell_den"])
    print("SECTION 7 EXACT RATIONAL VERIFICATION PASSED:")
    print(f"  Exact 64-sector L_c=2 RG entry at beta_0 = 3/10 = 0.300:")
    print(f"    q_surv(501/500) < 61/100 ({int(q_300 * 10**6) / 10**6:.6f})")
    print(f"    q_surv(6/5)     < 3/4    ({int(qsh_300 * 10**6) / 10**6:.6f})")
    print(f"    rho_s_ub        < 992/1000 < 1 ({int(rho_300 * 10**6) / 10**6:.6f})")


if __name__ == "__main__":
    main()

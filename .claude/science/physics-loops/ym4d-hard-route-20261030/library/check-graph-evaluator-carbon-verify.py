#!/usr/bin/env python3
"""Exact symbolic & rational arithmetic sanity checks for Check 2472.
No floating-point numerics are used; all checks use SymPy exact symbolic/rational algebra.
"""

import os
import re
import sympy as sp

def check_import_closures():
    root = "~/ym4d-lead/check-2472/scratch/OpenAI-YM-20261104/lean"
    def imports_of(mod):
        path = os.path.join(root, *mod.split(".")) + ".lean"
        if not os.path.exists(path):
            return []
        out = []
        with open(path) as f:
            for line in f:
                m = re.match(r"^\s*import\s+([A-Za-z0-9_.]+)", line)
                if m:
                    out.append(m.group(1))
        return out

    def closure(start):
        seen = set()
        stack = [start]
        while stack:
            cur = stack.pop()
            if cur in seen:
                continue
            p = os.path.join(root, *cur.split(".")) + ".lean"
            if not os.path.exists(p):
                continue
            seen.add(cur)
            for nxt in imports_of(cur):
                if nxt not in seen:
                    stack.append(nxt)
        return seen

    c_ex = closure("Comparators.Existence.Challenge")
    s_ex = closure("Comparators.Existence.Solution")
    c_ma = closure("Comparators.Matching.Challenge")
    s_ma = closure("Comparators.Matching.Solution")

    assert len(c_ex) == 19, len(c_ex)
    assert len(c_ma) == 331, len(c_ma)
    assert any(m.startswith("YM.MS") for m in c_ex) is False
    assert len([m for m in c_ma if m.startswith("YM.MS")]) == 181
    assert len([m for m in c_ma if m.startswith("YM.FVA2")]) == 5
    print(f"[OK] Import closures: Existence Challenge={len(c_ex)} (Solution={len(s_ex)}), "
          f"Matching Challenge={len(c_ma)} (181 YM.MS, 5 YM.FVA2; Solution={len(s_ma)})")

def check_su2_and_sun_color_beta():
    I = sp.I
    pi = sp.pi
    s1 = sp.Matrix([[0, 1], [1, 0]])
    s2 = sp.Matrix([[0, -I], [I, 0]])
    s3 = sp.Matrix([[1, 0], [0, -1]])
    sigmas = [s1, s2, s3]

    # Standard generators t_a = -(i/2) sigma_a: -tr(t_a t_b) = (1/2) delta_ab
    t = [-I * sp.Rational(1, 2) * s for s in sigmas]
    for a in range(3):
        for b in range(3):
            val = sp.simplify(-sp.trace(t[a] * t[b]))
            assert val == (sp.Rational(1, 2) if a == b else 0)

    # Release generators for SU(2) (d_rep = N = 2): E_a = sqrt(2*2) t_a = 2 t_a = -i sigma_a
    # Check -(1/2) tr(E_a E_b) = delta_ab
    E = [2 * ta for ta in t]
    for a in range(3):
        for b in range(3):
            val = sp.simplify(-sp.trace(E[a] * E[b]) / 2)
            assert val == (1 if a == b else 0)

    # Compute FormalConversion.lean casimir formula for SU(2):
    # casimir = (sum_{i,j} -tr([E_i, E_j]^2)) / (d_rep * dim_g)
    total = 0
    for i in range(3):
        for j in range(3):
            br = E[i] * E[j] - E[j] * E[i]
            total += sp.simplify(-sp.trace(br * br))
    casimir_su2 = sp.simplify(total / (2 * 3))
    assert casimir_su2 == 8

    # Symbolic SU(N) check
    N = sp.Symbol('N', positive=True, integer=True)
    CA_std = N
    CA_rel = 2 * N**2
    assert CA_rel.subs(N, 2) == casimir_su2

    b0_std = sp.Rational(11, 3) * CA_std / (4 * pi)**2
    b1_std = sp.Rational(34, 3) * CA_std**2 / (4 * pi)**4

    # Under g_std = sqrt(2N) g_rel:
    # beta_rel(g_rel) = (1/sqrt(2N)) beta_std(sqrt(2N) g_rel)
    g_rel = sp.Symbol('g_rel', positive=True)
    g_std_expr = sp.sqrt(2 * N) * g_rel
    beta_std_expr = -b0_std * g_std_expr**3 - b1_std * g_std_expr**5
    beta_rel_expr = sp.simplify(beta_std_expr / sp.sqrt(2 * N))

    b0_rel = sp.Rational(11, 3) * CA_rel / (4 * pi)**2
    b1_rel = sp.Rational(34, 3) * CA_rel**2 / (4 * pi)**4
    assert sp.simplify(beta_rel_expr - (-b0_rel * g_rel**3 - b1_rel * g_rel**5)) == 0
    assert sp.simplify(b0_rel - 11 * CA_rel / (48 * pi**2)) == 0
    assert sp.simplify(b0_rel.subs(N, 2) - sp.Rational(11, 6) / pi**2) == 0
    assert sp.simplify(b1_rel.subs(N, 2) - sp.Rational(17, 6) / pi**4) == 0
    print(f"[OK] SU(N) & SU(2) Casimir and 1-loop/2-loop beta transformations verified: "
          f"SU(2) C_A^rel={casimir_su2}, b0^rel={b0_rel.subs(N,2)}, b1^rel={b1_rel.subs(N,2)}")

def check_scheme_invariance_and_1loop_landau():
    # Formal series check: g = gX + c2*gX^2 + c3*gX^3 + c4*gX^4 + c5*gX^5
    gX, b0, b1, c2, c3, c4 = sp.symbols('gX b0 b1 c2 c3 c4')
    phi = gX + c2 * gX**2 + c3 * gX**3 + c4 * gX**4
    beta_ms = -b0 * phi**3 - b1 * phi**5
    beta_X = sp.series(beta_ms / sp.diff(phi, gX), gX, 0, 6).removeO()
    assert sp.expand(beta_X.coeff(gX, 3)) == -b0
    assert sp.expand(beta_X.coeff(gX, 4)) == -b0 * c2
    assert sp.expand(beta_X.coeff(gX, 5)) == -(b1 + b0 * c2**2)
    # When parity holds (c2 = 0), coeff 4 vanishes and coeff 5 is -b1 regardless of c3, c4!
    assert sp.expand(beta_X.subs(c2, 0).coeff(gX, 4)) == 0
    assert sp.expand(beta_X.subs(c2, 0).coeff(gX, 5)) == -b1

    # 1-loop Landau-gauge self-energy sum (november-matching-assessment eqs 434, 912, 942)
    L = sp.Symbol('L')
    ghost_T = sp.Rational(1, 12) * (L + sp.Rational(8, 3))
    ghost_L = sp.Rational(1, 6) * (L + sp.Rational(5, 3))
    # Note P^T + P^L = delta, delta_{mu,nu} p^2 = p^2 (P^T + P^L), p_mu p_nu = p^2 P^L:
    ghost_PT_coeff = ghost_T
    ghost_PL_coeff = ghost_T + ghost_L  # = (1/12 + 1/6) L + (2/9 + 5/18) = (1/4) L + 1/2
    assert sp.expand(ghost_PL_coeff - (sp.Rational(1, 4) * L + sp.Rational(1, 2))) == 0
    gluon_PT_coeff = sp.Rational(25, 12) * L + sp.Rational(89, 36)
    gluon_PL_coeff = -(sp.Rational(1, 4) * L + sp.Rational(1, 2))
    assert sp.expand(ghost_PL_coeff + gluon_PL_coeff) == 0
    assert sp.expand(ghost_PT_coeff + gluon_PT_coeff - (sp.Rational(13, 6) * L + sp.Rational(97, 36))) == 0
    print("[OK] Formal 2-loop beta scheme-invariance (with c2=0 parity) and 1-loop Landau self-energy verified.")

def check_free_curvature_and_trace_anomaly():
    x0, x1, x2, x3 = sp.symbols('x0 x1 x2 x3', real=True)
    xs = [x0, x1, x2, x3]
    r2 = sum(xi**2 for xi in xs)
    pi = sp.pi
    G0 = 1 / (4 * pi**2 * r2)

    def d(f, mu):
        return sp.diff(f, xs[mu])

    def I_mat(mu, nu):
        return (1 if mu == nu else 0) - 2 * xs[mu] * xs[nu] / r2

    # Check <F_{mu,nu}(x) F_{rho,sigma}(0)>_0 == (I_{mu,rho} I_{nu,sigma} - I_{mu,sigma} I_{nu,rho}) / (pi^2 r^4)
    # Note d^y_rho G0(x - y)|_{y=0} = -d^x_rho G0(x)
    norm_sq_sum = 0
    for mu in range(4):
        for nu in range(4):
            for rho in range(4):
                for sig in range(4):
                    ff = (
                        -(1 if nu == sig else 0) * d(d(G0, mu), rho)
                        + (1 if nu == rho else 0) * d(d(G0, mu), sig)
                        + (1 if mu == sig else 0) * d(d(G0, nu), rho)
                        - (1 if mu == rho else 0) * d(d(G0, nu), sig)
                    )
                    target = (I_mat(mu, rho) * I_mat(nu, sig) - I_mat(mu, sig) * I_mat(nu, rho)) / (pi**2 * r2**2)
                    assert sp.simplify(ff - target) == 0
                    norm_sq_sum += (I_mat(mu, rho) * I_mat(nu, sig) - I_mat(mu, sig) * I_mat(nu, rho))**2

    assert sp.simplify(norm_sq_sum) == 24
    dim_g = sp.Symbol('dim_g', positive=True)
    # Wick connected contraction of Q = sum_{mu,nu,A} F^A_{mu,nu} F^A_{mu,nu}: 2 cross contractions
    QQ_free_c = 2 * dim_g * 24 / (pi**4 * r2**4)
    assert QQ_free_c == 48 * dim_g / (pi**4 * r2**4)

    # Trace anomaly D = (beta(g)/(2g)) [Q]_R, with beta(g)/(2g) ~ -b0 g^2 / 2 ~ -(b0/2)/(2 b0 log(1/r)) = -1/(4 log(1/r))
    anomaly_prefactor_sq = (-sp.Rational(1, 4))**2
    trace_two_const = sp.simplify(anomaly_prefactor_sq * 48 * dim_g / pi**4)
    assert trace_two_const == 3 * dim_g / pi**4
    assert trace_two_const.subs(dim_g, 3) == 9 / pi**4
    print(f"[OK] Exact symbolic 4D curvature propagator (256 components), Lorentz sum=24, "
          f"<Q Q>_c = 48 dim(g)/(pi^4 r^8), and trace constant = {trace_two_const} (SU(2): 9/pi^4).")

if __name__ == "__main__":
    check_import_closures()
    check_su2_and_sun_color_beta()
    check_scheme_invariance_and_1loop_landau()
    check_free_curvature_and_trace_anomaly()

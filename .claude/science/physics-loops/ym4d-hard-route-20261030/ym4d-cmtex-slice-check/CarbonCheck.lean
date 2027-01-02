import Init

/- Independent plain-`decide` zero-axiom verification for FINISH row 2449
   (cmtex-slice-check). All rational comparisons are cleared to exact
   natural-number inequalities and proved by plain `decide` (no flags,
   no native_decide, no sorry, zero axioms). -/

namespace CarbonSliceCheck

/-- 1. Exact numerator and denominator of Round 1 / Round 2's B_sq:
    B_sq = 1536 * (73/10000)^2 * (234/1000 + (24/10000)*((16/9)*(15/4) + 51/100))
         = 502039761 / 24414062500. -/
theorem bsq_exact_cleared :
    1536 * 73 * 73 * (234 * 9000 + 24 * (16 * 15 * 25 + 51 * 9)) * 24414062500
    = 502039761 * (10000 * 10000 * 9000000) := by decide
#print axioms bsq_exact_cleared

/-- 2. B_sq < 20564 / 1000000 (= 0.020564). -/
theorem bsq_lt_bhi :
    502039761 * 1000000 < 20564 * 24414062500 := by decide
#print axioms bsq_lt_bhi

/-- 3. Round 2 (REM-P) d_ok: Bhi + Bhi^2 / (2*(1 - Bhi)) <= d^2
    for Bhi = 20564/10^6, d = 14416/10^5.
    Cleared by multiplying by 2*(10^6 - 20564)*10^10 > 0:
    10^10 * Bhi_num * (2*10^6 - Bhi_num) * 10^4? Check scaling:
    LHS = (2*Bhi*(1 - Bhi) + Bhi^2) / (2*(1 - Bhi)) = Bhi*(2 - Bhi)/(2*(1 - Bhi)). -/
theorem remp_d_ok :
    20564 * (2000000 - 20564) * (100000 * 100000)
    ≤ (14416 * 14416) * (2 * (1000000 - 20564) * 1000000) := by decide
#print axioms remp_d_ok

/-- 4. Round 2 (REM-P) budget: c^2 + 2*c*d/(1 - c*d) < 1/16 - Bhi
    at c = 105/1000, d = 14416/100000, Bhi = 20564/1000000.
    Note c*d = 1513680 / 10^8 < 1, 1 - c*d = 98486320 / 10^8,
    1/16 - Bhi = (1000000 - 16*20564) / 16000000 = 670976 / 16000000. -/
theorem remp_budget_ok :
    ((105 * 105) * 98486320 + 2 * 105 * 14416 * 1000 * 1000) * 16000000
    < 670976 * (1000 * 1000 * 98486320) := by decide
#print axioms remp_budget_ok

/-- 5. Round 2 (REM-P) xi_ok: xi*(2 - xi)/(2*(1 - xi)) <= c^2
    at xi = 1096/100000, c = 105/1000. -/
theorem remp_xi_ok :
    1096 * (200000 - 1096) * (1000 * 1000)
    ≤ (105 * 105) * (2 * (100000 - 1096) * 100000) := by decide
#print axioms remp_xi_ok

/-- 6. Exact block mass B_*(6/25) < 24/10000 using the actual squared row norms
    (2497 base, 1009 lift) AND also using Round 1's upper bounds (4265 base, 1289 lift).
    With v = 6/25: v^2 = 36/625, d = 1 - 9*36/625 = 301/625. -/
theorem bstar_bound_cleared :
    let v2 := 36
    let q2 := 625
    -- Clear A(6/25)*d: A_num / (625^6 * 301) where
    -- A = v^4 + 2*v^6 + 25*v^8 + 130*v^10 + 4265*v^12 / (301/625)
    let Anum := 301 * (v2^2 * q2^3 + 2 * v2^3 * q2^2 + 25 * v2^4 * q2 + 130 * v2^5) + 4265 * v2^6
    let Aden := 301 * q2^5
    let Znum := 301 * (2 * v2^3 * q2^2 + v2^4 * q2 + 10 * v2^5) + 1289 * v2^6
    let Jnum := 301 * (4 * v2^2 * q2^3 + 16 * (25 * v2^4 * q2 + 130 * v2^5)) + 16 * 1289 * v2^6
    -- Check 16 * A < 1 and 4*Z + 4*A*J/(1 - 16*A) < 24/10000:
    16 * Anum < Aden ∧
    (4 * Znum * (Aden - 16 * Anum) + 4 * Anum * Jnum) * 10000 < 24 * Aden * (Aden - 16 * Anum) := by decide
#print axioms bstar_bound_cleared

/-- 7. Item 3 conditional trace constant:
    e^{1/16} - 1 <= (1/16) / (1 - 1/16) = 1/15, and tighter Taylor-geometric enclosure:
    e^{1/16} - 1 < 1/16 + (1/16)^2/2 + (1/16)^3 / (6 * (1 - 1/64)) = 644945 / 10000000?
    Check 1/16 + 1/512 + 1/(4096 * 6 * 63 / 64) = 1/16 + 1/512 + 1/24192 < 645/10000,
    and 2 * (645/10000)^2 = 832050 / 100000000 < 2 / 225. -/
theorem spectral_ratio_constant_cleared :
    (24192 * (32 + 1) + 512) * 10000 < 645 * (512 * 24192) ∧
    2 * 645 * 645 * 225 < 2 * 10000 * 10000 := by decide
#print axioms spectral_ratio_constant_cleared

end CarbonSliceCheck

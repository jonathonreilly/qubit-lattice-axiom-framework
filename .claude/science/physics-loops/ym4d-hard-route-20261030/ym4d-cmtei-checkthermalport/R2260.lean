/-! Row 2260: exact constants used by sections 1 and 3 of row 2245, cleared to Nat.
  Plain decide only. Each statement is one integer comparison or equality. -/
namespace R2260

/-- 1/16 + 1/256 <= 1/15  <=>  17 * 15 <= 256. -/
theorem sumTwoDiffs : 17 * 15 ≤ 256 := by decide

/-- Phi_2(X) <= 16 (X/Y)^4 * s_k/15 with X < 2Y: 16 * 16 = 256, giving 256/15. -/
theorem periodFactor : 16 * 16 = 256 := by decide

/-- d_t <= Phi_2(X)/8 <= (256/15)/(8*70) q^(2^k) = (32/1050) q^(2^k):
    256 * 1050 = 32 * (15 * 8 * 70). -/
theorem dtConstant : 256 * 1050 = 32 * (15 * 8 * 70) := by decide

/-- Own route: d_t = 2 X^4 (p_X - p_{X^3 x 2X}) <= 2*16 Y^4 (p_Y - p_{4Y}) <= (32/15) s_k,
    and (32/15)/70 = 32/1050: 32 * 1050 = 32 * 15 * 70. -/
theorem dtOwnRoute : 32 * 1050 = 32 * (15 * 70) := by decide

/-- e^d - 1 <= 2d needs d <= 1/2: 32/1050 <= 1/2 <=> 64 <= 1050. -/
theorem dtSmall : 2 * 32 ≤ 1050 := by decide

/-- C = 64/1050 < 1. -/
theorem cBelowOne : 64 < 1050 := by decide

/-- Invariant sublevel: 70 * s_0 <= 7/10 when s_0 <= 1/100: 70 * 10 = 7 * 100. -/
theorem sublevel : 70 * 10 = 7 * 100 := by decide

/-- (7/10) < 1 and 10/7 > 1, so c = log(10/7)/2 > 0: 7 < 10. -/
theorem ratioBelowOne : 7 < 10 := by decide

/-- Four-copy gap bookkeeping: with n = 4w + 2g + h0 + h' and g' = n - 2w - g,
    2 g' - n = h0 + h' (checked as an identity on a grid of naturals). -/
theorem gapIdentity : ∀ w g h0 h : Fin 6,
    2 * (4 * w.val + 2 * g.val + h0.val + h.val - 2 * w.val - g.val)
      = (4 * w.val + 2 * g.val + h0.val + h.val) + h0.val + h.val := by decide

/-- Mean bound bookkeeping: 2 (n - w) - g = n + g' with g' = n - 2w - g (grid). -/
theorem meanIdentity : ∀ w g h0 h : Fin 6,
    2 * ((4 * w.val + 2 * g.val + h0.val + h.val) - w.val) - g.val
      = (4 * w.val + 2 * g.val + h0.val + h.val)
        + ((4 * w.val + 2 * g.val + h0.val + h.val) - 2 * w.val - g.val) := by decide

end R2260

#print axioms R2260.sumTwoDiffs
#print axioms R2260.periodFactor
#print axioms R2260.dtConstant
#print axioms R2260.dtOwnRoute
#print axioms R2260.dtSmall
#print axioms R2260.cBelowOne
#print axioms R2260.sublevel
#print axioms R2260.ratioBelowOne
#print axioms R2260.gapIdentity
#print axioms R2260.meanIdentity

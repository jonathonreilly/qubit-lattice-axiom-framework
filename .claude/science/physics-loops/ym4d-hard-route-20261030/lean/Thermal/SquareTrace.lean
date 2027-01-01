import Thermal.SquareProduct

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section

variable {R : Box} {s l : List (Edge R)} {β d : ℝ} {t : ℕ}
open Wilson.Assembly

theorem square_overlap (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ period t)
    (hs : pointsDown s) (hl : pointsDown l) :
    Real.sqrt (1+((torusData β hb).spectrum R).thermal (period t)) *
      (Z β (period t) R - 8 * squareSum s l _ (cylinder_strict β R t)) ≤ Z β (period t) R := by
  obtain ⟨u,q,hm,he⟩ := tree_product hs hl (cylinder_strict β R t) (cylinder_endGauge β R t)
    (gauge_front β R t)
  rw [product_error _ u q hm] at he
  rw [period,← cost_eq_Z hb]
  refine le_trans ?_ (thermal_overlap hb hv hn hm)
  exact mul_le_mul_of_nonneg_left (by linarith only [he]) (Real.sqrt_nonneg _)

theorem square_scalar {x : ℝ} (hx : 0 ≤ x) (hd : 0 ≤ d) (hu : d ≤ 1)
    (he : Real.sqrt (1+x) * (1 - 2*d/175) ≤ 1) : 42*x ≤ d := by
  have hp : 0 < 1 - 2*d/175 := by linarith
  have hh := pow_le_pow_left₀ (mul_nonneg (Real.sqrt_nonneg _) hp.le) he 2
  rw [mul_pow,Real.sq_sqrt (by linarith)] at hh
  have ht : 1 ≤ (1+d/42)*(1-2*d/175)^2 := by
    linarith only [hd,mul_le_mul_of_nonneg_left hu hd,pow_nonneg hd 3]
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos hp)
  linarith only [hh,ht]

theorem square_trace (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ period t)
    (hs : pointsDown s) (hl : pointsDown l) (hd : 0 ≤ d) (hu : d ≤ 1)
    (he : 700 * squareSum s l _ (cylinder_strict β R t) ≤ d * Z β (period t) R) :
    42 * ((torusData β hb).spectrum R).thermal (period t) ≤ d := by
  have hm : 0 < Z β (period t) R := by
    rw [period,← cost_eq_Z hb]
    exact cost_pos (cylinder_strict _ _ _)
  apply square_scalar (BoxSpectrum.thermal_nonneg _ _) hd hu
  apply le_of_mul_le_mul_right _ hm
  rw [mul_assoc,one_mul]
  refine le_trans ?_ (square_overlap hb hv hn hs hl)
  exact mul_le_mul_of_nonneg_left (by linarith only [he]) (Real.sqrt_nonneg _)

#print axioms square_overlap
#print axioms square_scalar
#print axioms square_trace
end
end GapChain.Thermal

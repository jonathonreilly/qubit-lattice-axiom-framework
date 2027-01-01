import Thermal.OddRow

/-! A strictly positive decay rate on continuous real functions odd
under any one of the eight centre shifts. The exponent depends on area. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {L : ℕ}

theorem odd_compare {β : ℝ} (hb : 0 ≤ β) (b : Bits)
    (f : C(Slice (cube L), ℝ)) (hf : ∀ x, f (seam (cube L) b * x) = -f x) :
    form β f f ≤ Real.exp (-layerRate β L b) * form β |f| |f| := by
  let R := cube L
  let μ := sliceHaar R
  let k := transferKernel β R
  let A (u : C(Slice R, ℝ)) (z : Slice R × Slice R) := k z * (u z.1 * u z.2)
  have hi (u) : Integrable (A u) (μ.prod μ) :=
    Continuous.integrable_of_hasCompactSupport (by unfold A; fun_prop) (HasCompactSupport.of_compactSpace _)
  unfold form
  rw [integral_prod _ (hi f),integral_prod _ (hi |f|),← integral_const_mul]
  refine integral_mono (hi f).integral_prod_left ((hi |f|).integral_prod_left.const_mul _) ?_
  intro x
  have he (s : Fin L) (z : RowSpace L) :
      rowTest β x f (moveSheet b s * z) = -rowTest β x f z := by
    have hw : halfWeight β R (seam R b * z.1) = halfWeight β R z.1 := by
      simp only [halfWeight,ContinuousMap.coe_mk,seam_action]
    change halfWeight β R x * halfWeight β R (seam R b * z.1) * (f x * f (seam R b * z.1)) = _
    rw [hw,hf,mul_neg,mul_neg]
    rfl
  have ha (z : RowSpace L) : |rowTest β x f z| = rowTest β x |f| z := by
    have hp (v) : 0 < halfWeight β (cube L) v := Real.exp_pos _
    simp only [rowTest,ContinuousMap.coe_mk,abs_mul,abs_of_pos (hp _),ContinuousMap.abs_apply]
  have h := row_bound hb b x (rowTest β x f) he
  simp only [ha,row_integral] at h
  exact h

theorem odd_decay {β : ℝ} (hb : 0 ≤ β) (b : Bits)
    (f : C(Slice (cube L), ℝ)) (hf : ∀ x, f (seam (cube L) b * x) = -f x) :
    form β f f ≤ Real.exp (-layerRate β L b) * ‖transfer β (cube L)‖ * ‖trial f‖^2 := by
  have he : ‖trial |f|‖^2 = ‖trial f‖^2 := by
    simp only [trial_norm,ContinuousMap.abs_apply,sq_abs]
  rw [mul_assoc,← he]
  exact (odd_compare hb b f hf).trans (mul_le_mul_of_nonneg_left (form_le β |f|) (Real.exp_pos _).le)

#print axioms odd_compare
#print axioms odd_decay
end
end GapChain.Thermal

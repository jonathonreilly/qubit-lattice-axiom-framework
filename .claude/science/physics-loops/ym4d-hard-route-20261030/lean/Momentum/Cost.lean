import Mathlib

/-! A scalar estimate with no fitted constants. A spatial translation
by a along one axis costs at most 2 + R units of squared-norm loss
at time 1, on the cone and for |a| ≤ R. -/

namespace Momentum
open MeasureTheory
noncomputable section

theorem cosine_cost {u E R : ℝ} (he : 0 ≤ E) (hr : 0 ≤ R)
    (hu : |u| ≤ R * E) :
    1 - Real.cos u ≤ (2 + R) * (1 - Real.exp (-(2 * E))) := by
  have hv : 1 - Real.cos u ≤ 2 := by linarith [Real.neg_one_le_cos u]
  have hw : 1 - Real.cos u ≤ 2 * R * E := by
    rcases le_total |u| 1 with h|h
    · have hc : 1 - u ^ 2 / 2 ≤ Real.cos u := Real.one_sub_sq_div_two_le_cos
      linarith only [mul_le_mul_of_nonneg_left h (abs_nonneg u),
        sq_abs u,abs_nonneg u,hc,hu]
    · linarith only [hv, h, hu]
  have hex : (1 + 2*E) * Real.exp (-(2*E)) ≤ 1 := by
    rw [Real.exp_neg, ← div_eq_mul_inv, div_le_iff₀ (Real.exp_pos _), one_mul, add_comm]
    exact Real.add_one_le_exp _
  apply le_of_mul_le_mul_left _ (show 0 < 1 + 2*E by positivity)
  linarith only [mul_le_mul_of_nonneg_left hex (show 0 ≤ 2 + R by positivity),
    mul_le_mul_of_nonneg_left hv he,hw]

variable {X : Type*} [MeasurableSpace X] {μ : Measure X} [IsFiniteMeasure μ]

theorem integrated_cost {u E : X → ℝ} {R : ℝ} (hr : 0 ≤ R)
    (he : ∀ᵐ p ∂μ, 0 ≤ E p) (hu : ∀ᵐ p ∂μ, |u p| ≤ R * E p)
    (hc : Integrable (fun p => Real.cos (u p)) μ)
    (ht : Integrable (fun p => Real.exp (-(2 * E p))) μ) :
    μ.real Set.univ - (∫ p, Real.cos (u p) ∂μ) ≤
      (2 + R) * (μ.real Set.univ - ∫ p, Real.exp (-(2 * E p)) ∂μ) := by
  have hi := integrable_const (μ := μ) (1 : ℝ)
  have h := integral_mono_ae (hi.sub hc) ((hi.sub ht).const_mul (2 + R)) (by
    filter_upwards [he,hu] with p hp hp'
    exact cosine_cost hp hr hp')
  simpa only [Pi.sub_apply, integral_const_mul, integral_sub hi hc, integral_sub hi ht,
    integral_const,smul_eq_mul,mul_one] using h

#print axioms cosine_cost
#print axioms integrated_cost
end
end Momentum

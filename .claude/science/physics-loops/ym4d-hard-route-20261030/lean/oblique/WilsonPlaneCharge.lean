import WilsonPlaneGreedy
import WilsonPlaneCombination

/-! Choose coefficients of the approximation so their total
contribution to the projection estimate is bounded explicitly. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response
open Information

variable (β : ℝ)

def price := initial β * Real.exp β

theorem charged (bp : 0 < β) {ε : ℝ} (ep : 0 < ε) (M : ℝ) :
    ∃ (ι : Type) (_ : Fintype ι) (r : ι → SU) (c : ι → ℝ),
      (∀ t, |τ t - ∑ i, c i * shifted β (r i) t| ≤ ε) ∧
        Junction.bill c M * ε^2 ≤ (price β)^2 * M^2 := by
  obtain ⟨ι,a,v,c,h,s⟩ := greedy β bp (mul_pos ep (Real.exp_pos (-β)))
  refine ⟨ι,a,(fun i => (v i)⁻¹),c,divide β bp ep v c h,?_⟩
  have e : (ε * Real.exp (-β))^2 * Real.exp β ^ 2 = ε^2 := by
    rw [← mul_pow,mul_assoc,← Real.exp_add,neg_add_cancel,Real.exp_zero,mul_one]
  have d := mul_le_mul_of_nonneg_right s (sq_nonneg (Real.exp β))
  rw [mul_assoc _ ((ε * Real.exp (-β))^2),e] at d
  unfold Junction.bill price
  rw [mul_right_comm _ (M^2),mul_pow]
  exact mul_le_mul_of_nonneg_right d (sq_nonneg _)

#print axioms charged
end ObliqueWilson.Time.TraceApprox

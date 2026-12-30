import GapChain.Wilson

namespace GapChain.ShortSteps
open MeasureTheory Filter Set Wilson
noncomputable section

def meanAction (s : Sides) (β : ℝ) : ℝ :=
  (∫ U, density β U * action U ∂haar s) / partition β s

/-- Differentiation uses compactness only for the dominating function.
In a unit neighbourhood of β the density is largest at β-1. -/
theorem partition_deriv (s : Sides) (β : ℝ) :
    HasDerivAt (fun b => Real.log (partition b s)) (-meanAction s β) β := by
  let F := fun (b : ℝ) (U : Config s) => -(density b U * action U)
  have hc (b : ℝ) : Continuous (F b) :=
    (((continuous_const.mul (continuous_action s)).rexp).mul (continuous_action s)).neg
  have hdom : Integrable (fun U => ‖F (β-1) U‖) (haar s) :=
    ((hc _).norm).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hdiff : HasDerivAt (fun b => partition b s) (∫ U, F β U ∂haar s) β := by
    apply (hasDerivAt_integral_of_dominated_loc_of_deriv_le (F := fun b U => density b U)
      (F' := F) (Ioi_mem_nhds (by linarith : β-1 < β))
      (Eventually.of_forall fun b => (integrable_density b s).aestronglyMeasurable)
      (integrable_density β s) (hc β).aestronglyMeasurable _ hdom _).2
    · filter_upwards with U
      intro b hb
      have ha : 0 ≤ action U := div_nonneg
        (Finset.sum_nonneg (fun p _ => sub_nonneg.mpr (halfTrace_le_one _))) (by norm_num)
      simp only [F, norm_neg, norm_mul, Real.norm_eq_abs, density, abs_of_pos (Real.exp_pos _)]
      exact mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr
        (mul_le_mul_of_nonneg_right (neg_le_neg (le_of_lt hb)) ha)) (abs_nonneg _)
    · filter_upwards with U
      intro b _
      simpa [F, density, neg_mul] using (((hasDerivAt_id' b).neg.mul_const (action U)).exp)
  have h := hdiff.log (partition_pos _ _).ne'
  unfold F at h
  rw [integral_neg, neg_div] at h
  exact h

def pressure (n : ℕ) (β : ℝ) : ℝ :=
  2 * Real.log (Z β n (cube (2*n))) - Real.log (Z β (2*n) (cube (2*n)))

def excess (n : ℕ) (β : ℝ) : ℝ :=
  meanAction (sides (2*n) (cube (2*n))) β - 2 * meanAction (sides n (cube (2*n))) β

theorem pressure_deriv (n : ℕ) (β : ℝ) :
    HasDerivAt (pressure n) (excess n β) β := by
  have h := ((partition_deriv (sides n (cube (2*n))) β).const_mul 2).sub
    (partition_deriv (sides (2*n) (cube (2*n))) β)
  rw [show excess n β = 2 * -meanAction (sides n (cube (2*n))) β -
    -meanAction (sides (2*n) (cube (2*n))) β by unfold excess; ring]
  exact h

theorem pressure_le {n : ℕ} {β c : ℝ} (hc : 0 < c) :
    pressure n β ≤ Real.log c ↔
      Z β n (cube (2*n)) ^ 2 ≤ c * Z β (2*n) (cube (2*n)) := by
  have h₁ : 0 < Z β n (cube (2*n)) := partition_pos _ _
  have h₂ : 0 < Z β (2*n) (cube (2*n)) := partition_pos _ _
  rw [← Real.log_le_log_iff (pow_pos h₁ 2) (mul_pos hc h₂), Real.log_pow,
    Real.log_mul hc.ne' h₂.ne']
  unfold pressure
  push_cast
  exact sub_le_iff_le_add

#print axioms partition_deriv
#print axioms pressure_deriv
#print axioms pressure_le
end
end GapChain.ShortSteps

import Thermal.PinLikelihood

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}
variable {k : PairFn (Slice R)}

theorem pin_log_cost (hk : StrictAmp k) :
    weighted k (ampLog (pinLikelihood k hk) (pin_likelihood_pos hk)) =
    2 * (information k (lastWeight (marginal k)) -
      weighted k (ampLog (firstWeight (pinRoot k)) (pin_root_pos hk))) := by
  have hq := last_pos (marginal_pos hk)
  have hi : Integrable (fun z => k z ^ 2 * logDist k (lastWeight (marginal k)) z) (boundaryLaw R) :=
    ribbon_int ((k.continuous.pow 2).mul (continuous_dist hk hq))
  have hj : Integrable (fun z => k z ^ 2 * ampLog (firstWeight (pinRoot k)) (pin_root_pos hk) z)
      (boundaryLaw R) := ribbon_int (by fun_prop)
  unfold weighted information
  rw [← integral_sub hi hj,← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  simp only [ampLog,pinLikelihood,ContinuousMap.coe_mk,Real.log_pow,
    Real.log_div (hk z).ne' (pin_ref_pos hk z).ne',logDist]
  rw [pinRef,ContinuousMap.mul_apply,Real.log_mul (pin_root_pos hk z).ne' (hq z).ne']
  push_cast
  ring

theorem pin_info_cost (s : List (Edge R)) (hk : StrictAmp k) :
    2 * mutualCost s k ≤ weighted k (ampLog (pinLikelihood k hk) (pin_likelihood_pos hk)) := by
  have ht := terminal_lower s hk (last_pos (marginal_pos hk)) (pin_root_pos hk)
  rw [pin_root_mass hk] at ht
  rw [pin_log_cost,mutualCost,chain_identity s hk (last_pos (marginal_pos hk))]
  linarith only [ht]

theorem pin_boundary_test (hb : 0 < β) (t : ℕ) (s : List (Edge R)) :
    boundaryInfo β t s ≤ wilsonMean β (fun U =>
      Real.log (pinLikelihood (cylinder β R t) (cylinder_strict β R t) (pinEnds t R U))) := by
  have hk := cylinder_strict β R t
  exact (div_le_div_of_nonneg_right (pin_info_cost s hk) (cost_pos hk).le).trans_eq
    (pin_law hb t (ampLog _ (pin_likelihood_pos hk))).symm

#print axioms pin_log_cost
#print axioms pin_info_cost
#print axioms pin_boundary_test
end
end GapChain.Thermal

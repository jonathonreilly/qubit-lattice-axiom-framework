import Thermal.LiftObservable

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {k : ℕ} {p : Site N × Plane} {g : Config N → ℝ} {β : ℝ}

theorem sign_error_identity (β : ℝ) (p : Site N × Plane) (hg : Continuous g) :
    ∑ c, signError β p g c = wilsonProduct β (faceValue p) g -
      wilsonProduct β (liftMean β (faceValue p)) g := by
  have hw : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  have hi (f : Config N → ℝ) (hf : Continuous f) :
      Integrable (fun U => density β U * f U * g U) (haar N) :=
    ((hw.mul hf).mul hg).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  unfold signError wilsonProduct
  rw [← integral_finsetSum _ (fun c _ => sign_error_integrable β p hg c),
    ← integral_sub (hi (faceValue p) (value_cont p))
      (hi (liftMean β (faceValue p)) (lift_mean_cont β (value_cont p)))]
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  dsimp only
  have he (c : BitLink N) : liftPair β c U * liftDiff p c U =
      liftPair β c U * faceValue p U - liftPair β c U * faceValue p (liftBy c U) := mul_sub _ _ _
  simp only [he,← Finset.sum_mul,Finset.sum_sub_distrib,lift_pair_sum,lift_mean_pair,sub_mul]

theorem replace_one (hb : 64 ≤ β)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (hn : ∀ i, k ≤ N i) (hg : Continuous g) (hg' : ∀ U, |g U| ≤ 1) (h : remoteTest p k g) :
    |wilsonMean β (fun U => faceValue p U * g U) -
      wilsonMean β (fun U => liftMean β (faceValue p) U * g U)| ≤ 8 * Real.exp (-(β*k/4)) := by
  have hz := partition_pos β N
  simp only [wilsonMean,← mul_assoc]
  change |wilsonProduct β (faceValue p) g / partition β N -
    wilsonProduct β (liftMean β (faceValue p)) g / partition β N| ≤ _
  rw [← sub_div,← sign_error_identity _ _ hg,abs_div,abs_of_pos hz,div_le_iff₀ hz]
  refine (Finset.abs_sum_le_sum_abs _ _).trans
    ((Finset.sum_le_sum (fun c _ => sign_error_bound hb hn hg hg' h c)).trans ?_)
  rw [← Finset.mul_sum,← integral_finsetSum _ (fun c _ =>
    (lift_pair_integrable β c).integrableOn)]
  simp only [lift_pair_sum]
  linarith only [lift_loss_mass hb k p hN]

theorem lift_mean_bound (β : ℝ) (p : Site N × Plane) (U : Config N) :
    |liftMean β (faceValue p) U| ≤ 1 := by
  rw [liftMean,abs_div,abs_of_pos (lift_mass_pos β U),div_le_iff₀ (lift_mass_pos β U),one_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun c _ => ?_)
  have h : 0 < density β (liftBy c U) := Real.exp_pos _
  rw [abs_mul,abs_of_pos h]
  exact mul_le_of_le_one_right h.le (value_bound _ _)

#print axioms sign_error_identity
#print axioms replace_one
#print axioms lift_mean_bound
end
end GapChain.Thermal

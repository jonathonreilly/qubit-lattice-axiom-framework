import Thermal.LiftMean

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {N : Sides}

def faceValue (p : Site N × Plane) (U : Config N) := plaquetteValue U p

def wilsonProduct (β : ℝ) (f g : Config N → ℝ) :=
  ∫ U, density β U * f U * g U ∂haar N

theorem lift_one_cost (β : ℝ) (p q : Site N × Plane) (c : BitLink N) :
    liftCost β p q c = 2 * ∫ U,
      liftPair β c U * faceValue p U * liftDiff q c U ∂haar N := by
  let f (U : Config N) := liftPair β c U * faceValue p U * liftDiff q c U
  have hd : Continuous (liftDiff q c) := (value_cont q).sub ((value_cont q).comp (lift_cont c))
  have hf : Continuous f := ((lift_pair_cont β c).mul (value_cont p)).mul hd
  have he (U : Config N) :
      liftPair β c U * (liftDiff p c U * liftDiff q c U) = f U + f (liftBy c U) := by
    simp only [f,faceValue,liftDiff,lift_pair_swap,lift_undo]
    ring
  unfold liftCost
  simp only [he]
  rw [integral_add (hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (show Integrable (fun U => f (liftBy c U)) (haar N) from
      (hf.comp (lift_cont c)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)),
    lift_integral,← two_mul]

theorem lift_cost_difference (β : ℝ) (p q : Site N × Plane) :
    ∑ c, liftCost β p q c = 2 * (wilsonProduct β (faceValue p) (faceValue q) -
      wilsonProduct β (liftMean β (faceValue p)) (liftMean β (faceValue q))) := by
  let f := faceValue p
  let g := faceValue q
  have hf : Continuous f := value_cont p
  have hg : Continuous g := value_cont q
  have hw : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  have hi (c : BitLink N) : Integrable (fun U =>
      liftPair β c U * faceValue p U * liftDiff q c U) (haar N) :=
    (((lift_pair_cont β c).mul hf).mul (hg.sub (hg.comp (lift_cont c)))).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  simp only [lift_one_cost,← Finset.mul_sum]
  rw [← integral_finsetSum _ (fun c _ => hi c),wilsonProduct,wilsonProduct,
    lift_project β hf (lift_mean_cont β hg) (lift_mean_invariant β g),
    ← integral_sub (show Integrable (fun U => density β U * f U * g U) (haar N) from
      ((hw.mul hf).mul hg).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
      (show Integrable (fun U => density β U * f U * liftMean β g U) (haar N) from
      ((hw.mul hf).mul (lift_mean_cont β hg)).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _))]
  refine congrArg (2 * ·) (integral_congr_ae (ae_of_all _ fun U => ?_))
  dsimp only
  have ht (c : BitLink N) : liftPair β c U * faceValue p U * liftDiff q c U =
      liftPair β c U * f U * g U - liftPair β c U * g (liftBy c U) * f U := by
    unfold f g faceValue liftDiff
    ring
  simp only [ht,Finset.sum_sub_distrib,← Finset.sum_mul,lift_pair_sum,lift_mean_pair]
  change _ = density β U * f U * g U - density β U * f U * liftMean β g U
  ring

def wilsonMean (β : ℝ) (f : Config N → ℝ) :=
  (∫ U, density β U * f U ∂haar N) / partition β N

def wilsonCov (β : ℝ) (f g : Config N → ℝ) :=
  wilsonProduct β f g / partition β N - wilsonMean β f * wilsonMean β g

theorem mean_preserved (β : ℝ) {f : Config N → ℝ} (hf : Continuous f) :
    wilsonMean β (liftMean β f) = wilsonMean β f := by
  have h := lift_project β hf (continuous_const (y := (1 : ℝ))) (fun _ _ => rfl)
  simp only [mul_one] at h
  exact congrArg (· / partition β N) h

theorem lift_covariance {β : ℝ} (hb : 64 ≤ β) {p q : Site N × Plane}
    {k : ℕ} (hn : ∀ i, k ≤ N i) (h : separatedFaces k p q)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) :
    |wilsonCov β (faceValue p) (faceValue q) -
      wilsonCov β (liftMean β (faceValue p)) (liftMean β (faceValue q))| ≤
        8 * Real.exp (-(β*k/4)) := by
  have he := lift_sum_bound hb hn h hN
  rw [lift_cost_difference,abs_mul,abs_of_pos (by norm_num : (0:ℝ) < 2)] at he
  have hz := partition_pos β N
  rw [wilsonCov,wilsonCov,mean_preserved β (show Continuous (faceValue p) from value_cont p),
    mean_preserved β (show Continuous (faceValue q) from value_cont q),sub_sub_sub_cancel_right,
    ← sub_div,abs_div,abs_of_pos hz,div_le_iff₀ hz]
  linarith only [he]

#print axioms lift_one_cost
#print axioms lift_cost_difference
#print axioms mean_preserved
#print axioms lift_covariance
end
end GapChain.Thermal

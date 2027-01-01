import Thermal.LiftCost

/-! The Wilson-weighted orbit mean depends only on the link variables
modulo independent centre signs. It is an orthogonal projection. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def liftMean (β : ℝ) (f : Config N → ℝ) (U : Config N) :=
  (∑ c, density β (liftBy c U) * f (liftBy c U)) / liftMass β U

theorem lift_mean_invariant (β : ℝ) (f : Config N → ℝ) (c : BitLink N) (U : Config N) :
    liftMean β f (liftBy c U) = liftMean β f U := by
  simp only [liftMean,lift_mass_invariant,lift_twice]
  exact congrArg (· / liftMass β U) (Equiv.sum_comp (Equiv.addRight c)
    (fun z => density β (liftBy z U) * f (liftBy z U)))

theorem lift_mean_cont (β : ℝ) {f : Config N → ℝ} (hf : Continuous f) :
    Continuous (liftMean β f) := by
  have hd : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  exact (continuous_finsetSum _ (fun c _ => (hd.mul hf).comp (lift_cont c))).div
    (continuous_finsetSum _ fun c _ => hd.comp (lift_cont c)) fun U =>
      (lift_mass_pos β U).ne'

theorem lift_mean_pair (β : ℝ) (f : Config N → ℝ) (U : Config N) :
    ∑ c, liftPair β c U * f (liftBy c U) = density β U * liftMean β f U := by
  simp only [liftPair,liftMean,div_mul_eq_mul_div,Finset.sum_div,mul_assoc,
    ← Finset.mul_sum,mul_div_assoc]

theorem lift_project (β : ℝ) {f g : Config N → ℝ} (hf : Continuous f) (hg : Continuous g)
    (hi : ∀ c U, g (liftBy c U) = g U) :
    (∫ U, density β U * liftMean β f U * g U ∂haar N) =
      ∫ U, density β U * f U * g U ∂haar N := by
  let a (c : BitLink N) (U : Config N) := liftPair β c U * f (liftBy c U) * g U
  let b (c : BitLink N) (U : Config N) := liftPair β c U * f U * g U
  have ha (c) : Integrable (a c) (haar N) :=
    (((lift_pair_cont β c).mul (hf.comp (lift_cont c))).mul hg).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hb (c) : Integrable (b c) (haar N) :=
    (((lift_pair_cont β c).mul hf).mul hg).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have he (c) : (∫ U, a c U ∂haar N) = ∫ U, b c U ∂haar N := by
    rw [← lift_integral c (b c)]
    simp only [a,b,lift_pair_swap,hi]
  have ht : (∫ U, ∑ c, a c U ∂haar N) = ∫ U, ∑ c, b c U ∂haar N := by
    rw [integral_finsetSum _ (fun c _ => ha c),integral_finsetSum _ (fun c _ => hb c)]
    exact Finset.sum_congr rfl fun c _ => he c
  simpa only [a,b,← Finset.sum_mul,lift_mean_pair,lift_pair_sum] using ht

#print axioms lift_mean_invariant
#print axioms lift_mean_cont
#print axioms lift_mean_pair
#print axioms lift_project
end
end GapChain.Thermal

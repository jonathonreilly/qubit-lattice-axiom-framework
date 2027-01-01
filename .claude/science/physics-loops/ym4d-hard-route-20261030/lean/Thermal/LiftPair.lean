import Thermal.LiftAction

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def liftMass (β : ℝ) (U : Config N) := ∑ c : BitLink N, density β (liftBy c U)

def liftPair (β : ℝ) (c : BitLink N) (U : Config N) :=
  density β U * density β (liftBy c U) / liftMass β U

theorem lift_mass_pos (β : ℝ) (U : Config N) : 0 < liftMass β U :=
  Finset.sum_pos (fun _ _ => Real.exp_pos _) Finset.univ_nonempty

theorem lift_mass_invariant (β : ℝ) (z : BitLink N) (U : Config N) :
    liftMass β (liftBy z U) = liftMass β U := by
  simp only [liftMass,lift_twice]
  exact Equiv.sum_comp (Equiv.addRight z) (fun c => density β (liftBy c U))

theorem lift_pair_sum (β : ℝ) (U : Config N) :
    ∑ c, liftPair β c U = density β U := by
  simp only [liftPair,← Finset.sum_div,← Finset.mul_sum]
  exact mul_div_cancel_right₀ _ (lift_mass_pos β U).ne'

theorem lift_pair_pos (β : ℝ) (c : BitLink N) (U : Config N) : 0 < liftPair β c U :=
  div_pos (mul_pos (Real.exp_pos _) (Real.exp_pos _)) (lift_mass_pos β U)

theorem lift_pair_cont (β : ℝ) (c : BitLink N) : Continuous (liftPair β c) := by
  have hd : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  exact (hd.mul (hd.comp (lift_cont c))).div
    (continuous_finsetSum _ fun z _ => hd.comp (lift_cont z)) fun U =>
      (lift_mass_pos β U).ne'

theorem lift_pair_swap (β : ℝ) (c : BitLink N) (U : Config N) :
    liftPair β c (liftBy c U) = liftPair β c U := by
  rw [liftPair,lift_undo,lift_mass_invariant,mul_comm,liftPair]

theorem lift_pair_switch (β : ℝ) {z c : BitLink N} (hs : fluxSupport z ⊆ fluxSupport c)
    (U : Config N) : liftPair β c (liftBy z U) = liftPair β c U := by
  have h (p : Site N × Plane) :
      (1 - plaquetteValue (liftBy z U) p) + (1 - plaquetteValue (liftBy c (liftBy z U)) p) =
      (1 - plaquetteValue U p) + (1 - plaquetteValue (liftBy c U) p) := by
    by_cases hp : p ∈ fluxSupport z
    · simp only [lift_value,if_pos hp,if_pos (hs hp)]
      ring
    simp only [lift_value,if_neg hp]
  have he : action (liftBy z U) + action (liftBy c (liftBy z U)) =
      action U + action (liftBy c U) := by
    simp only [action_eq_geometric,← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => h (x,p)
  simp only [liftPair,lift_mass_invariant,density,← Real.exp_add,← mul_add,he]

#print axioms lift_mass_pos
#print axioms lift_mass_invariant
#print axioms lift_pair_sum
#print axioms lift_pair_pos
#print axioms lift_pair_cont
#print axioms lift_pair_swap
#print axioms lift_pair_switch
end
end GapChain.Thermal

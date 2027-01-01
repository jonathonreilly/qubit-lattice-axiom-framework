import Thermal.LiftCompare

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {p : Site N × Plane} {k : ℕ} {β : ℝ} {U V : Config N}

theorem lift_cross_sum (β : ℝ) (f g : Config N → ℝ) (U V : Config N) :
    (∑ c, ∑ a, density β (liftBy a U) * density β (liftBy c (liftBy a V)) *
      (f (liftBy a U) - g (liftBy c (liftBy a V)))) =
        liftMass β U * liftMass β V * (liftMean β f U - liftMean β g V) := by
  rw [Finset.sum_comm]
  simp only [lift_twice]
  calc
    _ = ∑ a, ∑ b, density β (liftBy a U) * density β (liftBy b V) *
        (f (liftBy a U) - g (liftBy b V)) := by
      refine Finset.sum_congr rfl fun a _ => ?_
      exact Equiv.sum_comp (Equiv.addRight a) (fun b => density β (liftBy a U) *
        density β (liftBy b V) * (f (liftBy a U) - g (liftBy b V)))
    _ = (∑ a, density β (liftBy a U) * f (liftBy a U)) * liftMass β V -
        liftMass β U * (∑ b, density β (liftBy b V) * g (liftBy b V)) := by
      simp only [liftMass,Finset.sum_mul_sum,← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
      ring
    _ = _ := by
      have hu := lift_mass_pos β U
      have hv := lift_mass_pos β V
      unfold liftMean
      field_simp

theorem lift_compare (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (h : traceMatch k p U V) :
    liftMean β (faceValue p) U - liftMean β (faceValue p) V ≤
      2*liftMean β (defectPenalty β k p) U + 2*liftMean β (defectPenalty β k p) V := by
  have he : ∑ c, ∑ a, crossLoss β p c (liftBy a U) (liftBy a V) ≤
      ∑ c, ∑ a, density β (liftBy a U) * density β (liftBy c (liftBy a V)) *
        (2*defectPenalty β k p (liftBy a U) + 2*defectPenalty β k p (liftBy c (liftBy a V))) :=
    Finset.sum_le_sum (fun c _ => cross_bound hb hk hn h c)
  let r := defectPenalty β k p
  have h₁ (X : Config N) : liftMean β (fun W => 2*r W) X = 2*liftMean β r X := by
    simp only [liftMean,mul_left_comm (density β _) (2:ℝ),← Finset.mul_sum,mul_div_assoc]
  have h₂ (X : Config N) : liftMean β (fun W => -(2*r W)) X = -(2*liftMean β r X) := by
    rw [← h₁]
    simp only [liftMean,mul_neg,Finset.sum_neg_distrib,neg_div]
  have eq := lift_cross_sum β (fun W => 2*r W) (fun W => -(2*r W)) U V
  simp only [sub_neg_eq_add,h₁,h₂] at eq
  dsimp only [r] at eq
  unfold crossLoss at he
  rw [lift_cross_sum,eq] at he
  exact le_of_mul_le_mul_left he (mul_pos (lift_mass_pos _ _) (lift_mass_pos _ _))

theorem averaged_penalty (β : ℝ) (k : ℕ) (p : Site N × Plane) (U : Config N) :
    0 ≤ liftMean β (defectPenalty β k p) U :=
  div_nonneg (Finset.sum_nonneg fun _ _ =>
    mul_nonneg (Real.exp_pos _).le (penalty_nonneg ..)) (lift_mass_pos _ _).le

#print axioms lift_cross_sum
#print axioms lift_compare
#print axioms averaged_penalty
end
end GapChain.Thermal

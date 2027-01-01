import Thermal.LiftSwitch

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {N : Sides} {β : ℝ} {k : ℕ}

def liftScale (β : ℝ) (k : ℕ) := Real.exp (-(β*k/20))

def liftRegion (β : ℝ) (k : ℕ) (p : Site N × Plane) :=
  patchRegion β (1/2) (rootedSets (cubeMoves N) p) (walkBudget (liftScale β k))

theorem lift_scale_pow (β : ℝ) (k : ℕ) :
    (liftScale β k)^5 = Real.exp (-(β*k/4)) := by
  unfold liftScale
  rw [← Real.exp_nat_mul]
  congr 1
  push_cast
  ring

theorem lift_loss_lt {p : Site N × Plane} (hb : 64 ≤ β) {U : Config N} (hu : U ∈ liftRegion β k p)
    {s : Plaquettes N} (hs : linkedBy (cubeMoves N) s) (hr : p ∈ s) (hm : k ≤ s.card) :
    totalLoss s U < s.card := by
  have he := hu s (Finset.mem_filter.mpr ⟨(mem_linkedSets _ _).mpr hs,hr⟩)
  have h (n : ℕ) : (1/2:ℝ)^n = Real.exp (-((n:ℝ)*Real.log 2)) := by
    rw [Real.exp_neg,Real.exp_nat_mul,Real.exp_log (by norm_num : (0:ℝ) < 2),one_div,inv_pow]
  rw [walkBudget,lift_scale_pow,scorePatch,h,h,← Real.exp_add,← Real.exp_add,← Real.exp_add,
    Real.exp_le_one_iff] at he
  push_cast at he
  have hc : (0:ℝ) < s.card := Nat.cast_pos.mpr (Finset.card_pos.mpr hs.1)
  have hp : 0 < β := by linarith
  apply lt_of_mul_lt_mul_left _ hp.le
  linarith only [he,mul_le_mul_of_nonneg_left (show (k:ℝ) ≤ s.card by exact_mod_cast hm) hp.le,
    mul_le_mul_of_nonneg_right hb hc.le,mul_le_mul_of_nonneg_right Real.log_two_lt_d9.le hc.le,hc]

theorem lift_disjoint {p : Site N × Plane} (hb : 64 ≤ β) {c : BitLink N} (hc : longFlux k p c)
    {U : Config N} (hu : U ∈ liftRegion β k p) : liftBy c U ∉ liftRegion β k p := by
  intro hv
  obtain ⟨s,hs,hm,hr,hd⟩ := hc
  have he : totalLoss s U + totalLoss s (liftBy c U) = 2*s.card := by
    have h (p) (hp : p ∈ s) :
        (1 - plaquetteValue U p) + (1 - plaquetteValue (liftBy c U) p) = 2 := by
      rw [lift_value,if_pos (hd hp)]
      ring
    unfold plaquetteValue at h
    rw [totalLoss,totalLoss,← Finset.sum_add_distrib,Finset.sum_congr rfl h,
      Finset.sum_const,nsmul_eq_mul,mul_comm]
  linarith only [he,lift_loss_lt hb hu hs hr hm,lift_loss_lt hb hv hs hr hm]

theorem lift_loss_mass (hb : 64 ≤ β) (k : ℕ) (p : Site N × Plane)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) :
    (∫ U in (liftRegion β k p)ᶜ, density β U ∂haar N) ≤
      2 * Real.exp (-(β*k/4)) * partition β N := by
  have hh : MeasurableSet (liftRegion β k p) := patchRegion_measurable _ _ _ _
  have he := integral_add_compl hh (integrable_density β N)
  have hp : 0 ≤ liftScale β k := (Real.exp_pos _).le
  rw [← lift_scale_pow,← sub_eq_of_eq_add' he.symm]
  exact (patch_mass_loss (by linarith : 0 < β) (by norm_num : (0:ℝ) < 1/2) (by norm_num)
    hN (rootedSets (cubeMoves N) p) (walkBudget (liftScale β k))
    (fun _ _ => by unfold walkBudget; positivity)).trans
    (mul_le_mul_of_nonneg_right (root_budget hp _ _) (partition_pos _ _).le)

#print axioms lift_scale_pow
#print axioms lift_loss_lt
#print axioms lift_disjoint
#print axioms lift_loss_mass
end
end GapChain.Thermal

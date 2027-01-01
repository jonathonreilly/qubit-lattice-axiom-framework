import Thermal.WalkGap
import Thermal.FaceWalk

/-! Below the calibrated slope, the entropy of the starting face of
a connected cluster is paid by the action of eleven faces. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {N : Sides} {β A : ℝ}

def plaquetteValue (U : Config N) (p : Site N × Plane) :=
  halfTrace (transport U p.1 p.2.val.1 p.2.val.2)

def signRegion (d : Moves (Site N × Plane)) :=
  {U : Config N | ∀ s : Plaquettes N, linkedBy d s → 11 ≤ s.card →
    (s.card:ℝ)/1000 ≤ ∑ p ∈ s, plaquetteValue U p}

theorem signRegion_measurable (d : Moves (Site N × Plane)) :
    MeasurableSet (signRegion d) := by
  apply IsClosed.measurableSet
  rw [signRegion,Set.ofPred_forall]
  refine isClosed_iInter fun s => ?_
  rw [Set.ofPred_forall]
  refine isClosed_iInter fun _ => ?_
  rw [Set.ofPred_forall]
  refine isClosed_iInter fun _ => isClosed_le continuous_const ?_
  exact continuous_finsetSum _ fun p _ => continuous_faceTrace (p.1,⟨p.2.val,p.2.property.ne⟩)

def signZ (β : ℝ) (d : Moves (Site N × Plane)) :=
  ∫ U in signRegion d, density β U ∂haar N

def signScale (A : ℝ) := Real.exp (-(201/250 * A))

theorem sign_scale_pow (A : ℝ) : (signScale A)^5 = Real.exp (-(201/50*A)) := by
  unfold signScale
  rw [← Real.exp_nat_mul]
  congr 1
  push_cast
  ring

theorem sign_threshold (hA : 10000 ≤ A) (hb : 37/100*A ≤ β)
    {m : ℕ} (hm : 11 ≤ m) {C : ℝ}
    (he : (signScale A)^5 * (1/2:ℝ)^(19*m) * ((1/256:ℝ)^(2*m) *
      Real.exp (((1-1/256)*β) * C)) ≤ 1) :
    C ≤ 999/1000*m := by
  have h (n : ℕ) : (1/2:ℝ)^n = Real.exp (-((n:ℝ)*Real.log 2)) := by
    rw [Real.exp_neg,Real.exp_nat_mul,Real.exp_log (by norm_num : (0:ℝ) < 2),one_div,inv_pow]
  rw [sign_scale_pow,show (1/256:ℝ) = (1/2:ℝ)^8 by norm_num,← pow_mul,h,h,
    ← Real.exp_add,← Real.exp_add,← Real.exp_add,Real.exp_le_one_iff] at he
  push_cast at he
  have hm' : (11:ℝ) ≤ m := by exact_mod_cast hm
  have hp : 0 < β := by linarith only [hb,hA]
  apply le_of_mul_le_mul_left _ hp
  have hl : 11*A ≤ m*A := mul_le_mul_of_nonneg_right hm' (by linarith)
  have hh := mul_le_mul_of_nonneg_right hb (Nat.cast_nonneg (α := ℝ) m)
  have hk := mul_le_mul_of_nonneg_right hA (Nat.cast_nonneg (α := ℝ) m)
  linarith only [he,hl,hh,hk,mul_le_mul_of_nonneg_right Real.log_two_lt_d9.le
    (Nat.cast_nonneg (α := ℝ) m),Nat.cast_nonneg (α := ℝ) m]

theorem sign_subset (hA : 10000 ≤ A) (hb : 37/100*A ≤ β)
    (d : Moves (Site N × Plane)) :
    patchRegion β (1/256) (linkedSets d) (walkBudget (signScale A)) ⊆ signRegion d := by
  intro U hU s hs hm
  have he : totalLoss s U ≤ 999/1000*s.card :=
    sign_threshold hA hb hm (hU _ ((mem_linkedSets d s).mpr hs))
  have h : totalLoss s U = s.card - ∑ p ∈ s, plaquetteValue U p := by
    simp [totalLoss,plaquetteValue,Finset.sum_sub_distrib]
  linarith only [he,h]

theorem sign_mass_loss (hA : 10000 ≤ A) (hb : 37/100*A ≤ β)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (d : Moves (Site N × Plane)) :
    partition β N - signZ β d ≤
      2 * Fintype.card (Site N × Plane) * Real.exp (-(201/50*A)) * partition β N := by
  have hp : 0 < β := by linarith
  have ha : 0 ≤ signScale A := (Real.exp_pos _).le
  have h₁ : restrictedZ β (1/256) (linkedSets d) (walkBudget (signScale A)) ≤ signZ β d :=
    setIntegral_mono_set (integrable_density β N).integrableOn
      (ae_of_all _ fun _ => (Real.exp_pos _).le) (ae_of_all _ fun _ ht => sign_subset hA hb d ht)
  rw [← sign_scale_pow]
  refine (sub_le_sub_left h₁ _).trans ?_
  exact (patch_mass_loss hp (by norm_num : (0:ℝ) < 1/256) (by norm_num) hN
    _ _ (fun _ _ => by unfold walkBudget; positivity)).trans
      (mul_le_mul_of_nonneg_right (walk_budget_sum ha d) (partition_pos _ _).le)

theorem opposite_small {U V : Config N} {d : Moves (Site N × Plane)}
    (hu : U ∈ signRegion d) (hv : V ∈ signRegion d)
    {s : Plaquettes N} (hs : linkedBy d s)
    (ho : ∀ p ∈ s, plaquetteValue U p + plaquetteValue V p ≤ 1/1000) :
    s.card ≤ 10 := by
  by_contra! hm
  have hsum := Finset.sum_le_card_nsmul s _ _ ho
  rw [Finset.sum_add_distrib,nsmul_eq_mul] at hsum
  have hp : (0:ℝ) < s.card := by exact_mod_cast (show 0 < s.card by omega)
  linarith only [hu s hs hm,hv s hs hm,hsum,hp]

#print axioms signRegion_measurable
#print axioms sign_scale_pow
#print axioms sign_threshold
#print axioms sign_subset
#print axioms sign_mass_loss
#print axioms opposite_small
end
end GapChain.Thermal

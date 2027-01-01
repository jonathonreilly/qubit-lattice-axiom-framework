import Thermal.WalkBudget
import Thermal.RestrictedRatio

/-! A deterministic bound on the action of every connected set.
The cost of imposing it vanishes in a bounded physical box. -/

namespace GapChain.Thermal
open Wilson MeasureTheory Filter
noncomputable section

variable {N : Sides} {β : ℝ} {L : ℕ} {K : ℕ → ℕ+} {j : ℕ}

def walkRegion (β : ℝ) (d : Moves (Site N × Plane)) :=
  {U : Config N | ∀ s : Plaquettes N, linkedBy d s →
    β * totalLoss s U ≤ 16*β + 20*s.card}

def walkZ (β : ℝ) (d : Moves (Site N × Plane)) :=
  ∫ U in walkRegion β d, density β U ∂haar N

theorem walkRegion_measurable (β : ℝ) (d : Moves (Site N × Plane)) :
    MeasurableSet (walkRegion β d) := by
  apply IsClosed.measurableSet
  rw [walkRegion,Set.ofPred_forall]
  refine isClosed_iInter fun s => ?_
  rw [Set.ofPred_forall]
  refine isClosed_iInter fun _ => isClosed_le (continuous_const.mul ?_) continuous_const
  unfold totalLoss
  exact continuous_finsetSum _ fun p _ =>
    continuous_const.sub (continuous_faceTrace (p.1,⟨p.2.val,p.2.property.ne⟩))

theorem walkZ_le (β : ℝ) (d : Moves (Site N × Plane)) : walkZ β d ≤ partition β N :=
  setIntegral_le_integral (integrable_density β N) (ae_of_all _ fun _ => (Real.exp_pos _).le)

theorem walk_log {A B C : ℝ} (m : ℕ) (hA : A ≤ 3*B)
    (he : Real.exp (-(5*A)) * (1/2:ℝ)^(19*m) * ((1/16:ℝ)^(2*m) *
      Real.exp (((1-1/16)*B) * C)) ≤ 1) :
    B*C ≤ 16*B + 20*m := by
  have h (n : ℕ) : (1/2:ℝ)^n = Real.exp (-((n:ℝ)*Real.log 2)) := by
    rw [Real.exp_neg,Real.exp_nat_mul,Real.exp_log (by norm_num : (0:ℝ) < 2),one_div,inv_pow]
  rw [show (1/16:ℝ) = (1/2:ℝ)^4 by norm_num,← pow_mul,h,h,
    ← Real.exp_add,← Real.exp_add,← Real.exp_add,Real.exp_le_one_iff] at he
  push_cast at he
  linarith only [he,hA,mul_le_mul_of_nonneg_right Real.log_two_lt_d9.le
    (Nat.cast_nonneg (α := ℝ) m),Nat.cast_nonneg (α := ℝ) m]

theorem restrict_walk (hL : 0 < L) (hb : (K j:ℝ)*Real.log L ≤ 3*β)
    (d : Moves (Site N × Plane)) :
    restrictedZ β (1/16) (linkedSets d) (walkBudget (mesh L K j)) ≤ walkZ β d := by
  refine setIntegral_mono_set (integrable_density β N).integrableOn
    (ae_of_all _ fun _ => (Real.exp_pos _).le) (ae_of_all _ fun U hU => ?_)
  intro s hs
  have he := hU s ((mem_linkedSets d s).mpr hs)
  rw [walkBudget,mesh_exp hL,scorePatch] at he
  push_cast at he
  exact walk_log _ hb he

theorem walk_mass_loss (hL : 0 < L) (hb : 0 < β) (h : (K j:ℝ)*Real.log L ≤ 3*β)
    {T : ℝ} {n : ℕ} (hn : 800 ≤ n) (ht : mesh L K j * ((n:ℝ)+4) ≤ T)
    (d : Moves (shortFaces n)) :
    Z β n (cube (2*n)) - walkZ β d ≤ 96*T^4*mesh L K j * Z β n (cube (2*n)) := by
  have ha := mesh_pos hL K j
  have hp (s : Finset (shortFaces n)) (_ : s ∈ linkedSets d) :
      0 ≤ walkBudget (mesh L K j) s := by unfold walkBudget; positivity
  refine (sub_le_sub_left (restrict_walk hL h d) _).trans ?_
  exact (patch_mass_loss hb (by norm_num : (0:ℝ) < 1/16) (by norm_num) (ratio_reflect hn)
    _ _ hp).trans (mul_le_mul_of_nonneg_right (walk_budget_box ha.le ht d) (partition_pos _ _).le)

#print axioms walkRegion_measurable
#print axioms walkZ_le
#print axioms walk_log
#print axioms restrict_walk
#print axioms walk_mass_loss
end
end GapChain.Thermal

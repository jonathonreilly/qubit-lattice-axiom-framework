import Thermal.LiftNeighbour

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {N : Sides} {p : Site N × Plane} {k : ℕ} {β : ℝ}

def defectPenalty (β : ℝ) (k : ℕ) (p : Site N × Plane) (U : Config N) :=
  ∑ s ∈ rootedSets (cubeMoves N) p, walkBudget (liftScale β k) s * scorePatch β (1/2) s U

theorem penalty_cont (β : ℝ) (k : ℕ) (p : Site N × Plane) :
    Continuous (defectPenalty β k p) :=
  continuous_finsetSum _ fun s _ => continuous_const.mul (scorePatch_cont _ _ s)

theorem penalty_nonneg (β : ℝ) (k : ℕ) (p : Site N × Plane) (U : Config N) :
    0 ≤ defectPenalty β k p U := by
  refine Finset.sum_nonneg fun s _ => ?_
  unfold walkBudget liftScale scorePatch
  positivity

theorem penalty_outside {U : Config N} (h : U ∉ liftRegion β k p) :
    1 ≤ defectPenalty β k p U := by
  unfold liftRegion patchRegion at h
  simp only [Set.mem_ofPred_eq] at h
  push Not at h
  obtain ⟨s,hs,hh⟩ := h
  refine hh.le.trans (Finset.single_le_sum (f := fun t =>
    walkBudget (liftScale β k) t * scorePatch β (1/2) t U) (fun t _ => ?_) hs)
  unfold walkBudget liftScale scorePatch
  positivity

theorem penalty_mean (hb : 64 ≤ β) (k : ℕ) (p : Site N × Plane)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) :
    wilsonMean β (defectPenalty β k p) ≤ 2 * Real.exp (-(β*k/4)) := by
  let a := walkBudget (X := Site N × Plane) (liftScale β k)
  have hf (s : Plaquettes N) : Integrable (fun U => density β U *
      (a s * scorePatch β (1/2) s U)) (haar N) :=
    Continuous.integrable_of_hasCompactSupport
      ((Continuous.rexp (continuous_const.mul (continuous_action _))).mul
        (continuous_const.mul (scorePatch_cont _ _ s))) (HasCompactSupport.of_compactSpace _)
  have he : 0 ≤ liftScale β k := (Real.exp_pos _).le
  rw [wilsonMean,div_le_iff₀ (partition_pos _ _),← lift_scale_pow]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right (root_budget he (cubeMoves N) p)
    (partition_pos β N).le)
  simp only [defectPenalty,Finset.mul_sum]
  rw [integral_finsetSum _ (fun s _ => hf s),Finset.sum_mul]
  refine Finset.sum_le_sum fun s _ => ?_
  have ha : 0 ≤ a s := by unfold a walkBudget; positivity
  simp only [scorePatch,mul_left_comm (density β _) (a s),
    mul_left_comm (density β _) ((1/2:ℝ)^_),integral_const_mul]
  exact mul_le_mul_of_nonneg_left (wilson_joint_moment (by linarith : 0 < β)
    (by norm_num : (0:ℝ) < 1/2) (by norm_num) hN s) ha

#print axioms penalty_cont
#print axioms penalty_nonneg
#print axioms penalty_outside
#print axioms penalty_mean
end
end GapChain.Thermal

import Thermal.GramSeries

/-! Drop the scores of up to four temporal links, keeping the
constant action offset on every edge. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {R : Box}

def outside (β : ℝ) (s : Finset (Edge R)) :=
  Real.exp (-β * Fintype.card (Edge R)) • NormedSpace.exp ((β/2) • localDot sᶜ)

theorem temporal_split (β : ℝ) (s : Finset (Edge R)) :
    temporal β R = outside β s * NormedSpace.exp ((β/2) • localDot s) := by
  have he : score β R = (β/2) • localDot sᶜ + (β/2) • localDot s := by
    rw [← smul_add,add_comm (localDot _)]
    unfold localDot score
    rw [Finset.sum_add_sum_compl]
  rw [temporal_eq_exp,he,NormedSpace.exp_add,outside,smul_mul_assoc]

theorem dot_ceiling (s : Finset (Edge R)) (z : Slice R × Slice R) :
    localDot s z ≤ 2 * s.card := by
  have he (e : Edge R) := halfTrace_mul_inv_entries (z.2 e) (z.1 e)
  unfold localDot
  simp only [ContinuousMap.sum_apply,ContinuousMap.add_apply,gram,entryRe,entryIm,
    ContinuousMap.coe_mk]
  refine le_trans (Finset.sum_le_sum (g := fun _ => (2:ℝ)) fun e _ => ?_) ?_
  · linarith only [he e,halfTrace_le_one (z.2 e * (z.1 e)⁻¹)]
  · simp [mul_comm]

theorem outside_lower {β : ℝ} (hb : 0 ≤ β) {s : Finset (Edge R)} (hs : s.card ≤ 4)
    (z : Slice R × Slice R) :
    Real.exp (-4*β) * temporal β R z ≤ outside β s z := by
  have ev (q : PairFn (Slice R)) : (NormedSpace.exp q) z = Real.exp (q z) := by
    rw [Real.exp_eq_exp_ℝ]
    exact NormedSpace.map_exp (ContinuousMap.evalAlgHom ℝ ℝ z) (continuous_eval_const _) _
  have ho : 0 ≤ outside β s z := by
    rw [outside,ContinuousMap.smul_apply,smul_eq_mul,ev]
    positivity
  rw [temporal_split β s,ContinuousMap.mul_apply,mul_left_comm,
    ev,← Real.exp_add,ContinuousMap.smul_apply,smul_eq_mul]
  refine mul_le_of_le_one_right ho (Real.exp_le_one_iff.mpr ?_)
  have he : localDot s z ≤ 8 := by
    linarith only [dot_ceiling s z,show (s.card:ℝ) ≤ 4 by exact_mod_cast hs]
  linarith only [mul_le_mul_of_nonneg_left he hb]

theorem temporal_reserve {β α : ℝ} (hb : 0 < β) {s : Finset (Edge R)}
    {f : C(Slice R, ℝ)} (hf : Controls (localDot s ^ 4) 4096 f) (ha : |α| ≤ 1) :
    InCone (temporal β R - fourWeight β • (gram (f - ContinuousMap.const _ α) * outside β s)) := by
  have ho : InCone (outside β s) := cone_scale
    (FiniteGram.exp_mem_closure ((local_gram sᶜ).smul (show 0 ≤ β/2 by positivity)))
    (Real.exp_pos _).le
  have h := cone_mul ho (center_four (local_gram s) hf ha hb)
  rw [mul_sub,← temporal_split,mul_smul_comm,mul_comm (outside _ _)] at h
  exact h

#print axioms temporal_split
#print axioms dot_ceiling
#print axioms outside_lower
#print axioms temporal_reserve
end
end GapChain.Thermal

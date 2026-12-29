import WilsonJump

/-!
The reflected difference of the entire sum at pair j has only
two surviving terms. Integrating gives an exact signed formula.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  {K : ℕ → Bool} {b : ℕ} (h : Grid K b)
  {f : Obs G N} (hf : Kept d (walls b 0) f) (symm : SymmTrace G)
include h hf

theorem flow_kept (m : ℕ) : Kept d K (flow d ct β K b f m) := by
  intro U V
  have k := Kept.mono d hf (h.sub 0)
  have e (i : ℕ) : Kept d K (send d ct β K b f i) := move_keep d ct β K (h.keep i) k
  simp only [flow,ContinuousMap.add_apply,ContinuousMap.smul_apply,k U V,ContinuousMap.sum_apply,
    edge,ContinuousMap.sub_apply,e _ U V]

include symm in
theorem flow_jump {m j : ℕ} (hj : j < m) (U : Field G N) :
    flow d ct β K b f m (flip d ((2*j+1)*b) U) -
      flow d ct β K b f m (flip d (2*j*b) U) = jump d ct β K b j U * f U := by
  have a := same_flips d b h.pos (j := 2*j+1) (k := 2*j) hf (fun _ => by omega) U
  simp only [flow,ContinuousMap.add_apply,ContinuousMap.smul_apply,a,ContinuousMap.sum_apply]
  rw [add_sub_add_left_eq_sub,← sum_sub_distrib,sum_eq_single_of_mem j (mem_range.mpr hj)]
  · simp only [edge,ContinuousMap.sub_apply]
    rw [sub_sub_sub_comm,send_jump d ct β h symm hf,send_jump d ct β h symm hf]
    simp only [↓reduceIte,if_neg (show 2*j+1 ≠ 2*j by omega),
      if_neg (show 2*j ≠ 2*j+1 by omega),jump,ContinuousMap.add_apply]
    ring
  intro i _ ne
  simp only [edge,ContinuousMap.sub_apply]
  rw [sub_sub_sub_comm,send_jump d ct β h symm hf,send_jump d ct β h symm hf]
  simp only [if_neg (show 2*i+1 ≠ 2*j+1 by omega),if_neg (show 2*i ≠ 2*j by omega),
    if_neg (show 2*i ≠ 2*j+1 by omega),if_neg (show 2*i+1 ≠ 2*j by omega),sub_self]

variable [IsProbabilityMeasure (law G N β)] {a : Obs G N} (ha : Stable d K b a)
include ha

theorem tilted_pair (m : ℕ) :
    test (law G N β) (a*f) (flow d ct β K b f m) = 2 * test (law G N β) (a*f) f := by
  rw [flow,map_add,map_smul,map_sum,smul_eq_mul, sum_eq_zero (fun j _ =>
    tilted_base d ct β h hf ha j),add_zero]

include symm in
theorem tilted_edge {m j : ℕ} (hj : j < m) :
    test (law G N β) (a * flow d ct β K b f m) (edge d ct β K b f j) =
      test (law G N β) (a*f) (jump d ct β K b j * f) := by
  let F := flow d ct β K b f m
  have k := flow_kept d ct β h hf m
  have I (i : ℕ) : Integrable (fun U => f U * (a U * F (flip d (i*b) U))) (law G N β) :=
    mul_int _ f (a * F.comp ⟨flip d (i*b),flip_cont d (i*b)⟩)
  rw [edge,map_sub,tilted_send d ct β h hf ha k,tilted_send d ct β h hf ha k,
    ← integral_sub (I _) (I _)]
  change _ = ∫ U, jump d ct β K b j U * f U * (a U * f U) ∂law G N β
  apply integral_congr_ae
  filter_upwards with U
  rw [← mul_sub,← mul_sub,flow_jump d ct β h hf symm hj]
  ring

#print axioms flow_jump
#print axioms tilted_edge
end ObliqueWilson.Wave

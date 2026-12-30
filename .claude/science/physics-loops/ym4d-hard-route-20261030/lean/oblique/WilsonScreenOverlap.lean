import WilsonScreenSix

/-!
A positive fraction common to the six transported densities.
The second difference estimate controls it at the shifted field.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N)

theorem rel_pos (i : Move) (U : Field G N) : 0 < rel β p i U :=
  div_pos (Real.exp_pos _) (Real.exp_pos _)

theorem rel_total (U : Field G N) : back β p 1 U = ∑ i, rel β p i U := by
  simp only [back,push,moved,ContinuousMap.sum_apply,ContinuousMap.mul_apply,
    ContinuousMap.coe_mk,ContinuousMap.one_apply,mul_one]

theorem rel_bound (i : Move) (U : Field G N) : rel β p i U ≤ back β p 1 U := by
  rw [rel_total]
  exact single_le_sum (f := fun j => rel β p j U)
    (fun _ _ => (rel_pos _ _ _ _).le) (mem_univ _)

theorem total_pos (U : Field G N) : 0 < back β p 1 U :=
  (rel_pos β p (0,true) U).trans_le (rel_bound _ _ _ _)

def common : Obs G N :=
  ⟨fun U => 1/(1+back β p 1 U),
    continuous_const.div (continuous_const.add (back β p 1).continuous)
      (fun U => (add_pos one_pos (total_pos β p U)).ne')⟩

theorem common_bounds (U : Field G N) : 0 ≤ common β p U ∧ common β p U ≤ 1 := by
  have := total_pos β p U
  change 0 ≤ 1/(1+back β p 1 U) ∧ 1/(1+back β p 1 U) ≤ 1
  exact ⟨by positivity,(div_le_iff₀ (by positivity)).mpr (by linarith)⟩

theorem moved_rel (hn : 2 ≤ N) (i : Move) (U : Field G N) :
    rel β p i U ≤ 3 * rel β p i (rot β p (reverse i) U) := by
  let V := rot β p (reverse i) U
  have e : rot β p i V = U := by
    have h := unrot β p (reverse i) U
    simpa only [V,reverse,Bool.not_not,Prod.mk.eta] using h
  have h : weight β V * (weight β V / weight β (rot β p i V)) ≤
      Response.price β (choose β) * weight β (rot β p (reverse i) V) :=
    density β (choose β) p i.1.castSucc i.2 i.2 hn V
  rw [e] at h
  have k : Response.price β (choose β) ≤ 3 := by
    have b : 400*(256*Response.price β (choose β)) ≤ 307200 := (calibrated β).2
    linarith
  have v : 0 < weight β V := Real.exp_pos _
  change weight β V / weight β U ≤ 3 * (weight β (rot β p (reverse i) V) / weight β V)
  rw [← mul_div_assoc,le_div_iff₀ v,mul_comm _ (weight β V)]
  exact h.trans (mul_le_mul_of_nonneg_right k (Real.exp_pos _).le)

theorem back_le (hn : 2 ≤ N) (U : Field G N) : back β p (common β p) U ≤ 18 := by
  rw [back,ContinuousMap.sum_apply]
  have h (i : Move) (_ : i ∈ univ) : push β p i (common β p) U ≤ 3 := by
    let V := rot β p (reverse i) U
    have := total_pos β p V
    change rel β p i U * (1/(1+back β p 1 V)) ≤ 3
    rw [← mul_div_assoc,mul_one,div_le_iff₀ (by positivity)]
    linarith only [show rel β p i U ≤ 3 * rel β p i V from moved_rel β p hn i U,
      rel_bound β p i V]
  apply (sum_le_sum h).trans
  norm_num [six]

theorem tangent (U : Field G N) : 13 ≤ 49 * common β p U + back β p 1 U := by
  have := total_pos β p U
  change 13 ≤ 49 * (1/(1+back β p 1 U)) + back β p 1 U
  field_simp
  nlinarith only [sq_nonneg (back β p 1 U-6)]

#print axioms common_bounds
#print axioms moved_rel
#print axioms back_le
#print axioms tangent
end ObliqueWilson.Response.Screen

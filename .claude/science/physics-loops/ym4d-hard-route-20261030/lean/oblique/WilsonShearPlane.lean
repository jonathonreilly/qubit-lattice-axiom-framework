import WilsonShearAxes

/-! No susceptibility input on the two active axes. The quadratic
form bound is simultaneous for all real coefficients on this plane. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B)

theorem odd_sum {c : Site N → ℝ} {j : Fin 4} (h : j = 0 ∨ j = 2)
    (s : ∀ x, c x ≠ 0 → x j = 0) : rotate j (expand c (clover N)) ∈ oddSlab := by
  simp only [Columns.expand,map_sum,map_smul]
  apply Submodule.sum_mem
  intro x _
  by_cases k : c x = 0
  · rw [k,zero_smul]; exact Submodule.zero_mem _
  exact oddSlab.smul_mem _ (along_axis (active h) (s x k))

include per
theorem split {j : Fin 4} (h : j = 0 ∨ j = 2) (c : Site N → ℝ) :
    Q β (expand c (clover N)) ≤ 32 * ∑ t, Q β (expand (part j c t) (clover N)) := by
  rw [← part_expand j c]
  apply operator_bound β per
  intro t
  apply odd_sum h
  intro x hx
  by_contra k
  exact hx (if_neg k)

theorem tensor {js : List (Fin 4)} (axes : ∀ j ∈ js, j = 0 ∨ j = 2)
    {c : Site N → ℝ} (s : supported js c) :
    Q β (expand c (clover N)) ≤ 32 ^ js.length * Q β (clover N) * norm2 c := by
  induction js generalizing c with
  | nil =>
    simpa [Columns.budget] using Columns.tensor β per (js:=[]) List.nodup_nil
      (f:=clover N) (by simp [Columns.based]) s
  | cons j js ih =>
    apply (Shear.split β per (axes j (by simp)) c).trans
    have k : ∀ i ∈ js, i = 0 ∨ i = 2 := fun i a => axes i (List.mem_cons_of_mem j a)
    apply (mul_le_mul_of_nonneg_left
      (sum_le_sum (s:=univ) fun t _ => ih k (part_support j c s t)) (by norm_num : (0:ℝ) ≤ 32)).trans_eq
    rw [← mul_sum,part_norm,List.length_cons,pow_succ]
    ring

theorem along {c : Site N → ℝ} (s : supported [0] c) :
    (∑ d ∈ range B, |cross β 2 (expand c (clover N)) (expand c (clover N)) (2*d)|)
      ≤ 512 * Q β (clover N) * norm2 c := by
  have a := summed β per (odd_sum (j:=2) (Or.inr rfl) (fun x h => s x h 2 (by decide)))
  have b := Shear.tensor β per (by simp : ∀ i : Fin 4, i ∈ [0] → i = 0 ∨ i = 2) s
  norm_num at b
  have v : 0 ≤ chi β B 2 (expand c (clover N)) :=
    div_nonneg (nonneg β _) (Nat.cast_nonneg B)
  linarith only [a,b,v]

theorem plane {c : Site N → ℝ} (s : supported [2,0] c) :
    Q β (expand c (clover N)) ≤ 1024 * Q β (clover N) * norm2 c := by
  have a := Shear.tensor β per (by simp [or_comm] : ∀ i : Fin 4, i ∈ [2,0] → i = 0 ∨ i = 2) s
  norm_num at a
  exact a

#print axioms split
#print axioms along
#print axioms plane
end ObliqueWilson.Time.Shear

import WilsonShearWiden

/-! In one direction the exact loss of reflected variance is a
positive multiple of the variance of the difference. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

variable {a : ℕ} (per : N = 2*B) (lo : 4 ≤ a) (hi : a+4 ≤ B)

include per lo hi in
theorem pos {f : Obs G N} (hf : f ∈ oddSlab) : 0 ≤ V β f (2*a) := by
  rw [← diagonal β per lo hi hf lo le_rfl]
  exact nonneg β _

variable {i : Fin 4} {S T : Fin 4 → ℕ} (axis : i ≠ 2)
    (eq : ∀ j, j ≠ i → S j = T j)

include axis eq in
theorem balance (N : ℕ) [NeZero N] (d : ℕ) :
    ((T i:ℝ)-S i)*(V β (field N S) d - V β (field N T) d) =
    ((T i:ℝ)+S i+1)*V β (field N T - field N S) d := by
  have h := shifted β (Pi.single i 1)
    ((T i:ℝ) • field N T - (S i:ℝ) • field N S) d
  rw [same_source N axis eq,quadratic,quadratic] at h
  linear_combination -h

include per lo hi axis eq in
theorem one_step (lt : S i < T i) (le : T i ≤ 2*S i) :
    V β (field N T) (2*a) ≤ V β (field N S) (2*a) ∧
    V β (field N S) (2*a) ≤ 4 * V β (field N T) (2*a) := by
  have p : 0 < (T i:ℝ)-S i := sub_pos.mpr (by exact_mod_cast lt)
  have q : (T i:ℝ) ≤ 2*S i := by exact_mod_cast le
  have rel := balance β axis eq N (2*a)
  have y := field_odd (N:=N) T
  have x := field_odd (N:=N) S
  have hy := pos β per lo hi y
  constructor
  · apply sub_nonneg.mp
    apply nonneg_of_mul_nonneg_right _ p
    rw [rel]
    exact mul_nonneg (by positivity) (pos β per lo hi (oddSlab.sub_mem y x))
  have g := pos β per lo hi (oddSlab.sub_mem
    (oddSlab.smul_mem (T i:ℝ) y) (oddSlab.smul_mem (S i:ℝ) x))
  rw [quadratic] at g
  have m : (S i:ℝ)*(S i+1)*V β (field N S) (2*a) ≤
      (T i:ℝ)*(T i+1)*V β (field N T) (2*a) := by
    apply le_of_mul_le_mul_left _ p
    linarith only [mul_le_mul_of_nonneg_left g
      (show 0 ≤ (T i:ℝ)+S i+1 by positivity),congrArg (fun x => (T i:ℝ)*S i*x) rel]
  have b : (T i:ℝ)*(T i+1) ≤ 4*((S i:ℝ)*(S i+1)) := by
    nlinarith only [q,Nat.cast_nonneg (S i) (α:=ℝ),
      mul_nonneg (sub_nonneg.mpr q) (show 0 ≤ 2*(S i:ℝ)+T i by positivity)]
  have sp : 0 < S i := by omega
  apply le_of_mul_le_mul_left _ (show 0 < (S i:ℝ)*(S i+1) by positivity)
  linarith only [m,mul_le_mul_of_nonneg_right b hy]

#print axioms pos
#print axioms balance
#print axioms one_step
end Smear
end ObliqueWilson.Time.Shear

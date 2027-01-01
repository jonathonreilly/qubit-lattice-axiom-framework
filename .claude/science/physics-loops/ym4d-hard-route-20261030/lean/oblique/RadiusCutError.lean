import RadiusThreeDifferences

/-! Compare the decorated observable with the cubic insertion. Bound the exponential of the omitted traces. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable (bp : 0 ≤ β) (small : β ≤ 1/100000000000000000000)

omit [NeZero N] in
theorem seed_bound (U : Field G N) : |seed U| ≤ 2 := by
  have h : |loopTrace U| ≤ 1 := su_bound 2 (by decide) _
  rw [seed,abs_mul]
  exact (mul_le_mul h (Shear.bounded (above U)) (abs_nonneg _) zero_le_one).trans_eq (one_mul _)

include bp
omit [NeZero N] in
theorem cut_error (b : β ≤ 1) (U : Field G N) :
    |cutSeed β U - β^3 * insertion U| ≤ 14 * β^4 := by
  let x := throughTime U 0 0
  let y := throughTime U (axisAt N 0) 1
  let z := throughTime U (axisAt N 1) 0
  have h (t i) : |throughTime U t i| ≤ 1 := su_bound 2 (by decide) _
  have e := triple_loss β bp b (h 0 0) (h (axisAt N 0) 1) (h (axisAt N 1) 0)
  have f : cutSeed β U - β^3 * insertion U =
      seed U * (loss β x * loss β y * loss β z - β^3 * (x*y*z)) := by
    unfold cutSeed cut insertion seed source x y z
    ring
  rw [f,abs_mul]
  exact (mul_le_mul (seed_bound U) e (abs_nonneg _) (by norm_num)).trans_eq (by ring)

include small
theorem marks_small :
    β * ((marks N).card:ℝ) ≤ 1 := by
  have p : ((marks N).card:ℝ) ≤ 4800 := by exact_mod_cast count_marks N
  exact (mul_le_mul_of_nonneg_left p bp).trans (by linarith only [small])

theorem sides_bound (B : ℕ) (U : Field G N) :
    |Real.exp (-β * (coupling (selected B (marks N)) U + sheet U)) - 1| ≤ 10080*β := by
  have w := kernel_bound B (marks N) U
  have t : ((marks N).card:ℝ) ≤ 4800 := by exact_mod_cast count_marks N
  have a : |-β * (coupling (selected B (marks N)) U + sheet U)| ≤ β*5040 := by
    rw [abs_mul,abs_neg,abs_of_nonneg bp]
    exact mul_le_mul_of_nonneg_left
      ((abs_add_le _ _).trans ((add_le_add (w.trans t) (sheet_bound U)).trans (by norm_num))) bp
  exact (Real.abs_exp_sub_one_le (a.trans (by linarith only [small]))).trans
    (by linarith only [a])

#print axioms seed_bound
#print axioms cut_error
#print axioms marks_small
#print axioms sides_bound
end Seam
end ObliqueWilson.Time.Staple.Radius

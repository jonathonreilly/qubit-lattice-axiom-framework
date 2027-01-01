import RadiusNinthError

/-! Uniform reflection estimates for arbitrary finite truncation orders. -/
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
variable (bp : 0 ≤ β) (small : β ≤ 1/64000)

def allowance (m : ℕ) : ℝ := cost4 * (4^240 * cost4)^m

theorem allowance_pos (m : ℕ) : 0 < allowance m := by
  have h := lt_of_lt_of_le zero_lt_one cost4_pos
  unfold allowance
  positivity

variable {k m : ℕ} (h : k ≤ m)
include per size h in
theorem bounded_test :
    Price B (selected B (marks N)) (4+4*k) (allowance m) (test k) := by
  have u := selected_upper per (marks N)
  have w (p : Face N) (t : p ∈ patch N) :=
    trace_price _ u p (covers_patch per size p t)
  have l := w _ ground_mem
  rw [show traceFace (ground N) = loopTrace from funext ground_trace] at l
  have c := zero_le_one.trans cost4_pos
  have p : Price B (selected B (marks N)) 4 (4^240*cost4) sheet :=
    (prices u (patch N) traceFace c w).relax u
      (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (count_patch N)) c)
  exact (Price.mul u l (Price.power u p k)).relax u (mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ (one_le_mul_of_one_le_of_one_le (one_le_pow₀ (by norm_num)) cost4_pos) h) c)

include bp h
theorem charge_square (b : β ≤ 1) :
    β^(4+2*m) * TraceApprox.coeff (-β) k ^ 2 ≤
      ((4+4*m).factorial:ℝ) * TraceApprox.coeff β (4+4*k) := by
  have w := pow_le_pow_left₀ (abs_nonneg _) (taylor_small β bp k) 2
  rw [sq_abs,← pow_mul] at w
  refine (mul_le_mul_of_nonneg_left w (pow_nonneg bp _)).trans ?_
  rw [← pow_add]
  have t : ((4+4*k).factorial:ℝ) ≤ ((4+4*m).factorial:ℝ) := by
    exact_mod_cast Nat.factorial_le (by omega : 4+4*k ≤ 4+4*m)
  have q := mul_le_mul_of_nonneg_right t (coeff_pos β bp (4+4*k))
  rw [TraceApprox.coeff,mul_div_cancel₀ _ (by positivity)] at q
  exact (pow_le_pow_of_le_one bp b (by omega : 4+4*k ≤ 4+2*m+k*2)).trans q

include per size small
theorem uniform_term :
    β^(4+2*m) * (termValue β B N k)^2 ≤
      ((4+4*m).factorial:ℝ)*3*allowance m * V β (clover N) 3 := by
  let s := marks N
  let D := reduced β B s
  let F : Fn N := fun U => test k U * source U
  have z := reduced_rp β per bp s
  have a := source_upper per size
  have u := selected_upper per s
  have p := bounded_test per size h
  have q := Price.reflected β u p z bp a
  rw [restored β per s,full_pair β per size] at q
  have j := mul_le_mul_of_nonneg_right
    (charge_square β bp h (by linarith only [small])) (sq_nonneg (moment D F))
  rw [mul_assoc ((4+4*m).factorial:ℝ)] at j
  have w := (extend_rp β _ u z bp).pos _ a
  rw [restored β per s,full_pair β per size] at w
  have r := mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (reduced_mass β per size bp s (marks_medium β bp small)) p.pos) w
  have t := j.trans (mul_le_mul_of_nonneg_left (q.trans r) (by positivity))
  have zp := Information.Z_pos G ct N β
  rw [termValue,pairing,← mul_div_assoc,div_pow,← mul_div_assoc,div_le_iff₀ (pow_pos zp _)]
  unfold D F s at t
  convert! t using 1 <;> ring


#print axioms allowance_pos
#print axioms bounded_test
#print axioms charge_square
#print axioms uniform_term
end Seam
end ObliqueWilson.Time.Staple.Radius

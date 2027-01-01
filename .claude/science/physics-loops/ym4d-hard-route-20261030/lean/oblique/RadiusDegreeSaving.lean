import RadiusCubicTerms

/-! Charge the Taylor coefficients together with the reflection degree. This saves six powers of the coupling. -/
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

include bp
theorem taylor_small (k : ℕ) :
    |TraceApprox.coeff (-β) k| ≤ β^k := by
  rw [TraceApprox.coeff,abs_div,abs_pow,abs_neg,abs_of_nonneg bp,abs_of_nonneg
    (show 0 ≤ (k.factorial:ℝ) by positivity)]
  exact div_le_self (pow_nonneg bp _) (by exact_mod_cast Nat.factorial_pos k)

theorem retain_square (b : β ≤ 1) {k : ℕ} (h : k ≤ 3) :
    β^10 * TraceApprox.coeff (-β) k ^ 2 ≤
      (Nat.factorial 16:ℝ) * TraceApprox.coeff β (4+4*k) := by
  have w := pow_le_pow_left₀ (abs_nonneg _) (taylor_small β bp k) 2
  rw [sq_abs,← pow_mul] at w
  refine (mul_le_mul_of_nonneg_left w (pow_nonneg bp 10)).trans ?_
  rw [← pow_add]
  have t : ((4+4*k).factorial:ℝ) ≤ (Nat.factorial 16:ℝ) := by
    exact_mod_cast Nat.factorial_le (by omega : 4+4*k ≤ 16)
  have q := mul_le_mul_of_nonneg_right t (coeff_pos β bp (4+4*k))
  rw [TraceApprox.coeff,mul_div_cancel₀ _ (by positivity)] at q
  exact (pow_le_pow_of_le_one bp b (by omega : 4+4*k ≤ 10+k*2)).trans q

include per size small
theorem term_control {k : ℕ} (h : k ≤ 3) :
    β^10 * (termValue β B N k)^2 ≤
      (Nat.factorial 16:ℝ)*3*budget * V β (clover N) 3 := by
  let s := marks N
  let D := reduced β B s
  let F : Fn N := fun U => test k U * source U
  have z := reduced_rp β per bp s
  have a := source_upper per size
  have u := selected_upper per s
  have p := test_price per size h
  have q := Price.reflected β u p z bp a
  rw [restored β per s,full_pair β per size] at q
  have j := mul_le_mul_of_nonneg_right
    (retain_square β bp (by linarith only [small]) h) (sq_nonneg (moment D F))
  rw [mul_assoc (Nat.factorial 16:ℝ)] at j
  have w := (extend_rp β _ u z bp).pos _ a
  rw [restored β per s,full_pair β per size] at w
  have r := mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (reduced_mass β per size bp s (marks_small β bp small)) p.pos) w
  have m := j.trans (mul_le_mul_of_nonneg_left (q.trans r) (by positivity))
  have zp := Information.Z_pos G ct N β
  rw [termValue,pairing,← mul_div_assoc,div_pow,← mul_div_assoc,div_le_iff₀ (pow_pos zp _)]
  unfold D F s at m
  convert! m using 1 <;> ring


#print axioms taylor_small
#print axioms retain_square
#print axioms term_control
end Seam
end ObliqueWilson.Time.Staple.Radius

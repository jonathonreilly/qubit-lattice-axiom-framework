import RadiusPolynomialSum

/-! Truncate the spatial exponential after degree eight throughout the full small-coupling interval. -/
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
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

include bp small
theorem ninth_error (U : Field G N) :
    |series β 9 U - Real.exp (-β * sheet U)| ≤ 1/10000000 * β^3 := by
  have e : |-β * sheet U| ≤ 240 * β := by
    rw [abs_mul,abs_neg,abs_of_nonneg bp,mul_comm]
    exact mul_le_mul_of_nonneg_right (sheet_bound U) bp
  have h := Real.exp_bound (e.trans (by linarith only [small])) (by decide : 0 < 9)
  have c : (∑ m ∈ range 9, (-β * sheet U)^m / (m.factorial:ℝ)) = series β 9 U := by
    apply sum_congr rfl
    intro m _
    rw [TraceApprox.coeff,mul_pow,div_mul_eq_mul_div]
  rw [c] at h
  rw [abs_sub_comm]
  have t : (240*β)^9 ≤ 1/10000000 * β^3 := by
    have v := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ bp small 6) (pow_nonneg bp 3)
    linarith only [v,pow_nonneg bp 3]
  refine h.trans ((mul_le_of_le_one_right (by positivity) ?_).trans
    ((pow_le_pow_left₀ (abs_nonneg _) e 9).trans t))
  norm_num [Nat.factorial]

include per size
theorem nine_negative : (∑ k ∈ range 9, termValue β B N k) ≤ -1/100000 * β^3 := by
  have zp := Information.Z_pos G ct N β
  refine (series_sum β per size bp (ninth_error β bp small)).trans ?_
  rw [div_le_iff₀ zp]
  have h := reduced_mass β per size bp (marks N) (marks_medium β bp small)
  have v := mul_le_mul_of_nonneg_left h (show 0 ≤ 2*(1/10000000*β^3) by positivity)
  linarith only [medium_sign β per size bp small,v,mul_nonneg (pow_nonneg bp 3) zp.le]

theorem one_of_nine :
    ∃ k ≤ 8, 1/900000 * β^3 ≤ |termValue β B N k| := by
  have h := nine_negative β per size bp small
  by_contra! n
  have k : ∑ i ∈ range 9, |termValue β B N i| < ∑ _ ∈ range 9, 1/900000 * β^3 := by
    exact sum_lt_sum_of_nonempty (by simp)
      (fun i w => n i (by have := mem_range.mp w; omega))
  rw [sum_const,card_range,nsmul_eq_mul,Nat.cast_ofNat] at k
  have l := (neg_le_abs _).trans_lt ((abs_sum_le_sum_abs _ _).trans_lt k)
  linarith only [l,h]


#print axioms ninth_error
#print axioms nine_negative
#print axioms one_of_nine
end Seam
end ObliqueWilson.Time.Staple.Radius

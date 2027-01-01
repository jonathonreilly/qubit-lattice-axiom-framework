import RadiusCubicWeight

/-! The compensated moment retains a cubic contribution with a uniform sign. -/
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

include per size bp small
theorem compensated_sign :
    (∫ U, compensated β B U * seed U ∂base G N) ≤
      -1/16384 * β^3 * Split.Z G N β := by
  rw [← triple_cut β per size bp]
  refine (cut_Z β per size bp small).trans ?_
  rw [full_mass β per size]
  have a := fixed_lead β per size (by rw [abs_of_nonneg bp]; linarith only [small])
  have h := mul_le_mul_of_nonneg_left a (pow_nonneg bp 3)
  have q : -1/8192 + 20202 * β ≤ -1/16384 := by linarith only [small]
  have t := mul_le_mul_of_nonneg_right q
    (mul_nonneg (pow_nonneg bp 3) (Information.Z_pos G ct N β).le)
  linarith only [h,t]

def cubic (β : ℝ) (U : Field G N) :=
  ∑ k ∈ range 4, TraceApprox.coeff (-β) k * sheet U ^ k

omit per size bp small in
theorem cubic_cont : Continuous (cubic (N:=N) β) :=
  continuous_finsetSum _ (fun k _ => continuous_const.mul (sheet_cont.pow k))

omit per size in
theorem cubic_error (U : Field G N) :
    |cubic β U - Real.exp (-β * sheet U)| ≤ 240^4 * β^4 := by
  have e : |-β * sheet U| ≤ 240 * β := by
    rw [abs_mul,abs_neg,abs_of_nonneg bp,mul_comm]
    exact mul_le_mul_of_nonneg_right (sheet_bound U) bp
  have h := Real.exp_bound (e.trans (by linarith only [small])) (by decide : 0 < 4)
  have c : (∑ m ∈ range 4, (-β * sheet U)^m / (m.factorial:ℝ)) = cubic β U := by
    apply sum_congr rfl
    intro m _
    rw [TraceApprox.coeff,mul_pow,div_mul_eq_mul_div]
  rw [c] at h
  rw [abs_sub_comm,← mul_pow]
  refine h.trans ((mul_le_of_le_one_right (by positivity) ?_).trans
    (pow_le_pow_left₀ (abs_nonneg _) e 4))
  norm_num [Nat.factorial]


#print axioms compensated_sign
#print axioms cubic_cont
#print axioms cubic_error
end Seam
end ObliqueWilson.Time.Staple.Radius

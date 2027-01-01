import RadiusAnyDegree

/-! Explicit finite clover witness throughout the region of superpolynomial suppression for matched data. -/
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

def third_constant : ℝ := (1/900000)^2 / ((Nat.factorial 36:ℝ)*3*allowance 8)

theorem third_constant_pos : 0 < third_constant := by
  have := allowance_pos 8
  unfold third_constant
  positivity

include per size
theorem uniform_third (bp : 0 ≤ β) (small : β ≤ 1/64000) :
    third_constant * β^26 ≤ V β (clover N) 3 := by
  obtain ⟨k,h,w⟩ := one_of_nine β per size bp small
  have r := pow_le_pow_left₀ (by positivity) w 2
  rw [sq_abs] at r
  have t : β^20 * (1/900000 * β^3)^2 ≤
      (Nat.factorial 36:ℝ)*3*allowance 8 * V β (clover N) 3 :=
    (mul_le_mul_of_nonneg_left r (pow_nonneg bp 20)).trans
      (uniform_term β per size bp small h)
  have := allowance_pos 8
  rw [third_constant,div_mul_eq_mul_div,div_le_iff₀ (by positivity)]
  linarith only [t]


#print axioms third_constant_pos
#print axioms uniform_third
end Seam
end ObliqueWilson.Time.Staple.Radius

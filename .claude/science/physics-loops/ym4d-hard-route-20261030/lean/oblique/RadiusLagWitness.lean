import RadiusDegreeSaving

/-! An explicit volume-independent power lower bound for the original periodic SU(2) lag-three clover. -/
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

def strength : ℝ := (1/131072)^2 / ((Nat.factorial 16:ℝ)*3*budget)

theorem strength_pos : 0 < strength := by
  have := budget_pos
  unfold strength
  positivity

include per size bp small
theorem lag_witness : strength * β^16 ≤ V β (clover N) 3 := by
  obtain ⟨k,h,w⟩ := large_term β per size bp small
  have r := pow_le_pow_left₀ (by positivity) w 2
  rw [sq_abs] at r
  have t := (mul_le_mul_of_nonneg_left r (pow_nonneg bp 10)).trans
    (term_control β per size bp small h)
  have := budget_pos
  rw [strength,div_mul_eq_mul_div,div_le_iff₀ (by positivity)]
  linarith only [t]

theorem lag_positive (b : 0 < β) : 0 < V β (clover N) 3 :=
  (mul_pos strength_pos (pow_pos b 16)).trans_le (lag_witness β per size bp small)


#print axioms strength_pos
#print axioms lag_witness
#print axioms lag_positive
end Seam
end ObliqueWilson.Time.Staple.Radius

import RadiusShiftSquare

/-! The absolute product of two energy contrasts mark has a uniform β² estimate in the pressure window, with arbitrary separation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

def amplitude : ℝ := 128 * 3502

variable (bp : 0 ≤ β) (side : β/2 ≤ 2^N) (per : N = 2*B)
include bp side per

theorem absolute_pair (x y : Site N) :
    β^2 * (∫ U, |mark G x U * mark G y U| ∂law G N β) ≤ amplitude^2 := by
  have h := (bound_mark β bp side per x).product (bound_mark β bp side per y)
  have k (U : Field G N) : |β/128 * mark G x U * (β/128 * mark G y U)| =
      (β^2/128^2) * |mark G x U * mark G y U| := by
    rw [show β/128 * mark G x U * (β/128 * mark G y U) =
      β^2/128^2 * (mark G x U * mark G y U) by ring,
      abs_mul,abs_of_nonneg (by positivity : 0 ≤ β^2/128^2)]
  simp_rw [k] at h
  rw [integral_const_mul] at h
  unfold amplitude
  linarith only [h]

theorem cold_pair (y : Site N) :
    β^2 * |ObliqueWilson.pair G β y| ≤ amplitude^2 :=
  le_trans (mul_le_mul_of_nonneg_left abs_integral_le_integral_abs (sq_nonneg β))
    (absolute_pair β bp side per 0 y)

theorem cold_face (p : Face N) :
    β^2 * (∫ U, (energy G U p)^2 ∂law G N β) ≤ (32*3502:ℝ)^2 := by
  have h := (bound_face β bp side per p).square
  simp only [mul_pow,integral_const_mul,div_pow] at h
  linarith only [h]

#print axioms absolute_pair
#print axioms cold_pair
#print axioms cold_face
end Board
end ObliqueWilson.Time.Staple.Radius

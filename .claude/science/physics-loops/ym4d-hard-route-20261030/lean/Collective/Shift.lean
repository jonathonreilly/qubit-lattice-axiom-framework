import Mathlib

/-! The exponential tilt of a Wilson electric kernel is a
translation in the ambient real Hilbert space. -/
open Real
open scoped RealInnerProductSpace
namespace Collective
noncomputable section
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

def electric (β : ℝ) (x y : V) := exp (-(β/2)*‖x-y‖^2)

/-- A linear tilt has an exact quadratic price. The points need
not be unit vectors. The translation can leave the group. -/
theorem tiltShift {β : ℝ} (hβ : 0 < β) (a x y : V) (t : ℝ) :
    exp (t*⟪a,x-y⟫) * electric β x y =
      exp ((t^2*‖a‖^2)/(2*β)) * electric β (x - (t/β) • a) y := by
  unfold electric
  rw [← exp_add, ← exp_add, sub_right_comm x, norm_sub_sq_real (x-y),
    real_inner_smul_right, real_inner_comm a, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  congr 1
  field_simp
  ring

omit [InnerProductSpace ℝ V] in
theorem sameGram (β : ℝ) (x y a : V) :
    electric β (x-a) (y-a) = electric β x y := by
  simp [electric]

/-- Factor the Gaussian into two square-integrable features.
Integration in u removes a factor independent of x and y. -/
theorem electricGram (β : ℝ) (x y u : V) :
    exp (-β * ‖x-u‖^2) * exp (-β * ‖y-u‖^2) =
      electric β x y * exp (-(2*β) * ‖(2:ℝ)⁻¹ • (x+y) - u‖^2) := by
  unfold electric
  rw [← exp_add, ← exp_add]
  congr 1
  simp only [norm_sub_sq_real, norm_smul, Real.norm_eq_abs,
    abs_of_pos (by norm_num : (0:ℝ) < 2⁻¹), real_inner_smul_left, inner_add_left, mul_pow]
  rw [norm_add_sq_real]
  ring

#print axioms tiltShift
#print axioms sameGram
#print axioms electricGram
end
end Collective

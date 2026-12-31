import WilsonShearTen
import WilsonControl

/-! The gapless numerical control remains critical for these
spatial averages along every fixed ray inside the cone. It has
no assertion of Wilson matching or of a physical field theory. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}

namespace Endpoint
variable (v : Fin 3 → ℝ) (hv : ∑ i, v i ^ 2 ≤ 1)

theorem nonzero : Control.data.law.μ ≠ 0 := by
  change Control.μ ≠ 0
  intro h
  have a := Control.mass 1 one_pos
  rw [h,integral_zero_measure] at a
  norm_num at a

def ray (h : ∑ i, v i ^ 2 ≤ 1) : Momentum Control.data where
  k x i := Control.energy x * v i
  measurable i := by unfold Control.energy; fun_prop
  cone x := by
    simp only [mul_pow,← mul_sum]
    exact mul_le_of_le_one_right (sq_nonneg _) h

def kernel (x : ℝ) := x^7 / 15120 * (exp (-x) / denom x v)

theorem reduce (t : ℝ) :
    M (ray v hv) t = ∫ x in Set.Ioi (0:ℝ), x^7 / 15120 * (exp (-(t*x)) / denom (t*x) v) := by
  have a (x : ℝ) : denom t (fun i => Control.energy x * v i) =
      denom (t*Control.energy x) v := by simp only [denom,mul_assoc]
  change (∫ x, exp (-t*Control.energy x) / denom t (fun i => Control.energy x * v i)
    ∂Control.μ) = _
  simp_rw [a,neg_mul]
  exact Control.integrate (fun z => exp (-(t*z)) / denom (t*z) v)

theorem homogeneous (t : ℝ) (ht : 0 < t) :
    t^8 * M (ray v hv) t = M (ray v hv) 1 := by
  have h := integral_comp_mul_left_Ioi' (kernel v) 0 ht
  rw [mul_zero,smul_eq_mul] at h
  rw [reduce,reduce]
  simp only [one_mul]
  refine Eq.trans ?_ h
  rw [← integral_const_mul,← integral_const_mul]
  apply integral_congr_ae
  exact .of_forall fun x => by unfold kernel; ring

theorem boundary :
    (∀ D : ℕ, 5 ≤ D → Nonempty (Rotation StressControl.model D)) ∧
    (∀ t, 0 < t → StressControl.model.signal t = (Control.data.u t).H) ∧
    (∀ᵐ z ∂Control.data.law.μ, Control.data.law.E z ∈ StressControl.model.energy) ∧
    (∀ r : ℝ, 0 < r → 0 < M (ray v hv) r ∧
      256 * M (ray v hv) (2*r) = M (ray v hv) r) ∧ ¬ Gap StressControl.model := by
  refine ⟨StressControl.control.1,Control.common,
    .of_forall fun z => Control.data.law.positive z,?_,StressControl.gapless⟩
  intro r hr
  refine ⟨M_pos _ nonzero hr,?_⟩
  apply mul_left_cancel₀ (show r^8 ≠ 0 by positivity)
  linarith only [homogeneous v hv r hr,homogeneous v hv (2*r) (by positivity)]

#print axioms nonzero
#print axioms homogeneous
#print axioms boundary
end Endpoint
end ObliqueWilson.Time.Shear.Smear

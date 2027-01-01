import ChargeHyperbola
import ChargeMoving

/-! Divide the phase difference before exponentiating. The same
linear energy bound controls all secants on the wide annulus. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {f g : RealVec4 → ℂ} {u z : ℂ} {s b C : ℝ} {S : Set ℂ}

def exponent (s : ℝ) (z : ℂ) (p : RealVec4) : ℂ :=
  Complex.I * ↑(s/2:ℝ) *
    (z * ↑(|p 0| - longitudinal p) - z⁻¹ * ↑(|p 0| + longitudinal p))

def secant (s : ℝ) (z u : ℂ) (p : RealVec4) : ℂ :=
  Complex.I * ↑(s/2:ℝ) *
    (↑(|p 0| - longitudinal p) + z⁻¹*u⁻¹ * ↑(|p 0| + longitudinal p))

theorem wide_ne (hz : z ∈ wide) : z ≠ 0 :=
  norm_pos_iff.mp (lt_trans (by norm_num) hz.1)

theorem reciprocal (hz : z ∈ wide) : ‖z⁻¹‖ ≤ 9 := by
  rw [norm_inv,← one_div,div_le_iff₀ (norm_pos_iff.mpr (wide_ne hz))]
  linarith [show 1/9 < ‖z‖ from hz.1]

theorem exponent_diff (s : ℝ) (hz : z ∈ wide) (hu : u ∈ wide) (p : RealVec4) :
    exponent s u p - exponent s z p = (u-z) * secant s z u p := by
  have a := wide_ne hz
  have b := wide_ne hu
  unfold exponent secant
  field_simp
  ring

theorem secant_bound (hs : 0 ≤ s) (hz : z ∈ wide) (hu : u ∈ wide) (p : RealVec4) :
    ‖secant s z u p‖ ≤ 82*s*|p 0| := by
  obtain ⟨l,h⟩ := abs_le.mp (axis_bound p)
  have k : ‖z⁻¹*u⁻¹‖ ≤ 81 := by
    rw [norm_mul]
    exact (mul_le_mul (reciprocal hz) (reciprocal hu) (norm_nonneg _) (by norm_num)).trans_eq
      (by norm_num)
  rw [secant,norm_mul,norm_mul,Complex.norm_I,one_mul,Complex.norm_real,
    Real.norm_of_nonneg (by positivity)]
  apply (mul_le_mul_of_nonneg_left (norm_add_le _ _) (by positivity : 0 ≤ s/2)).trans
  rw [norm_mul,Complex.norm_real,Complex.norm_real,Real.norm_of_nonneg (sub_nonneg.mpr h),
    Real.norm_of_nonneg (by linarith : 0 ≤ |p 0| + longitudinal p)]
  have r := mul_le_mul_of_nonneg_right k
    (show 0 ≤ |p 0| + longitudinal p by linarith)
  have g : |p 0| - longitudinal p + ‖z⁻¹*u⁻¹‖ * (|p 0| + longitudinal p) ≤
      164 * |p 0| := by linarith
  exact (mul_le_mul_of_nonneg_left g (by positivity : 0 ≤ s/2)).trans_eq (by ring)

theorem exponent_deriv (s : ℝ) (hz : z ∈ wide) (p : RealVec4) :
    HasDerivAt (fun w => exponent s w p) (secant s z z p) z := by
  have a := hasDerivAt_id' z
  have b := (a.inv (wide_ne hz)).mul_const (↑(|p 0| + longitudinal p) : ℂ)
  have h := ((a.mul_const (↑(|p 0| - longitudinal p) : ℂ)).sub b).const_mul
    (Complex.I * ↑(s/2:ℝ))
  convert h using 1 <;> first | rfl | (unfold secant; ring)

theorem exp_difference (a b c : ℂ) (p : 0 ≤ C)
    (h : ‖c * Complex.exp a‖ ≤ C) (k : ‖c * Complex.exp b‖ ≤ C) :
    ‖c * Complex.exp a - c * Complex.exp b‖ ≤ 2*C*‖a-b‖ := by
  rcases le_total ‖a-b‖ 1 with t|t
  · rw [show c * Complex.exp a - c * Complex.exp b =
        c * Complex.exp b * (Complex.exp (a-b) - 1) by
          rw [mul_sub,mul_one,mul_assoc,← Complex.exp_add,add_sub_cancel],norm_mul]
    exact (mul_le_mul k (Complex.norm_exp_sub_one_le t) (norm_nonneg _) p).trans_eq (by ring)
  · exact (norm_sub_le _ _).trans ((add_le_add h k).trans
      (by nlinarith [mul_le_mul_of_nonneg_left t p]))

#print axioms exponent_diff
#print axioms secant_bound
#print axioms exponent_deriv
#print axioms exp_difference
end StressCharge.Wightman

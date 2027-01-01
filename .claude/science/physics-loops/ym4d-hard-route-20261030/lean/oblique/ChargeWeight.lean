import Mathlib

/-! A holomorphic exponential weight for the two orders of a local
matrix element on a complex hyperbola. The Laurent modes have degrees
one and two, with a real constant chosen for strict gain at −i. -/
noncomputable section
open Filter Topology Complex
namespace StressCharge.Annulus

def angle (z : ℂ) : ℝ := z.im / ‖z‖

def weight (z : ℂ) : ℂ :=
  ↑(3/2:ℝ) - Complex.I * (z-z⁻¹) * ↑(1/2:ℝ) - (z*z+z⁻¹*z⁻¹) * ↑(1/40:ℝ)

theorem center : (weight (-I)).re = 11/20 := by
  norm_num [weight,inv_neg,inv_I,Complex.mul_re,Complex.mul_im]

theorem reflect (z : ℂ) : weight (-(z⁻¹)) = weight z := by
  simp only [weight,inv_neg,inv_inv]
  ring

theorem reflect_angle (z : ℂ) : angle (-(z⁻¹)) = angle z := by
  by_cases h : z = 0
  · simp [h,angle]
  rw [angle,angle,neg_im,inv_im,norm_neg,norm_inv,normSq_eq_norm_sq]
  have p := norm_pos_iff.mpr h
  field_simp

theorem circle (z : ℂ) (h : ‖z‖ = 8) :
    (weight z).re =
      3/2 + 65/16 * angle z - 4097/2560 * (1-2*angle z^2) := by
  have a := Complex.sq_norm_sub_sq_re z
  rw [h] at a
  simp only [weight,Complex.sub_re,Complex.mul_re,Complex.mul_im,Complex.add_re,
    Complex.sub_im,Complex.ofReal_re,Complex.ofReal_im,Complex.I_re,Complex.I_im,
    Complex.inv_re,Complex.inv_im,Complex.normSq_eq_norm_sq,angle,h]
  linarith

theorem perimeter (z : ℂ) (h : ‖z‖ = 8 ∨ ‖z‖ = 1/8) :
    (weight z).re =
      3/2 + 65/16 * angle z - 4097/2560 * (1-2*angle z^2) := by
  rcases h with h|h
  · exact circle _ h
  · have e := circle (-(z⁻¹)) (by rw [norm_neg,norm_inv,h]; norm_num)
    rwa [reflect,reflect_angle] at e

def rate (y : ℝ) := if 0 ≤ y then -8*y else -y/2

theorem safe (z : ℂ) (h : ‖z‖ = 8 ∨ ‖z‖ = 1/8) :
    rate (angle z) + (weight z).re ≤ 0 := by
  have a : |angle z| ≤ 1 := by
    rw [angle,abs_div,abs_of_nonneg (norm_nonneg _)]
    exact div_le_one_of_le₀ (abs_im_le_norm _) (norm_nonneg _)
  obtain ⟨l,u⟩ := abs_le.mp a
  rw [perimeter z h,rate]
  split <;> nlinarith

#print axioms center
#print axioms perimeter
#print axioms safe
end StressCharge.Annulus

import Mathlib

/-! Absorb the error of transporting just the linear factor
in the cubic term. One can take the direct sum of the L² spaces
of all internal faces for V. -/
open scoped RealInnerProductSpace
namespace Collective
noncomputable section

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- X is the linear curl, F the full chord, Q the quadratic
term including its small coefficient, and G the coupled Gaussian
curl. D is relative entropy. The normalizer is kept signed in a. -/
theorem signedEntropy (X F Q G : V) {D a B : ℝ}
    (density : 2*D ≤ 2*a + ‖X‖^2 - ‖F‖^2)
    (cost : ‖X-G‖^2 ≤ 2*D) (pair : -⟪G, Q⟫ ≤ B) :
    D ≤ 2*a + 2*B + 2*‖Q‖^2 + 2*‖X‖*‖F-X-Q‖ := by
  have h := sq_nonneg ‖F-X‖
  rw [norm_sub_sq_real, real_inner_comm] at h
  have t := sq_nonneg ‖X-G + (2:ℝ) • Q‖
  rw [norm_add_sq_real, real_inner_smul_right, inner_sub_left, norm_smul,
      Real.norm_eq_abs, abs_of_pos (by norm_num : (0:ℝ)<2), mul_pow] at t
  have rem : -⟪X,F-X-Q⟫ ≤ ‖X‖*‖F-X-Q‖ := by
    refine (neg_le_abs _).trans ?_
    rw [← Real.norm_eq_abs]
    exact norm_inner_le_norm _ _
  rw [inner_sub_right, inner_sub_right, real_inner_self_eq_norm_sq] at rem
  linarith only [density, cost, pair, rem, t, h]

/-- Lower-normalizer trial with zero signed cubic by parity. -/
theorem symmetricTrial (X F Q : V) (parity : ⟪X, Q⟫ = 0) :
    ‖F‖^2 - ‖X‖^2 ≤ ‖F-X‖^2 + 2*‖X‖*‖F-X-Q‖ := by
  have rem : ⟪X,F-X-Q⟫ ≤ ‖X‖*‖F-X-Q‖ := by
    refine (le_abs_self _).trans ?_
    rw [← Real.norm_eq_abs]
    exact norm_inner_le_norm _ _
  rw [inner_sub_right, inner_sub_right, real_inner_self_eq_norm_sq, parity] at rem
  rw [norm_sub_sq_real, real_inner_comm]
  linarith

/-- If the upper entropy calculation retains its signed log
normalizer, nonnegativity gives the other side of the pressure
bound with the very same error. -/
theorem pressureInterval {D Z ZG A E : ℝ} (pos : 0 ≤ D)
    (low : ZG-Z ≤ A) (high : D ≤ 2*(ZG-Z)+E) :
    |Z-ZG| ≤ max A (E/2) ∧ D ≤ 2*A+E := by
  rw [abs_le]
  exact ⟨⟨by linarith [le_max_left A (E/2)], by linarith [le_max_right A (E/2)]⟩,
    by linarith⟩

#print axioms signedEntropy
#print axioms symmetricTrial
#print axioms pressureInterval
end
end Collective

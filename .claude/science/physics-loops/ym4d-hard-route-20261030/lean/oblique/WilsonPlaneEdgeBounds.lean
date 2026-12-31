import WilsonSliceCurvatureSum

/-! At a dyadic endpoint the edge controls the last weighted
pairing. No ratios of observables are used. -/
noncomputable section
namespace ObliqueWilson.Time.Curvature

variable {n : ℕ} (big : 8 ≤ n)
include big

theorem product_lower : (n:ℝ)^8 ≤ 128 * (U (n+1) - U n) := by
  have e : (8:ℝ) ≤ n := by exact_mod_cast big
  have h : ((n:ℝ)/2)^7 ≤ H n := by
    have a : (0:ℝ) ≤ n-3 := by linarith
    have b : (0:ℝ) ≤ n-2 := by linarith
    have c : (0:ℝ) ≤ n-1 := by linarith
    unfold H
    simp only [pow_succ,pow_zero,one_mul]
    gcongr <;> linarith
  have y : U (n+1)-U n = 9*H n*(n+4:ℝ) := by simp only [U,H,Nat.cast_succ]; ring
  rw [y]
  linarith only [mul_le_mul_of_nonneg_right h (Nat.cast_nonneg (α:=ℝ) n),
    (by positivity : 0 ≤ ((n:ℝ)/2)^7).trans h, (by positivity : (0:ℝ) ≤ n^8)]

theorem product_upper : U (n+1) ≤ (2*(n:ℝ))^9 := by
  have e : (8:ℝ) ≤ n := by exact_mod_cast big
  have a : (0:ℝ) ≤ n+1-4 := by linarith
  have b : (0:ℝ) ≤ n+1-3 := by linarith
  have c : (0:ℝ) ≤ n+1-2 := by linarith
  have d : (0:ℝ) ≤ n+1-1 := by linarith
  simp only [U,H,Nat.cast_succ,pow_succ,pow_zero,one_mul]
  conv_lhs => simp only [← mul_assoc]
  gcongr <;> linarith

theorem edge_sides (f : ℕ → ℝ) (h : falls f (n+1)) :
    (n:ℝ)^8 * f n ≤ 128 * edge f n ∧ edge f n ≤ (2*(n:ℝ))^9 * f n := by
  have v := h.2 n (n+1) (by omega) (by omega) le_rfl
  have p := h.1.trans v
  have u := U_nn (show 4 ≤ n by omega)
  unfold edge
  constructor
  · linarith only [mul_le_mul_of_nonneg_right (product_lower big) p,
      mul_le_mul_of_nonneg_left v u]
  exact (sub_le_self _ (mul_nonneg u h.1)).trans (mul_le_mul_of_nonneg_right (product_upper big) p)

#print axioms product_lower
#print axioms product_upper
#print axioms edge_sides
end ObliqueWilson.Time.Curvature

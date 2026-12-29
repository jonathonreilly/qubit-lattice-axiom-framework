import Mathlib

/-! A quadratic cost for the skew part of a perturbation of a
positive operator. Use the real inner product also on the real
space underlying a complex Hilbert space. -/
open Real Finset
open scoped RealInnerProductSpace
namespace Collective
noncomputable section

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Midpoint and half difference of a left and a right unit vector.
The bound is quadratic in the size of B. -/
theorem skewPair (H B : V →ₗ[ℝ] V)
    (pos : ∀ v, 0 ≤ ⟪v, H v⟫)
    (sym : ∀ u v, ⟪u, H v⟫ = ⟪v, H u⟫)
    (skew : ∀ u v, ⟪u, B v⟫ = -⟪v, B u⟫)
    (w z : V) (unit : ‖w‖^2 + ‖z‖^2 = 1)
    (s : ℝ) (hs : s = ⟪w+z, (H+B) (w-z)⟫) (hs0 : 0 ≤ s) :
    s^2 ≤ ‖H w‖^2 + 4*‖B w‖^2 := by
  have cs (a b : V) : ⟪a, b⟫ ≤ ‖a‖ * ‖b‖ := by
    exact (le_abs_self _).trans (by rw [← Real.norm_eq_abs]; exact norm_inner_le_norm a b)
  have diag (x : V) : ⟪x, B x⟫ = 0 := by linarith [skew x x]
  have bound : s ≤ ‖w‖ * ‖H w‖ + 2 * ‖z‖ * ‖B w‖ := by
    simp only [LinearMap.add_apply, map_sub, inner_add_left, inner_add_right,
      inner_sub_right, diag] at hs
    linarith only [hs, sym w z, skew w z, pos z,
      cs w (H w), cs z (B w)]
  refine (pow_le_pow_left₀ hs0 bound 2).trans ?_
  rw [← one_mul (‖H w‖^2 + 4*‖B w‖^2), ← unit]
  nlinarith only [sq_nonneg (2 * ‖w‖ * ‖B w‖ - ‖z‖ * ‖H w‖)]

/-- Power-sum triangle inequality with positive upper bounds. -/
theorem powerAdd {I : Type*} (s : Finset I) (a b : I → ℝ) (p : ℕ)
    {L R : ℝ} (hl : 0 < L) (hr : 0 < R)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (left : ∑ i ∈ s, a i ^ p ≤ L ^ p) (right : ∑ i ∈ s, b i ^ p ≤ R ^ p) :
    ∑ i ∈ s, (a i + b i)^p ≤ (L+R)^p := by
  let t := L / (L+R)
  let u := R / (L+R)
  have ht : 0 ≤ t := by unfold t; positivity
  have hu : 0 ≤ u := by unfold u; positivity
  have htu : t + u = 1 := by unfold t u; field_simp
  have step (i : I) (hi : i ∈ s) :
      (a i + b i)^p / (L+R)^p ≤ t*(a i ^ p / L^p) + u*(b i ^ p / R^p) := by
    have mem (x y : ℝ) (hx : 0 ≤ x) (hy : 0 < y) : x/y ∈ Set.Ici (0:ℝ) :=
      div_nonneg hx hy.le
    have h := (convexOn_pow (𝕜 := ℝ) p).2
      (mem _ _ (ha i hi) hl) (mem _ _ (hb i hi) hr) ht hu htu
    simp only [smul_eq_mul] at h
    rw [show t * (a i / L) + u * (b i / R) = (a i + b i)/(L+R) by
          unfold t u; field_simp, div_pow, div_pow, div_pow] at h
    exact h
  have bound := sum_le_sum step
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, ← sum_div, ← sum_div, ← sum_div] at bound
  apply (div_le_one (by positivity : 0 < (L+R)^p)).mp
  refine bound.trans ?_
  have l := mul_le_mul_of_nonneg_left ((div_le_one (by positivity)).mpr left) ht
  have r := mul_le_mul_of_nonneg_left ((div_le_one (by positivity)).mpr right) hu
  linarith only [l,r,htu]

/-- Finite singular pairs for the sum H+B. For the Schatten
application the two power-sum hypotheses follow from the frame
inequality for their midpoints. -/
theorem skewSums {I : Type*} (t : Finset I) (H B : V →ₗ[ℝ] V)
    (pos : ∀ v, 0 ≤ ⟪v, H v⟫)
    (sym : ∀ u v, ⟪u, H v⟫ = ⟪v, H u⟫)
    (skew : ∀ u v, ⟪u, B v⟫ = -⟪v, B u⟫)
    (w z : I → V) (s : I → ℝ)
    (unit : ∀ i ∈ t, ‖w i‖^2 + ‖z i‖^2 = 1)
    (hs : ∀ i ∈ t, s i = ⟪w i+z i, (H+B) (w i-z i)⟫)
    (hs0 : ∀ i ∈ t, 0 ≤ s i)
    (p : ℕ) {L R : ℝ} (hl : 0 < L) (hr : 0 < R)
    (left : ∑ i ∈ t, ‖H (w i)‖^(2*p) ≤ L ^ p)
    (right : ∑ i ∈ t, ‖B (w i)‖^(2*p) ≤ R ^ p) :
    ∑ i ∈ t, s i ^ (2*p) ≤ (L + 4*R)^p := by
  have h := powerAdd t (fun i => ‖H (w i)‖^2) (fun i => 4*‖B (w i)‖^2)
    p hl (show 0 < 4*R by positivity)
    (fun i _ => sq_nonneg _) (fun i _ => by positivity)
    (by simpa only [pow_mul] using left)
    (by simp only [mul_pow, ← mul_sum, ← pow_mul]
        exact mul_le_mul_of_nonneg_left right (by positivity))
  refine le_trans (sum_le_sum fun i hi => ?_) h
  rw [pow_mul]
  exact pow_le_pow_left₀ (sq_nonneg _)
    (skewPair H B pos sym skew (w i) (z i) (unit i hi) (s i) (hs i hi) (hs0 i hi)) p

#print axioms skewPair
#print axioms powerAdd
#print axioms skewSums
end
end Collective

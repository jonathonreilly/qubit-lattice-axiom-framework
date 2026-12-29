import Frame

/-! A single diagonal weight in the even or odd power sum of
singular values of the compressed cross Gram operator. -/
open Finset
open scoped RealInnerProductSpace
namespace Collective
noncomputable section

/-- Singular pairs give a real matrix element between two
feature vectors. The left and right families may differ. For a
complex feature space use the underlying real inner product. -/
theorem crossTrace {I J V : Type*} [Fintype J]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (s : Finset I) (a b : J → ℝ) (w u : I → J → ℝ)
    (x y : I → V) (σ : I → ℝ) (p : ℕ) (hp : 0 < p)
    (ha : ∀ j, 0 ≤ a j)
    (hw : ∀ i ∈ s, ∀ j, 0 ≤ w i j) (hu : ∀ i ∈ s, ∀ j, 0 ≤ u i j)
    (rw' : ∀ i ∈ s, ∑ j, w i j ≤ 1) (ru : ∀ i ∈ s, ∑ j, u i j ≤ 1)
    (cw : ∀ j, ∑ i ∈ s, w i j ≤ b j) (cu : ∀ j, ∑ i ∈ s, u i j ≤ b j)
    (left : ∀ i ∈ s, ‖x i‖^2 = ∑ j, w i j * a j)
    (right : ∀ i ∈ s, ‖y i‖^2 = ∑ j, u i j * a j)
    (value : ∀ i ∈ s, σ i = ⟪x i, y i⟫) (pos : ∀ i ∈ s, 0 ≤ σ i) :
    ∑ i ∈ s, σ i ^ p ≤ ∑ j, b j * a j ^ p := by
  let W := fun i j => (w i j + u i j)/2
  have row (i : I) (hi : i ∈ s) : ∑ j, W i j ≤ 1 := by
    simp only [W, ← sum_div, sum_add_distrib]
    linarith [rw' i hi, ru i hi]
  have col (j : J) : ∑ i ∈ s, W i j ≤ b j := by
    simp only [W, ← sum_div, sum_add_distrib]
    linarith [cw j, cu j]
  have nn (i : I) (hi : i ∈ s) (j : J) : 0 ≤ W i j :=
    div_nonneg (add_nonneg (hw i hi j) (hu i hi j)) (by norm_num)
  refine le_trans (sum_le_sum fun i hi => ?_) (framePower s a b W p hp ha nn row col)
  refine pow_le_pow_left₀ (pos i hi) ?_ p
  have h := sq_nonneg ‖x i - y i‖
  rw [norm_sub_sq_real, left i hi, right i hi, ← value i hi] at h
  simp only [W, div_mul_eq_mul_div, add_mul, ← sum_div, sum_add_distrib]
  linarith

#print axioms crossTrace
end
end Collective

import Mathlib

/-! Jensen for spectral weights of a contraction frame. -/
open Finset
namespace Collective
noncomputable section

/-- The weights need only sum to at most one. A zero entry
carries the unused mass. -/
theorem weightPower {J : Type*} [Fintype J] (a w : J → ℝ)
    (p : ℕ) (hp : 0 < p) (ha : ∀ j, 0 ≤ a j)
    (hw : ∀ j, 0 ≤ w j) (row : ∑ j, w j ≤ 1) :
    (∑ j, w j * a j)^p ≤ ∑ j, w j * a j ^ p := by
  let W : Option J → ℝ
    | none => 1 - ∑ j, w j
    | some j => w j
  let A : Option J → ℝ
    | none => 0
    | some j => a j
  have nonneg : ∀ i ∈ univ, 0 ≤ W i := by
    intro i _
    cases i with
    | none => exact sub_nonneg.mpr row
    | some j => exact hw j
  have total : ∑ i, W i = 1 := by simp [Fintype.sum_option, W]
  have mem : ∀ i ∈ univ, A i ∈ Set.Ici (0:ℝ) := by
    intro i _
    cases i with
    | none => exact (show (0:ℝ) ≤ 0 from le_rfl)
    | some j => exact ha j
  have h := (convexOn_pow p).map_sum_le nonneg total mem
  simpa [smul_eq_mul, Fintype.sum_option, W, A, zero_pow hp.ne'] using h

/-- The column sums bound the total contribution of each
spectral value. For a projection these are its diagonal entries. -/
theorem framePower {I J : Type*} [Fintype J] (s : Finset I)
    (a b : J → ℝ) (w : I → J → ℝ)
    (p : ℕ) (hp : 0 < p) (ha : ∀ j, 0 ≤ a j)
    (hw : ∀ i ∈ s, ∀ j, 0 ≤ w i j)
    (row : ∀ i ∈ s, ∑ j, w i j ≤ 1)
    (col : ∀ j, ∑ i ∈ s, w i j ≤ b j) :
    ∑ i ∈ s, (∑ j, w i j * a j)^p ≤ ∑ j, b j * a j ^ p := by
  refine (sum_le_sum fun i hi => weightPower a (w i) p hp ha (hw i hi) (row i hi)).trans ?_
  rw [sum_comm]
  refine sum_le_sum fun j _ => ?_
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right (col j) (pow_nonneg (ha j) p)

#print axioms weightPower
#print axioms framePower
end
end Collective

import Mathlib

/-! A time-dependent weight in a symmetric quadratic form. -/
open Finset Real
namespace Collective
noncomputable section

theorem edgeCost {a b d : ℝ} (ha : 0 ≤ a) (hd : 0 ≤ d)
    (ab : a ≤ (1+d)*b) (ba : b ≤ (1+d)*a) :
    (a-b)^2 ≤ d^2*a*b := by
  have s : |a-b| ≤ d*a := by
    rw [abs_le]
    rcases le_total a b with h | h <;> constructor <;> nlinarith
  have t : |a-b| ≤ d*b := by
    rw [abs_le]
    rcases le_total a b with h | h <;> constructor <;> nlinarith
  rw [← sq_abs, sq]
  exact (mul_le_mul s t (abs_nonneg _) (by positivity)).trans_eq (by ring)

theorem edgeForm {a b d h x y : ℝ}
    (cost : h ≠ 0 → (a-b)^2 ≤ d^2*a*b) :
    2*(h*(a*x)*(b*y)) - d^2*(|h| * ((a*x)^2 + (b*y)^2)) ≤
      a^2*x*h*y + b^2*y*h*x := by
  by_cases z : h = 0
  · simp [z]
  have bound := mul_le_mul_of_nonneg_right (cost z) (abs_nonneg (h*x*y))
  have u : -(a-b)^2*(h*x*y) ≤ (a-b)^2*|h*x*y| := by
    rw [neg_mul, ← mul_neg]
    exact mul_le_mul_of_nonneg_left (neg_le_abs _) (sq_nonneg _)
  have l : 2*a*b*|x| * |y| ≤ (a*x)^2 + (b*y)^2 := by
    have t := sq_nonneg (a*|x| - b*|y|)
    rw [sub_sq, mul_pow, mul_pow, sq_abs, sq_abs] at t
    linarith
  have r := mul_le_mul_of_nonneg_left l (show 0 ≤ d^2*|h| by positivity)
  have s := u.trans bound
  rw [abs_mul, abs_mul] at s
  linarith only [s, r, show 0 ≤ d^2*|h| * ((a*x)^2+(b*y)^2) by positivity]

/-- An arbitrary symmetric form. Only edges in its support need
the two bounds on the ratios of the weights. -/
theorem weightedForm {I : Type*} [Fintype I] (H : I → I → ℝ) (w x : I → ℝ)
    {m c d : ℝ} (sym : ∀ i j, H i j = H j i)
    (lower : ∀ v : I → ℝ, m * ∑ i, (v i)^2 ≤ ∑ i, ∑ j, H i j * v i * v j)
    (rows : ∀ i, ∑ j, |H i j| ≤ c)
    (hd : 0 ≤ d) (hw : ∀ i, 0 ≤ w i)
    (ratio : ∀ i j, H i j ≠ 0 → w i ≤ (1+d)*w j) :
    (m-d^2*c) * ∑ i, (w i*x i)^2 ≤ ∑ i, ∑ j, (w i)^2*x i*H i j*x j := by
  let Q := fun i j => H i j*(w i*x i)*(w j*x j)
  let D := fun i j => |H i j| * (w i*x i)^2
  let W := fun i j => (w i)^2*x i*H i j*x j
  have cross (i j : I) :
      2 * Q i j - d^2*(D i j + D j i) ≤ W i j + W j i := by
    dsimp [Q,D,W]
    rw [← sym i j, ← mul_add]
    apply edgeForm
    intro nz
    exact edgeCost (hw i) hd (ratio i j nz) (ratio j i (by rwa [← sym i j]))
  have bound : ∑ i, ∑ j, D i j ≤ c * ∑ i, (w i*x i)^2 := by
    rw [mul_sum]
    refine sum_le_sum fun i _ => ?_
    dsimp [D]
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (rows i) (sq_nonneg _)
  have step := sum_le_sum (s := univ) fun i _ => sum_le_sum (s := univ) fun j _ => cross i j
  simp only [sum_sub_distrib, sum_add_distrib, ← mul_sum] at step
  have flip (f : I → I → ℝ) : ∑ i, ∑ j, f j i = ∑ i, ∑ j, f i j := sum_comm
  rw [flip D, flip W] at step
  have l : m * ∑ i, (w i*x i)^2 ≤ ∑ i, ∑ j, Q i j := lower (fun i => w i*x i)
  change _ ≤ ∑ i, ∑ j, W i j
  linarith only [step, l, mul_le_mul_of_nonneg_left bound (sq_nonneg d)]

#print axioms edgeCost
#print axioms edgeForm
#print axioms weightedForm
end
end Collective

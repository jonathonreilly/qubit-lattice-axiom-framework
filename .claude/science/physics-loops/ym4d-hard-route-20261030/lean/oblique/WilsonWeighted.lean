import WilsonSums

/-!
From a dissipative estimate at the even times to the original
fourth-power weights at all times. There is no loss proportional
to the number of scales at the critical power.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Wave

theorem fourth_step (j : ℕ) (x y r : ℝ) (xp : 0 ≤ x)
    (drop : ((j:ℝ)+4)^2*y ≤ (j:ℝ)^2*x + 4*r) :
    count 4 j * x + ((j:ℝ)+4)^4 * y ≤
      ((j:ℝ)+3)^4 * x + 4 * ((j:ℝ)+4)^2 * r := by
  have a : count 4 j + (j:ℝ)^2 * (j+4:ℝ)^2 ≤ ((j:ℝ)+3)^4 := by
    unfold count
    linarith only [Nat.cast_nonneg (α := ℝ) j, sq_nonneg (j:ℝ)]
  linarith only [mul_le_mul_of_nonneg_right a xp, mul_le_mul_of_nonneg_left drop
    (sq_nonneg ((j:ℝ)+4))]

theorem fourth_sum (c r : ℕ → ℝ) (cp : ∀ j, 0 ≤ c j)
    (anti : Antitone c) (n : ℕ)
    (step : ∀ j < n, ((j:ℝ)+4)^2*c (2*(j+1)) ≤ (j:ℝ)^2*c (2*j) + 4*r j) :
    ∑ j ∈ range n, count 4 j * c j ≤
      16 * (81 * c 0 + 4 * ∑ j ∈ range n, ((j:ℝ)+4)^2 * r j) := by
  have a (m : ℕ) (hm : m ≤ n) :
      (∑ j ∈ range (2*m), count 4 j * c j) + 16 * ((m:ℝ)+3)^4 * c (2*m) ≤
        16 * (81 * c 0 + 4 * ∑ j ∈ range m, ((j:ℝ)+4)^2 * r j) := by
    induction m with
    | zero => norm_num; linarith
    | succ m ih =>
      have e : count 4 (2*m) + count 4 (2*m+1) = 16 * count 4 m := by
        unfold count
        push_cast
        ring
      have l := mul_le_mul_of_nonneg_left
        (anti (show 2*m ≤ 2*m+1 by omega)) (count_nn 4 (2*m+1))
      have f := fourth_step m _ _ _ (cp _) (step m hm)
      have p := congrArg (fun a : ℝ => a * c (2*m)) e
      rw [show 2*(m+1) = 2*m+1+1 by omega,sum_range_succ,sum_range_succ,
        sum_range_succ,Nat.cast_succ]
      rw [show 2*m+1+1 = 2*(m+1) by omega]
      linarith only [ih (by omega),l,f,p]
  have l : (∑ j ∈ range n, count 4 j * c j) ≤ ∑ j ∈ range (2*n), count 4 j * c j :=
    sum_le_sum_of_subset_of_nonneg (range_mono (by omega))
      (fun i _ _ => mul_nonneg (count_nn _ _) (cp _))
  exact l.trans ((le_add_of_nonneg_right (mul_nonneg (by positivity) (cp _))).trans
    (a n le_rfl))

#print axioms fourth_sum
end ObliqueWilson.Wave

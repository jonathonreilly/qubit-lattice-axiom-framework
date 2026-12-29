import Mathlib

/-! Local replacement on a pinned array. All energies below are sums
of squared chords. The geometric input is a family of paths to the
observed boundary and a bound on their edge multiplicities. -/
open Finset MeasureTheory Real
namespace Collective
noncomputable section

/-- One transport path of length k. The last site's error is zero. -/
theorem pathBound (k : ℕ) (x d : ℕ → ℝ) (η : ℝ)
    (stop : x k = 0) (start : 0 ≤ x 0)
    (step : ∀ i < k, x i ≤ d i + η + x (i+1)) :
    x 0 ^ 2 ≤ 2 * k * ((∑ i ∈ range k, d i ^ 2) + k * η ^ 2) := by
  have h : x 0 ≤ ∑ i ∈ range k, (d i + η) := by
    calc
      _ = ∑ i ∈ range k, (x i - x (i+1)) := by rw [sum_range_sub', stop, sub_zero]
      _ ≤ _ := sum_le_sum fun i hi => by linarith [step i (mem_range.mp hi)]
  have s : (∑ i ∈ range k, (d i + η))^2 ≤
      ((range k).card : ℝ) * ∑ i ∈ range k, (d i + η)^2 :=
    sq_sum_le_card_mul_sum_sq
  rw [card_range] at s
  have t : (∑ i ∈ range k, (d i + η)^2) ≤
      2 * ((∑ i ∈ range k, d i ^ 2) + k * η ^ 2) := by
    calc
      _ ≤ ∑ i ∈ range k, 2 * (d i ^ 2 + η ^ 2) :=
        sum_le_sum fun i _ => by nlinarith [sq_nonneg (d i - η)]
      _ = _ := by rw [← mul_sum, sum_add_distrib, sum_const, card_range, nsmul_eq_mul]
  exact (pow_le_pow_left₀ start h 2).trans (s.trans
    ((mul_le_mul_of_nonneg_left t (by positivity)).trans_eq (by ring)))

/-- W indexes sites to control, E the bonds incident to the larger
box. Paths are simple. At most b sites charge any given bond. -/
theorem pathSum {V E : Type*} [DecidableEq E] (W : Finset V) (edges : Finset E)
    (path : V → Finset E) (z : V → ℝ) (cost : E → ℝ) {b η : ℝ}
    (hb : 0 ≤ b) (hc : ∀ e ∈ edges, 0 ≤ cost e)
    (hin : ∀ v ∈ W, path v ⊆ edges)
    (budget : ∀ e ∈ edges, (W.filter fun v => e ∈ path v).card ≤ b)
    (one : ∀ v ∈ W, z v ≤ 2*b*((∑ e ∈ path v, cost e) + b*η^2)) :
    (∑ v ∈ W, z v) ≤ 2*b^2*((∑ e ∈ edges, cost e) + W.card*η^2) := by
  classical
  have h : (∑ v ∈ W, ∑ e ∈ path v, cost e) ≤ b * ∑ e ∈ edges, cost e := by
    calc
      _ = ∑ v ∈ W, ∑ e ∈ edges, if e ∈ path v then cost e else 0 := by
        refine sum_congr rfl fun v hv => ?_
        rw [← sum_filter, filter_mem_eq_inter, inter_eq_right.mpr (hin v hv)]
      _ = ∑ e ∈ edges, ∑ v ∈ W, if e ∈ path v then cost e else 0 := sum_comm
      _ ≤ _ := by
        rw [mul_sum]
        refine sum_le_sum fun e he => ?_
        rw [← sum_filter, sum_const, nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right (budget e he) (hc e he)
  refine (sum_le_sum one).trans ?_
  rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul]
  linarith [mul_le_mul_of_nonneg_left h hb]

/-- Replacement across a bond ending outside the ball. -/
theorem edgeBound {a z η : ℝ} (ha : 0 ≤ a) (h : a ≤ z + η) :
    a^2 ≤ 2*z^2 + 2*η^2 := by
  nlinarith [sq_nonneg (z-η)]

/-- Sums over nested balls. S j is the squared error sum, D j the
original local energy, R j a bound for any replacement in the cap.
u pays both the path and cap errors, including a possible end collar. -/
theorem saving (S D R : ℕ → ℝ) (J : ℕ) (b u t : ℝ)
    (hb : 1 ≤ b) (ht : 0 < t) (init : t ≤ S 0)
    (small : 2*b^2*(2*u+t/(8*b^2)) ≤ t/2)
    (paths : ∀ j < J, S j ≤ 2*b^2*(D j + u))
    (fill : ∀ j < J, R j ≤ 12*(S (j+1)-S j) + u)
    (size : S J < (1+1/(48*b^2))^J*t) :
    ∃ j < J, R j + t/(8*b^2) ≤ D j := by
  by_contra! bad
  let q := 1 + 1/(48*b^2)
  have b0 : 0 < b := by linarith
  have h (j : ℕ) (hj : j ≤ J) : q^j*t ≤ S j ∧ t ≤ S j := by
    induction j with
    | zero => simpa using init
    | succ j ih =>
      obtain ⟨a,c⟩ := ih (by omega)
      have f := fill j hj
      have p := paths j hj
      have z := mul_lt_mul_of_pos_left (bad j hj) (show 0 < 2*b^2 by positivity)
      have step : q * S j ≤ S (j+1) := by
        dsimp [q]
        field_simp
        nlinarith
      have hq : 1 ≤ q := by dsimp [q]; simp; positivity
      constructor
      · rw [pow_succ', mul_assoc]
        exact (mul_le_mul_of_nonneg_left a (by linarith : 0 ≤ q)).trans step
      · exact c.trans ((le_mul_of_one_le_left (by linarith) hq).trans step)
  exact size.not_ge (h J le_rfl).1

#print axioms pathBound
#print axioms pathSum
#print axioms edgeBound
#print axioms saving
end
end Collective

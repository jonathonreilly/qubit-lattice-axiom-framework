import RecoveryBend

/-! Approximate a long moment by a low degree polynomial. The
cost for an arbitrary growing mode includes one later moment. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

theorem compression {x w : ℝ} (hx : 0 ≤ x) (xw : x ≤ w) (hw : 1 ≤ w) (n m : ℕ) :
    let D := (4:ℕ)^n
    let E := |x^(D*m) - (bend n).eval x ^ m|
    E ≤ w^(D*m) ∧ E ≤ m*(4^n:ℝ)^2*(x-1)^2*w^(D*m) := by
  dsimp only
  obtain ⟨a,b,c⟩ := bend_error hx xw hw n
  have d := pow_le_pow_left₀ hx xw ((4:ℕ)^n)
  have p := pow_nonneg hx ((4:ℕ)^n)
  rw [pow_mul,pow_mul]
  constructor
  · rw [abs_le]
    constructor <;> linarith only [pow_nonneg p m,pow_nonneg a m,
      pow_le_pow_left₀ p d m, pow_le_pow_left₀ a b m]
  rw [abs_sub_comm]
  apply le_of_mul_le_mul_right _ (show 0 < w^(4^n:ℕ) by have := zero_lt_one.trans_le hw; positivity)
  exact (powers a p b d m).trans ((mul_le_mul_of_nonneg_left c
    (by have := zero_lt_one.trans_le hw; positivity)).trans_eq (by ring))

theorem mode_error {x J : ℝ} (hx : 0 ≤ x) (hJ : 1 ≤ J) (n m : ℕ) :
    |x^((4:ℕ)^n*m) - (bend n).eval x ^ m| ≤
      J*(m*(4^n:ℝ)^2)*(x-1)^2 + (1/J)*x^(2*((4:ℕ)^n*m)) := by
  have p := zero_lt_one.trans_le hJ
  have h := compression hx (le_max_right 1 x) (le_max_left 1 x) n m
  dsimp only at h
  rcases le_or_gt (max 1 x ^ ((4:ℕ)^n*m)) J with t|t
  · apply le_add_of_le_of_nonneg _ (by positivity)
    exact h.2.trans ((mul_le_mul_of_nonneg_left t (by positivity)).trans_eq (by ring))
  apply le_add_of_nonneg_of_le (by positivity)
  rcases le_total 1 x with a|a
  · rw [max_eq_right a] at t h
    refine h.1.trans ?_
    rw [mul_comm 2,pow_mul x ((4:ℕ)^n*m) 2,one_div,inv_mul_eq_div,le_div_iff₀ p,sq]
    exact mul_le_mul_of_nonneg_left t.le (by positivity)
  · rw [max_eq_left a,one_pow] at h t
    exact False.elim (t.not_ge hJ)

#print axioms compression
#print axioms mode_error
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime

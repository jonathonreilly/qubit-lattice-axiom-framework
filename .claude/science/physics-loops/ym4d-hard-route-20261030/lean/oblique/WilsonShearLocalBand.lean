import WilsonShearLocalTime

/-! On the required energy interval the successive polynomial
values stay in [1/2,1]. This controls the error at every stage. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

open Polynomial

theorem scale (n : ℕ) {v : ℝ} (b : R n ^ 2 * v ≤ 1/2) :
    1 - R n ^ 2 * v ≤ (bend n).eval (exp (-v)) ∧
    (bend n).eval (exp (-v)) ≤ exp (-(R n ^ 2 * v)) := by
  induction n with
  | zero =>
    simp only [R,pow_zero,one_pow,one_mul,bend,eval_X,le_refl,and_true]
    linarith only [add_one_le_exp (-v)]
  | succ n ih =>
    rw [R_succ,show (2*R n)^2 * v = 4*(R n ^ 2 * v) by ring] at b ⊢
    have c : R n ^ 2 * v ≤ 1/2 := by linarith
    obtain ⟨lo,hi⟩ := ih c
    rw [bend,eval_pow,eval_sub,eval_mul,eval_C,eval_one]
    constructor
    · nlinarith only [lo,sq_nonneg ((bend n).eval (exp (-v)) - 1)]
    · have u : 0 ≤ 2*(bend n).eval (exp (-v)) - 1 := by linarith only [lo,c]
      have h := sq_nonneg ((bend n).eval (exp (-v)) - 1)
      have z := pow_le_pow_left₀ (show 0 ≤ (bend n).eval (exp (-v)) by linarith only [u]) hi 2
      refine (pow_le_pow_left₀ u (le_trans (by linarith only [h]) z) 2).trans ?_
      rw [← Real.exp_nat_mul,← Real.exp_nat_mul]
      apply exp_monotone
      push_cast
      linarith

theorem lower {v : ℝ} (a : 0 ≤ v) (b : v ≤ 1/2) : exp (-(2*v)) ≤ 1-v := by
  rw [Real.exp_neg,inv_le_iff_one_le_mul₀ (exp_pos _)]
  have h := mul_le_mul_of_nonneg_right (add_one_le_exp (2*v)) (show 0 ≤ 1-v by linarith)
  nlinarith

theorem sample_value (j : ℕ) {E : ℝ} (e : 0 ≤ E) (b : E ≤ R j) :
    exp (-(2*R j)*E) ≤ (pulse j).eval (exp (-(tick j)*E)) ^ 2 ∧
    (pulse j).eval (exp (-(tick j)*E)) ^ 2 ≤ exp (-(R j)*E) := by
  have hr := R_pos j
  have ht : 0 < tick j := by unfold tick; positivity
  have q : R (2*j)^2 * (tick j * E) = E / (2*R j) := by
    rw [show R (2*j) = R j ^ 2 by unfold R; rw [mul_comm 2 j,pow_mul],tick]
    field_simp
  have y : R (2*j)^2 * (tick j * E) ≤ 1/2 := by
    rw [q,div_le_iff₀ (by positivity)]
    linarith
  obtain ⟨u,v⟩ := scale (2*j) y
  have h := (lower (by positivity) y).trans u
  rw [q] at v h
  rw [pulse,eval_pow,← pow_mul,neg_mul (tick j)]
  have d := (pow_le_pow_left₀ (exp_pos _).le h (((2^j)^2:ℕ)*2))
  have f := (pow_le_pow_left₀ ((exp_pos _).le.trans h) v (((2^j)^2:ℕ)*2))
  rw [← Real.exp_nat_mul] at d f
  push_cast at d f
  unfold R at *
  exact ⟨le_trans (le_of_eq (congrArg Real.exp (by field_simp))) d,
    f.trans (le_of_eq (congrArg Real.exp (by field_simp)))⟩

#print axioms scale
#print axioms sample_value
end ObliqueWilson.Time.Shear.Probe.LocalTime

import WilsonShearInternal

/-! Although the correction can be large on a finite lattice,
its matched value costs only a twelfth power of the grid width. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial

def factor : ℝ := 4^12 * (Nat.factorial 12:ℝ)

theorem gain (k : ℕ) {E V : ℝ} (e : 0 ≤ E) (w : V ≤ 1) :
    R (k+1)^12 * (exp (-E)*V * (delta k).eval (exp (-tick (k+1)*E))) ≤
      factor * exp (-(1/2)*E) := by
  have r := R_pos (k+1)
  have h : (skipSize k:ℝ)*(-tick (k+1)*E) = -(E/(32*R (k+1))) := by
    have t := skip k
    unfold tick
    rw [show (skipSize k:ℝ) = R (k+1)^4/16 by linarith only [t]]
    field_simp
    ring
  have a : 0 ≤ E/(32*R (k+1)) := by positivity
  have l := Real.add_one_le_exp (-(E/(32*R (k+1))))
  have u := exp_le_one_iff.mpr (neg_nonpos.mpr a)
  have b : R (k+1) * (64 * (1-exp (-(E/(32*R (k+1)))))) ≤ 2*E := by
    have z := mul_le_mul_of_nonneg_left l r.le
    have q : R (k+1) * (E/(32*R (k+1))) = E/32 := by field_simp
    linarith only [z,q]
  have c : (2*E)^12 ≤ factor * exp (E/2) := by
    have p := (div_le_iff₀ (show 0 < (Nat.factorial 12:ℝ) by positivity)).mp
      (Real.pow_div_factorial_le_exp (E/2) (by positivity) 12)
    unfold factor
    linarith only [p]
  rw [delta,eval_pow,eval_mul,eval_C,eval_sub,eval_one,eval_pow,eval_X,← exp_nat_mul,h,
    mul_left_comm,← mul_pow]
  refine (mul_le_mul (mul_le_of_le_one_right (exp_pos _).le w)
    ((pow_le_pow_left₀ (by positivity) b 12).trans c) (by positivity) (exp_pos _).le).trans_eq ?_
  rw [mul_left_comm,← exp_add]
  ring_nf

theorem expansion (k : ℕ) (E V : ℝ) :
    deduction k (fun i => exp (-time (k+1) i * E)*V) =
      exp (-E)*V * (delta k).eval (exp (-tick (k+1)*E)) := by
  rw [eval_eq_sum_range' (Nat.lt_succ_of_le (degree k)),mul_sum,deduction]
  refine sum_congr rfl fun i _ => ?_
  rw [← exp_nat_mul,show -time (k+1) i * E = -E + i*(-tick (k+1)*E)
    by unfold time; ring, exp_add]
  ring

#print axioms gain
#print axioms expansion
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime

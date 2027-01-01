import RecoveryEnergy

/-! The matching heat law has only decreasing modes. Thus the
approximation of that law needs no estimate at a later time. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

theorem decreasing {x : ℝ} (hx : 0 ≤ x) (hu : x ≤ 1) (j k : ℕ) :
    |x^(steps j k) - (short j k).eval x| ≤ cost j k 1*(x-1)^2 := by
  have h := (compression hx hu le_rfl (2*j) (2*k*2^j)).2
  rw [short,eval_pow,cost,one_mul,← count_cost,← count_steps]
  simpa only [one_pow,mul_one] using h

theorem moment_error (j k : ℕ) (fit : k ≤ 2^j)
    {E A : ℝ} (hE : 0 ≤ E) (a : 0 ≤ A) (b : A ≤ 1) :
    |exp (-(k+1:ℝ)*E)*A - estimate j k (sample j E A)| ≤
      cost j k 1 * (16*tick j^2 * exp (-(1/2)*E)) := by
  have r := R_pos j
  have p : 0 ≤ tick j := by unfold tick; positivity
  have u : exp (-tick j*E) ≤ 1 :=
    exp_le_one_iff.mpr (by rw [neg_mul]; exact neg_nonpos.mpr (by positivity))
  have eq : exp (-(k+1:ℝ)*E)*A = exp (-E)*A*exp (-tick j*E)^(steps j k) := by
    rw [← exp_nat_mul,show -(k+1:ℝ)*E = -E+(steps j k:ℝ)*(-tick j*E)
      by rw [← time_step j k]; ring,exp_add]
    ring
  rw [eq,substitute _ _ fit,← mul_sub,abs_mul,abs_of_nonneg (by positivity : 0 ≤ exp (-E)*A)]
  refine (mul_le_mul_of_nonneg_left (decreasing (exp_pos _).le u j k)
    (by positivity)).trans ?_
  have h := gap_cost j hE b
  rw [second,monomial,monomial,monomial] at h
  linarith only [mul_le_mul_of_nonneg_left h (show 0 ≤ cost j k 1 by unfold cost; positivity)]

#print axioms decreasing
#print axioms moment_error
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime

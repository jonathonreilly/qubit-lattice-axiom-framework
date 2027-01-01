import RecoveryMoment

/-! Control of the short second difference uses only heat at
physical time 1/2. Separate the spectral parameter from its law. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

theorem heat_cost {E t : ℝ} (hE : 0 ≤ E) (ht : 0 ≤ t) :
    exp (-E) * (exp (-t*E)-1)^2 ≤ 16*t^2*exp (-(1/2)*E) := by
  have a : 0 ≤ 1-exp (-t*E) :=
    sub_nonneg.mpr (Real.exp_le_one_iff.mpr (by rw [neg_mul]; exact neg_nonpos.mpr (by positivity)))
  have b : 1-exp (-t*E) ≤ t*E := by linarith only [Real.add_one_le_exp (-t*E)]
  have c : E ≤ 4*exp (E/4) := by linarith only [Real.add_one_le_exp (E/4)]
  rw [show (exp (-t*E)-1)^2 = (1-exp (-t*E))^2 by ring]
  refine (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ a
    (b.trans (mul_le_mul_of_nonneg_left c ht)) 2) (exp_pos _).le).trans_eq ?_
  rw [mul_pow,mul_pow,← exp_nat_mul]
  push_cast
  rw [show 16*t^2 = t^2*4^2 by ring,
    show -(1/2)*E = -E+2*(E/4) by ring,exp_add]
  ring

def sample (j : ℕ) (E A : ℝ) (i : ℕ) := exp (-time j i*E)*A

theorem monomial (j : ℕ) (E A : ℝ) (i : ℕ) :
    sample j E A i = exp (-E)*A*exp (-tick j*E)^i := by
  rw [sample,← exp_nat_mul,time,show -(1+(i:ℝ)*tick j)*E = -E+i*(-tick j*E) by ring,exp_add]
  ring

theorem gap_cost (j : ℕ) {E A : ℝ} (hE : 0 ≤ E) (hA : A ≤ 1) :
    second (sample j E A) ≤ 16*tick j^2 * exp (-(1/2)*E) := by
  have r := R_pos j
  rw [second,monomial,monomial,monomial]
  calc
    _ = exp (-E) * (exp (-tick j*E)-1)^2 * A := by ring
    _ ≤ _ := (mul_le_of_le_one_right (by positivity) hA).trans
      (heat_cost hE (by unfold tick; positivity))

theorem substitute (j k : ℕ) (fit : k ≤ 2^j) (E A : ℝ) :
    estimate j k (sample j E A) = exp (-E)*A*(short j k).eval (exp (-tick j*E)) := by
  rw [estimate,eval_eq_sum_range' (Nat.lt_succ_of_le (degree j k fit)),mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [monomial]
  ring

#print axioms heat_cost
#print axioms gap_cost
#print axioms substitute
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime

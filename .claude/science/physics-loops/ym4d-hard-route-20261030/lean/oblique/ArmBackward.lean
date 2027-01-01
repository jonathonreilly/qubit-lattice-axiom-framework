import ArmSignal

/-! A polynomial for extrapolation to earlier times. It is a
one-sided estimate on the entire nonnegative real axis, including
transfer parameters above one. The odd degree matters there. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

def lengthAt (i : ℕ) := 2*i+1
def reach (n i : ℕ) : ℝ[X] :=
  (1 + C ((n:ℝ) / lengthAt i) * (1-X)) ^ lengthAt i

theorem len_pos (i : ℕ) : 0 < (lengthAt i : ℝ) := by unfold lengthAt; positivity

theorem len (n i : ℕ) : (reach n i).natDegree ≤ lengthAt i := by
  rw [reach,natDegree_pow]
  have e : (1 + C ((n:ℝ)/lengthAt i)*(1-X)).natDegree ≤ 1 :=
    (natDegree_add_le _ _).trans (max_le (by simp)
      (natDegree_mul_le.trans (by rw [natDegree_C,zero_add]; exact (natDegree_sub_le _ _).trans (by simp))))
  simpa using Nat.mul_le_mul_left (lengthAt i) e

theorem formula (n i : ℕ) (x : ℝ) :
    (reach n i).eval x = (1+(n:ℝ)/lengthAt i*(1-x))^lengthAt i := by
  simp [reach]

theorem safe (n i : ℕ) {x : ℝ} (hx : 0 ≤ x) :
    x^n * (reach n i).eval x ≤ 1 := by
  rw [formula]
  let s := (n:ℝ)/lengthAt i*(1-x)
  rcases le_total (1+s) 0 with h|h
  · have t : (1+s)^lengthAt i ≤ 0 := by
      rw [lengthAt,pow_succ,pow_mul]
      exact mul_nonpos_of_nonneg_of_nonpos (pow_nonneg (sq_nonneg _) _) h
    exact (mul_nonpos_of_nonneg_of_nonpos (pow_nonneg hx _) t).trans zero_le_one
  have a : x ≤ exp (x-1) := by linarith only [add_one_le_exp (x-1)]
  have b : 1+s ≤ exp s := by rw [add_comm]; exact add_one_le_exp _
  refine (mul_le_mul (pow_le_pow_left₀ hx a n) (pow_le_pow_left₀ h b (lengthAt i))
    (pow_nonneg h _) (by positivity)).trans ?_
  rw [← exp_nat_mul,← exp_nat_mul,← exp_add,exp_le_one_iff]
  have := len_pos i
  exact le_of_eq (by unfold s; field_simp; ring)

#print axioms len
#print axioms formula
#print axioms safe
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime

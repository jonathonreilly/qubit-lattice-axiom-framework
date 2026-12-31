import WilsonShearLocalGrowth

/-! A comparison kernel with a return term at period L. This is
a positive sum of two rank-one moment kernels. No Wilson realization
or continuum stress identification is claimed for this example. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

namespace Return

def period (n : ℕ) := 1 + R n * log 2
def pair (n : ℕ) (r : ℝ) := exp (-r) + exp (-period n) * exp r
def grid (n j : ℕ) := form j (fun i => pair n (time j i))

theorem reflection (n : ℕ) (r : ℝ) : pair n (period n - r) = pair n r := by
  rw [pair,pair,← exp_add,← exp_add,neg_sub,sub_eq_neg_add,
    show -period n + (period n-r) = -r by ring,add_comm]

theorem gram (n k : ℕ) (a r : Fin k → ℝ) :
    (∑ i, ∑ l, a i * a l * pair n (r i + r l)) =
      (∑ i, a i * exp (-r i))^2 + exp (-period n) * (∑ i, a i * exp (r i))^2 := by
  rw [sq,sq,sum_mul_sum,sum_mul_sum,mul_sum,← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum,← sum_add_distrib]
  refine sum_congr rfl fun l _ => ?_
  rw [pair,neg_add,exp_add,exp_add]
  ring

theorem vanishes : Tendsto (fun n => exp (-period n)) atTop (𝓝 0) := by
  have h : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have a : Tendsto period atTop atTop := by
    apply tendsto_atTop_mono _ (h.atTop_mul_const (log_pos (by norm_num : (1:ℝ)<2)))
    intro n
    unfold period
    linarith
  have b : Tendsto (fun n => -(period n)) atTop atBot := by
    apply tendsto_atBot.2
    intro u
    filter_upwards [a.eventually_ge_atTop (-u)] with n h
    linarith
  exact Real.tendsto_exp_atBot.comp b

theorem limit (r : ℝ) : Tendsto (fun n => pair n r) atTop (𝓝 (exp (-r))) := by
  simpa only [pair,zero_mul,add_zero] using (vanishes.mul_const (exp r)).const_add (exp (-r))

theorem identity (n j : ℕ) : grid n j =
    exp (-1) * response j 1 + exp (-(R n * log 2)) * response j (-1) := by
  have e := expand j 1 1
  have f := expand j (-1) (exp (-period n))
  have l : exp (- -1) * exp (-period n) = exp (-(R n * log 2)) := by
    rw [← exp_add,period]
    congr 1
    ring
  simp only [mul_one] at e
  simp only [mul_neg_one,neg_neg] at f
  rw [neg_neg] at l
  rw [l] at f
  rw [← e,← f,form,form,← sum_add_distrib,grid,form]
  refine sum_congr rfl fun i _ => ?_
  rw [← sum_add_distrib]
  refine sum_congr rfl fun k _ => ?_
  rw [pair]
  ring

#print axioms reflection
#print axioms gram
#print axioms limit
#print axioms identity
end Return
end ObliqueWilson.Time.Shear.Probe.LocalTime

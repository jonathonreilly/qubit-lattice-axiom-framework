import WilsonShearLocalWrap

/-! Taking the period to infinity at fixed order and using a
period comparable to the extrapolated radius can disagree. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

namespace Return

theorem fixed (j : ℕ) :
    Tendsto (fun n => grid n j) atTop (𝓝 (exp (-1) * response j 1)) := by
  have a := (vanishes.mul_const (exp 1)).mul_const (response j (-1))
  rw [zero_mul,zero_mul] at a
  have b := a.const_add (exp (-1) * response j 1)
  rw [add_zero] at b
  refine b.congr' (.of_forall fun n => ?_)
  dsimp only
  rw [identity,← exp_add,period,show -(1+R n*log 2)+1 = -(R n * log 2) by ring]

theorem ordered : ∀ᶠ j in atTop, ∀ᶠ n in atTop, R j ^ 11 * grid n j < pair n 1 := by
  have r : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have v := (Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 11).comp r
  filter_upwards [v.eventually (gt_mem_nhds one_pos)] with j u
  have a := (sample_value j (E:=1) one_pos.le (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2))).2
  rw [mul_one (-R j)] at a
  have h : R j ^ 11 * response j 1 < 1 :=
    lt_of_le_of_lt (mul_le_mul_of_nonneg_left a (pow_pos (R_pos j) 11).le) u
  exact ((fixed j).const_mul _).eventually_lt (limit 1)
    (by linarith only [mul_lt_mul_of_pos_left h (exp_pos (-1))])

theorem fails (j : ℕ) (a : 1 ≤ j) : pair j 1 < R j ^ 11 * grid j j := by
  have e : 1 ≤ exp (-(R j * log 2)) * response j (-1) := by
    rw [Real.exp_neg,inv_mul_eq_div,le_div_iff₀ (exp_pos _),one_mul]
    exact amplify _
  have h : 1 ≤ grid j j := by
    rw [identity]
    exact le_add_of_nonneg_of_le (mul_nonneg (exp_pos _).le (bounded j one_pos.le).1) e
  have r : 2 ≤ R j := by
    simpa [R] using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) a
  have q : 1 ≤ period j := by
    have := log_pos (by norm_num : (1:ℝ)<2)
    have := R_pos j
    exact le_add_of_nonneg_right (by positivity)
  have z : pair j 1 < 2 := by
    rw [pair,← exp_add]
    linarith only [exp_lt_one_iff.mpr (by norm_num : (-1:ℝ)<0),
      exp_le_one_iff.mpr (show -period j+1 ≤ 0 by linarith)]
  have w : R j ≤ R j ^ 11 := le_self_pow₀ (by linarith) (by decide)
  exact z.trans_le (r.trans (w.trans (le_mul_of_one_le_right (by positivity) h)))

#print axioms fixed
#print axioms ordered
#print axioms fails
end Return
end ObliqueWilson.Time.Shear.Probe.LocalTime

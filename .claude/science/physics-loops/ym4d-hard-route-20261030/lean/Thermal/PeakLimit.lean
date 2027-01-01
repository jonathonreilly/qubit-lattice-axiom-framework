import Thermal.Peak

/-! The maximal averaged information of one final link has exactly
the thermal decay rate, including when that rate vanishes. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly Filter
variable {β r : ℝ}

theorem peak_upper_tail (hb : 0 < β) (hd : r < best (torusData β hb)) :
    ∀ᶠ t in atTop, linkPeak β t < Real.exp (-r*period t) := by
  by_cases h : 0 < best (torusData β hb)
  · obtain ⟨a,ha,hb'⟩ := exists_between (max_lt h hd)
    obtain ⟨ha₀,ha₁⟩ := max_lt_iff.mp ha
    filter_upwards [peak_below hb ha₀ hb'] with t ht
    have h₁ := Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right
      (neg_le_neg ha₁.le) (period_pos t).le)
    linarith only [ht,h₁,Real.exp_pos (-a*period t)]
  have hr : 0 < -r := by linarith
  filter_upwards [period_large.eventually (absorb hr (12*β) 0)] with t ht
  rw [pow_zero,mul_one,neg_neg,show r*(period t:ℝ) = -(-r*period t) by ring,Real.exp_neg] at ht
  have hh := (div_le_iff₀ (Real.exp_pos (-r*period t))).mp
    (by rw [div_eq_mul_inv]; exact ht : 10082*(12*β) / Real.exp (-r*period t) ≤ 1)
  exact (signal_ceiling hb (testCube t) t).trans_lt (by linarith only [hh,hb])

theorem peak_lower_tail (hb : 0 < β) (hd : best (torusData β hb) < r) :
    ∀ᶠ t in atTop, Real.exp (-r*period t) < linkPeak β t := by
  obtain ⟨a,ha,hr⟩ := exists_between hd
  filter_upwards [period_large.eventually (loss_absorb 1 hr),
    period_large.eventually (eventually_ge_atTop 3)] with t ht hn
  have hp : linkCount t ≤ edgeLoss 1 (testCube t) := by
    have := linkCount_pos t
    unfold edgeLoss linkCount at *
    linarith
  have hh : 400 * linkCount t * Real.exp (-r*period t) ≤ Real.exp (-a*period t) :=
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hp (by norm_num : (0:ℝ) ≤ 400))
      (Real.exp_pos _).le).trans ht
  exact lt_of_mul_lt_mul_left (hh.trans_lt (peak_lower hb hn ha)) (by positivity [linkCount_pos t])

theorem peak_limit (hb : 0 < β) :
    Tendsto (fun t => -Real.log (linkPeak β t) / period t) atTop
      (nhds (best (torusData β hb))) := by
  have hp : ∀ᶠ t in atTop, 0 < linkPeak β t :=
    (period_large.eventually (eventually_ge_atTop 3)).mono fun _ hn => peak_pos hb hn
  apply tendsto_order.mpr
  constructor
  · intro r hr
    filter_upwards [hp,peak_upper_tail hb hr] with t ht hu
    rw [lt_div_iff₀ (period_pos t)]
    linarith only [(Real.log_lt_iff_lt_exp ht).mpr hu]
  · intro r hr
    filter_upwards [hp,peak_lower_tail hb hr] with t ht hu
    rw [div_lt_iff₀ (period_pos t)]
    linarith only [(Real.lt_log_iff_exp_lt ht).mpr hu]

#print axioms peak_upper_tail
#print axioms peak_lower_tail
#print axioms peak_limit
end
end GapChain.Thermal

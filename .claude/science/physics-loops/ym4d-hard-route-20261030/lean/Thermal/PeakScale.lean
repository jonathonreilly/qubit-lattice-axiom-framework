import Thermal.PeakLimit

/-! At bounded physical time the natural denominator of the
one-link test is the volume of one spatial cell. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly
variable {β a T D : ℝ} {t : ℕ}

theorem link_cells (ha : 0 < a) (ht : a * period t ≤ T) :
    400 * linkCount t * a^3 ≤ 9600*T^3 := by
  rw [linkCount_eq]
  linarith only [pow_le_pow_left₀ (mul_pos ha (period_pos t)).le ht 3]

theorem link_floor (hb : 0 < β) (ha : 0 < a) (hd : 0 < D)
    (hu : best (torusData β hb) < D*a) (hn : 3 ≤ period t) (ht : a * period t ≤ T) :
    Real.exp (-D*T) * a^3 < 9600*T^3 * linkPeak β t := by
  have he := Real.exp_le_exp.mpr (show -D*T ≤ -(D*a)*period t by
    linarith only [mul_le_mul_of_nonneg_left ht hd.le])
  have hl := mul_lt_mul_of_pos_right (he.trans_lt (peak_lower hb hn hu)) (pow_pos ha 3)
  linarith only [hl,mul_le_mul_of_nonneg_right (link_cells ha ht) (peak_pos hb hn).le]

theorem link_pass (hb : 0 < β) (ha : 0 < a) (hT : 0 < T) (hn : 3 ≤ period t)
    (ht : a * period t ≤ T) (hp : 19200*T^3 * linkPeak β t ≤ a^3) :
    BoundaryTest β (Real.log 2 / T * a) := by
  have hh : 400 * linkCount t * linkPeak β t ≤ 1/2 := by
    apply le_of_mul_le_mul_right _ (pow_pos ha 3)
    linarith only [hp,mul_le_mul_of_nonneg_right (link_cells ha ht) (peak_pos hb hn).le]
  apply peak_test hb hn
  refine hh.trans ?_
  have he : -Real.log 2 ≤ -(Real.log 2 / T * a) * period t := by
    have hl := Real.log_pos (by norm_num : (1:ℝ) < 2)
    field_simp
    linarith only [ht]
  have h := Real.exp_le_exp.mpr he
  rwa [Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ) < 2),← one_div] at h

#print axioms link_cells
#print axioms link_floor
#print axioms link_pass
end
end GapChain.Thermal

import Thermal.FourthSeed
import Thermal.DyadicRate

/-! A volume-independent positive lattice bound at small β. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly
noncomputable section

def fourthRate (β : ℝ) := -Real.log (5 * relativeError β)

theorem fourth_positive {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) : 0 < fourthRate β := by
  obtain ⟨hp,hr⟩ := relative_range hb hu
  exact neg_pos.mpr (Real.log_neg (by positivity) (by linarith))

theorem fourth_gap {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) {L : ℕ} (hl : 6 ≤ L) :
    (fourthRate β : EReal) ≤ ((torusData β hb).spectrum (cube L)).gap ∧
      ((torusData β hb).spectrum (cube L)).gap < (energyCeiling β : EReal) := by
  obtain ⟨hs,he⟩ := fourth_small hb hu
  have hp := mul_pos (by norm_num : (0:ℝ) < 5) (relative_range hb hu).1
  have hv : 3 ≤ L := by omega
  exact ⟨dyadic_gap le_rfl hs hp he hl,(ceiling_gap hb ⟨hv,hv,hv⟩).2⟩

theorem fourth_best {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) :
    fourthRate β ≤ best (torusData β hb) := by
  obtain ⟨hs,he⟩ := fourth_small hb hu
  exact dyadic_best (finite_rate hb).1 le_rfl hs
    (mul_pos (by norm_num) (relative_range hb hu).1) he

def fourthMin := min (1/2) (Real.exp (-16) * traceMoment / (32*24*8192))
def fourthMax : ℝ := 15 * 32^4

theorem fourth_constants : 0 < fourthMin ∧ 0 < fourthMax := by
  have hp := traceMoment_pos
  unfold fourthMin fourthMax
  constructor <;> positivity

theorem ceiling_scale {β : ℝ} (hb : 0 < β) (hu : β ≤ 1) :
    fourthMin * β^4 ≤ Real.exp (-energyCeiling β) := by
  have hh : β^4 ≤ 1 := pow_le_one₀ hb.le hu
  have he : fourWeight β = (β/2)^4/(24*8192) := by
    apply min_eq_right
    linarith only [hh]
  have hp := localRatio_pos hb
  rw [energyCeiling,neg_neg,Real.exp_log (by positivity)]
  refine le_min ?_ ?_
  · exact (mul_le_of_le_one_right fourth_constants.1.le hh).trans (min_le_left ..)
  have hl : fourthMin ≤ Real.exp (-16) * traceMoment / (32*24*8192) := min_le_right _ _
  refine (mul_le_mul_of_nonneg_right hl (pow_nonneg hb.le 4)).trans ?_
  rw [localRatio,spread,he,mul_assoc _ (Real.exp (-4*β)),← mul_assoc (Real.exp _),← Real.exp_add]
  have h := Real.exp_le_exp.mpr (show -16 ≤ -4*β + -12*β by linarith)
  linarith only [mul_le_mul_of_nonneg_right h (mul_nonneg traceMoment_pos.le (pow_nonneg hb.le 4))]

theorem floor_scale {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) :
    Real.exp (-fourthRate β) ≤ fourthMax * β^4 := by
  have hp := (relative_range hb hu).1
  rw [fourthRate,neg_neg,Real.exp_log (by positivity)]
  have h := fourth_error_nonneg β
  have he : relativeError β ≤ fourthError β :=
    div_le_self h (le_add_of_nonneg_right h)
  unfold fourthMax
  unfold fourthError at he
  linarith only [he]

theorem fourth_order {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) :
    fourthMin * β^4 ≤ Real.exp (-best (torusData β hb)) ∧
    Real.exp (-best (torusData β hb)) ≤ fourthMax * β^4 :=
  ⟨(ceiling_scale hb (by linarith)).trans (Real.exp_le_exp.mpr (neg_le_neg (finite_rate hb).2.2)),
    (Real.exp_le_exp.mpr (neg_le_neg (fourth_best hb hu))).trans (floor_scale hb hu)⟩

#print axioms fourth_positive
#print axioms fourth_gap
#print axioms fourth_best
#print axioms fourth_constants
#print axioms ceiling_scale
#print axioms floor_scale
#print axioms fourth_order
end
end GapChain.Thermal

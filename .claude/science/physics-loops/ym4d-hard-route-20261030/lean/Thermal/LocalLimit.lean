import Thermal.LocalCeiling
import Thermal.PressureLimit

/-! Existence and finiteness at every positive Wilson parameter.
The rate can still be zero as far as this argument is concerned. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps Filter
noncomputable section

theorem finite_rate {β : ℝ} (hb : 0 < β) :
    BddAbove (rates (torusData β hb)) ∧ 0 ≤ best (torusData β hb) ∧
      best (torusData β hb) ≤ energyCeiling β := by
  refine lower_best (ceiling_values hb).1 fun n hn => ?_
  have he := ceiling_seed hb (by omega : 3 ≤ n)
  linarith only [he,Real.exp_pos (-energyCeiling β * n)]

theorem pressure_floor {β : ℝ} (hb : 0 < β) {n : ℕ} (hn : 3 ≤ n) :
    Real.exp (-energyCeiling β * n) < 10082 * pressure n β := by
  by_contra! hh
  have he := tiny_seed hb hn (Real.exp_pos _).le
    (Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg
      (neg_nonpos.mpr (ceiling_values hb).1.le) (Nat.cast_nonneg _))) hh
  linarith only [he,ceiling_seed hb hn,Real.exp_pos (-energyCeiling β * n)]

theorem wilson_limit {β : ℝ} (hb : 0 < β) :
    Tendsto (fun n : ℕ => -Real.log (pressure n β) / n) atTop
      (nhds (best (torusData β hb))) :=
  pressure_limit hb (ceiling_values hb).1 fun _ hn => pressure_floor hb (by omega)

#print axioms finite_rate
#print axioms pressure_floor
#print axioms wilson_limit
end
end GapChain.Thermal

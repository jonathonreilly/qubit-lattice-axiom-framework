import Thermal.SixRemainder
import Thermal.RelativeTrace

namespace GapChain.Thermal
open Wilson Wilson.Assembly
noncomputable section

theorem fourth_seed {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) :
    (torusData β hb).seed 3 ≤ 36/35 * (relativeError β)^3 := by
  obtain ⟨hp,hr⟩ := relative_range hb hu
  exact relative_trace hb (R := sixBox) ⟨by decide,by decide,by decide⟩ hp.le hr (anchor_pos β).le
    (fun u v => fourth_relative u v hb (by linarith))

theorem fourth_small {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) :
    (torusData β hb).seed 3 ≤ 1/150 ∧
    90 * (torusData β hb).seed 3 ≤ (5 * relativeError β)^3 := by
  obtain ⟨hp,hr⟩ := relative_range hb hu
  have he := fourth_seed hb hu
  constructor
  · linarith only [he,pow_le_pow_left₀ hp.le hr 3]
  · linarith only [he,pow_nonneg hp.le 3]

#print axioms fourth_seed
#print axioms fourth_small
end
end GapChain.Thermal

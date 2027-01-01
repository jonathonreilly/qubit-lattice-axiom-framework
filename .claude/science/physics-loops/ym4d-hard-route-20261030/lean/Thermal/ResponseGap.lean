import Thermal.ResponseBound
import Thermal.FaceGap

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem fixed_response_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      ∃ hv : (testCube t).Valid, responseBound hv (betaAt L M (K j) g₀) t
        (Z (betaAt L M (K j) g₀) (period t) (testCube t) / 5600)) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply fixed_face_gap hL h hT
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,hv,hb⟩
  exact ⟨t,hn,ht,hv,response_budget (h.beta_pos j) hb⟩

#print axioms fixed_response_gap
end
end GapChain.Thermal

import Thermal.FaceBudget
import Thermal.SwapGap

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

theorem face_pass {β : ℝ} {t : ℕ} {hv : (testCube t).Valid}
    (h : faceBudget hv (cylinder β (testCube t) t) (Z β (period t) (testCube t) / 5600)) :
    swapTestAt β (1/2) t := by
  refine ⟨_,_,face_down hv,face_down hv,?_⟩
  linarith only [face_sum (cylinder_strict β _ t) h]

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem fixed_face_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      ∃ hv : (testCube t).Valid, faceBudget hv (cylinder (betaAt L M (K j) g₀) (testCube t) t)
        (Z (betaAt L M (K j) g₀) (period t) (testCube t) / 5600)) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply fixed_swap_gap hL h hT
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,hv,hb⟩
  exact ⟨t,hn,ht,face_pass hb⟩

#print axioms face_pass
#print axioms fixed_face_gap
end
end GapChain.Thermal

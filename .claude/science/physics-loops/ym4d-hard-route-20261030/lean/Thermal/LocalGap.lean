import Thermal.LocalResponse

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem fixed_local_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      55296 * betaAt L M (K j) g₀ ≤ period t ∧ ∃ hv : (testCube t).Valid,
      2800 * squareSum (localOrder hv) (localOrder hv) _
        (cylinder_strict (betaAt L M (K j) g₀) (testCube t) t) ≤
          Z (betaAt L M (K j) g₀) (period t) (testCube t)) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply fixed_square_gap hL h hT
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,hs,hv,he⟩
  exact ⟨t,hn,ht,local_test (h.beta_pos j) hv hs he⟩

theorem local_response_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      55296 * betaAt L M (K j) g₀ ≤ period t ∧ ∃ hv : (testCube t).Valid,
      localResponse hv (betaAt L M (K j) g₀) t (Z (betaAt L M (K j) g₀)
        (period t) (testCube t) / 11200)) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply fixed_local_gap hL h hT
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,hs,hv,he⟩
  refine ⟨t,hn,ht,hs,hv,?_⟩
  linarith only [local_charge (h.beta_pos j) he,sum_swap (localOrder hv) (localOrder hv)
    (cylinder_strict (betaAt L M (K j) g₀) (testCube t) t)]

#print axioms fixed_local_gap
#print axioms local_response_gap
end
end GapChain.Thermal

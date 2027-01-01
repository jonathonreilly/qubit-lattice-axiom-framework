import Thermal.PinTransfer

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- A sufficient finite-volume criterion on disjoint pin sets.
The upper bound in pinWindow is an outstanding hypothesis. -/
theorem pin_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      pinWindow (betaAt L M (K j) g₀) t) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply fixed_info_gap hL h hT
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,hi⟩
  exact ⟨t,hn,ht,Finset.univ.toList,fun e => Finset.mem_toList.mpr (Finset.mem_univ e),
    pin_window_bound (h.beta_pos j) hi _⟩

#print axioms pin_gap
end
end GapChain.Thermal

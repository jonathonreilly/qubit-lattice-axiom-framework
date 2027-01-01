import Thermal.RoomFloor

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def RoomLimit (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧
    (∀ k : ℕ, ∀ δ : ℝ, 0 < δ → ∀ᶠ j in atTop, mesh L K j * roomDepth (betaAt L M (K j) g₀) k ≤ δ) ∧
    (∃ D : ℝ, 0 < D ∧ ∀ T : ℝ, 0 < T → ∀ k, roomSignal L M g₀ K T D k) ∧
    (∀ T b : ℝ, 0 < T → b < 1/200 →
      (∃ᶠ j in atTop, ∃ t k r l d : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
        roomDepth (betaAt L M (K j) g₀) k ≤ d ∧ r+d < l ∧ l+d ≤ t+1 ∧
        roomValue (betaAt L M (K j) g₀) k t r l d ≤ b) →
      HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S))

theorem su2_room_limit : FixedObservableLimit RoomLimit := by
  obtain ⟨L₀,h⟩ := su2_comparison
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_⟩ := hlim g₀ hg₀
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,fun k _ => room_physical_depth hadm hw k,
    room_survival hadm hw hr,fun _ _ => room_physical_gap hadm hw⟩

#print axioms su2_room_limit
end
end GapChain.Thermal

import Thermal.RoomAtCutoff

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def RoomConclusion (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, ∃ hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄,
    Excitation.Rich S ∧
    (∃ D : ℝ, 0 < D ∧ ∀ T : ℝ, 0 < T → ∀ δ : ℝ, 0 < δ → ∀ m : ℕ,
      ∀ᶠ j in atTop, roomSparseAt (betaAt L M (K j) g₀) (mesh L K j) T D δ m) ∧
    (∀ T b : ℝ, 0 < T → b < 1/200 →
      (∃ᶠ j in atTop, ∃ t k r l d : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
        roomDepth (betaAt L M (K j) g₀) k ≤ d ∧ r+d < l ∧ l+d ≤ t+1 ∧
        roomValue (betaAt L M (K j) g₀) k t r l d ≤ b) →
      HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S)) ∧
    (∀ k p, ∀ᶠ j in atTop,
      let V := roomTrace (betaAt L M (K j) g₀) k p
      (∀ᶠ t in atTop, 0 < V t) ∧
      Tendsto (fun t => -Real.log (V t) / period (roomIndex p t)) atTop
        (nhds (best (boxData hw.inputs j)))) ∧
    (∀ k p m, RoomCriterion L M g₀ K k p m ↔
      ∀ r, 0 < r → r < m → ∃ᶠ j in atTop, r*mesh L K j < best (boxData hw.inputs j)) ∧
    (∀ k p m, 0 < m → RoomCriterion L M g₀ K k p m →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S))

theorem su2_room_conclusion : FixedObservableLimit RoomConclusion := by
  obtain ⟨L₀,h⟩ := su2_room_limit
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_,_,hg⟩ := hlim g₀ hg₀
  refine ⟨K,v,ν,S,X₂,X₄,hw,hr,room_sparse_survival hadm hw hr,hg,
    room_calibrated_rate hadm hw hr,room_criterion hadm hw hr,?_⟩
  intro k p m hm htest
  exact best_gap hadm hw.inputs hm ((room_criterion hadm hw hr k p m).mp htest)

#print axioms su2_room_conclusion
end
end GapChain.Thermal

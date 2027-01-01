import Thermal.PinSeparation

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def pinSurvival (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (T : ℝ) :=
  ∃ c : ℝ, 0 < c ∧ ∀ᶠ j in atTop,
    let β := betaAt L M (K j) g₀
    let d := pinDepth β
    ∃ t l : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      d < l ∧ l+d = t+1 ∧ T/8 ≤ mesh L K j * ((l:ℝ)-d) ∧ pinSignal β t l d c

theorem pin_survival (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S)
    {T : ℝ} (hT : 0 < T) : pinSurvival L M g₀ K T := by
  have hl : 0 < L := by have := hL.2; omega
  obtain ⟨c,hc,h⟩ := pin_physical_floor hL hw hr T
  refine ⟨c,hc,?_⟩
  filter_upwards [h,pin_physical_depth hL hw (show 0 < T/4096 by positivity)] with j hj hd
  obtain ⟨t,l,hn,ht,hs,he,hg⟩ := pin_separation (mesh_pos hl K j) hT
    (pin_depth_pos (hw.inputs.beta_pos j)) hd
  exact ⟨t,l,hn,ht,hs,he,hg,pin_signal (hj t hn ht) le_rfl hs he⟩

def PinLimit (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧
    (∀ δ : ℝ, 0 < δ → ∀ᶠ j in atTop, mesh L K j * pinDepth (betaAt L M (K j) g₀) ≤ δ) ∧
    (∀ T : ℝ, 0 < T → pinSurvival L M g₀ K T) ∧
    (∀ T b : ℝ, 0 < T → b < Real.log (1807/1765)/2 →
      (∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
        pinSmall (betaAt L M (K j) g₀) t b) →
      HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S))

theorem su2_pin_limit : FixedObservableLimit PinLimit := by
  obtain ⟨L₀,h⟩ := su2_comparison
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_⟩ := hlim g₀ hg₀
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,fun _ => pin_physical_depth hadm hw,
    fun _ => pin_survival hadm hw hr,fun _ _ => pin_physical_gap hadm hw⟩

#print axioms pin_survival
#print axioms su2_pin_limit
end
end GapChain.Thermal

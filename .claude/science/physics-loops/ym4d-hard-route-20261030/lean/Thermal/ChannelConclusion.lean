import Thermal.ChannelScale

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 1000000
open Filter Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice

def ChannelConclusion (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧
    (∀ m, 0 < m → (∃ᶠ j in atTop, ChannelPhysical L M g₀ K m j) →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)) ∧
    (∀ m, 0 < m → (∃ᶠ j in atTop, FloorAt L M g₀ K m j) →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)) ∧
    (∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ¬FloorAt L M g₀ K D j)

theorem su2_channel_conclusion : FixedObservableLimit ChannelConclusion := by
  obtain ⟨L₀,h⟩ := su2_comparison
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_⟩ := hlim g₀ hg₀
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,fun _ => channel_gap hadm hw.inputs,
    fun _ => channel_floor_gap hadm hw.inputs,channel_ceiling hadm hw.inputs hr⟩

#print axioms su2_channel_conclusion
end
end GapChain.Thermal

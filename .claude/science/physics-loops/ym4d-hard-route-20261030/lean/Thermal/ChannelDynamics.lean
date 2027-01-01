import Thermal.ChannelSlow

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

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def ChannelSlowAt (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (D : ℝ) (j : ℕ) :=
  ∃ᶠ v in atTop, ChannelSlow (betaAt L M (K j) g₀)
    (volumeSide L (K j) v) (D * mesh L K j)

theorem channel_dynamics (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ChannelSlowAt L M g₀ K D j := by
  obtain ⟨D,hD,hh⟩ := channel_ceiling hL h hr
  refine ⟨D,hD,?_⟩
  filter_upwards [hh] with j hj
  have grow := volumeSide_tendsto (L := L) (by have := hL.2; omega) (K j : ℕ)
  intro hbad
  apply hj
  filter_upwards [hbad,grow (eventually_ge_atTop 2)] with v hv size
  exact of_not_not fun hn => hv (channel_slow size hn)

theorem channel_dichotomy (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m) :
    (HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)) ∨
      ∀ᶠ j in atTop, ChannelSlowAt L M g₀ K m j := by
  by_cases hp : ∃ᶠ j in atTop, FloorAt L M g₀ K m j
  · exact .inl (channel_floor_gap hL h hm hp)
  right
  filter_upwards [not_frequently.mp hp] with j hj
  have grow := volumeSide_tendsto (L := L) (by have := hL.2; omega) (K j : ℕ)
  intro hbad
  apply hj
  filter_upwards [hbad,grow (eventually_ge_atTop 2)] with v hv size
  exact of_not_not fun hn => hv (channel_slow size hn)

#print axioms channel_dynamics
#print axioms channel_dichotomy
end
end GapChain.Thermal

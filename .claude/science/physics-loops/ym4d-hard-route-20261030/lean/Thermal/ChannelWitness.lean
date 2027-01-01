import Thermal.ChannelRate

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

def ChannelWitness (β : ℝ) (V : ℕ) (δ : ℝ) :=
  ∃ (b : ZMod V) (k : ℕ) (g H : C(ChannelSpace V,ℝ)), channelShellSpace β b (k+1) 0 g ∧
    0 < channelForm (channelLaw β V) g g ∧
    ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H ∧
    (∫ z, H z ∂channelLaw β V) < δ * channelForm (channelLaw β V) g g

theorem channel_witness {V : ℕ} {β δ : ℝ} (h : ¬ ChannelPoincare β V δ) :
    ChannelWitness β V δ := by
  unfold ChannelPoincare at h
  push Not at h
  obtain ⟨b,k,g,H,hg,hh,he⟩ := h
  have hn : 0 ≤ ∫ z, H z ∂channelLaw β V := by
    apply integral_nonneg
    intro z
    have hs := hh z 0 (fun _ => z) (fun _ => 0)
    have ha := hs (by
      intro a
      simp [channelForm])
    simpa using ha
  refine ⟨b,k,g,H,hg,(channel_pos _ _).lt_of_ne ?_,hh,he⟩
  intro hzero
  rw [← hzero,mul_zero] at he
  exact he.not_ge hn

def ChannelWitnessAt (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) (j : ℕ) :=
  ∃ᶠ v in atTop, ChannelWitness (betaAt L M (K j) g₀)
    (volumeSide L (K j) v) (Real.exp (2*(m * mesh L K j)) - 1)

theorem channel_motion_ceiling {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+}
    {ν : CutoffStates L K} {S : CumulantFamily} (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ m : ℝ, 0 < m ∧ ∀ᶠ j in atTop, ChannelWitnessAt L M g₀ K m j := by
  obtain ⟨D,hd,hbad⟩ := ceiling hr.2.1 (by norm_num : (0:ℝ) < 1)
  have hd' : 0 < (D:ℝ)*1 := by positivity
  refine ⟨_,hd',?_⟩
  have hh : ¬∃ᶠ j in atTop, ChannelMotionAt L M g₀ K (D*1) j :=
    fun hp => hbad (channel_motion_gap hL h hd' hp).1
  filter_upwards [not_frequently.mp hh] with j hj
  intro he
  apply hj
  filter_upwards [he] with v hv
  exact of_not_not fun hn => hv (channel_witness hn)

#print axioms channel_witness
#print axioms channel_motion_ceiling
end
end GapChain.Thermal

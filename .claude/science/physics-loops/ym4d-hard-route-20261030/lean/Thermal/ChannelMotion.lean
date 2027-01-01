import Thermal.ChannelScore
import Thermal.ChannelFrame
import Thermal.ChannelBounds

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {D : Fin V → Prop} [DecidablePred D]

def ChannelFamily (D : Fin V → Prop) [DecidablePred D] (β : ℝ) (z : ChannelSpace V)
    {n : ℕ} (u : Fin n → ChannelSpace V) (w : Fin n → ℝ) :=
  ChannelFrame (channelHaar V) (fun i => w i • channelScore D β z (u i))

def ChannelMajorant (D : Fin V → Prop) [DecidablePred D] (β : ℝ)
    (g H : C(ChannelSpace V,ℝ)) :=
  ∀ (z : ChannelSpace V) (n : ℕ) (u : Fin n → ChannelSpace V) (w : Fin n → ℝ),
    ChannelFamily D β z u w → (∑ i, (w i * (g (u i) - g z))^2) ≤ H z

theorem channel_motion (β : ℝ) {f : C(ChannelSpace V,ℝ)} (hf : channelReads D f) :
    ChannelMajorant D β (channelMean D β f) (channelNoise D β f) := by
  intro z n u w hw
  have h := channel_bessel hw (channelError D β z f)
  simp only [channel_smul,channel_difference β hf,channel_noise β hf] at h
  exact h

def ChannelPoincare (β : ℝ) (V : ℕ) (δ : ℝ) :=
  ∀ (b : ZMod V) (k : ℕ) (g H : C(ChannelSpace V,ℝ)), channelShellSpace β b (k+1) 0 g →
    ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H →
    δ * channelForm (channelLaw β V) g g ≤ ∫ z, H z ∂channelLaw β V

theorem channel_poincare (hv : 2 ≤ V) {δ q : ℝ} (hδ : 0 ≤ δ)
    (hq : 1 ≤ (1+δ)*q^2) (hp : ChannelPoincare β V δ) :
    ChannelStepBound β V q := by
  have : NeZero V := ⟨by omega⟩
  intro b k G hg
  let D := channelInside (channelRadius b) (k+1)
  have hs : channelShellSpace β b (k+1) 0 (channelMean D β G) := by
    refine ⟨channel_shell (channel_radius_step b) β ?_, (channel_preserve _ _ _).trans hg.2⟩
    intro z u he
    exact hg.1 z u fun i hi => he i (by omega)
  have h : channelReads D G := fun z u he => hg.1 z u fun i hi => he i (by
    unfold D channelInside; omega)
  have hh := hp b k _ _ hs (channel_motion β h)
  rw [channel_noise_integral hv] at hh
  dsimp only
  apply le_of_mul_le_mul_left _ (show 0 < 1+δ by positivity)
  linarith only [hh,mul_le_mul_of_nonneg_right hq (channel_pos (channelLaw β V) G)]

#print axioms channel_motion
#print axioms channel_poincare
end
end GapChain.Thermal

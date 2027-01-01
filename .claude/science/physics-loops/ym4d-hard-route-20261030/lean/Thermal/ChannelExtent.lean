import Thermal.ChannelSupport
import Thermal.ChannelBorder
import Thermal.ChannelWitness

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

theorem channel_extent {δ : ℝ} (hv : 2 ≤ V) (hb : 0 ≤ β)
    (h : ChannelWitness β V δ) :
    ∃ (b : ZMod V) (k : ℕ) (g H : C(ChannelSpace V,ℝ)), channelShellSpace β b (k+1) 0 g ∧
      0 < channelForm (channelLaw β V) g g ∧
      ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H ∧
      (∫ z, H z ∂channelLaw β V) < δ * channelForm (channelLaw β V) g g ∧
      (∀ z u, ChannelAgree (channelInside (channelRadius b) (k+1)) ∅ z u → g z = g u) ∧
      ∀ s : Finset (ChannelLinks V), ChannelSupport s g → 2 * Real.exp (-8*β*s.card) < δ := by
  have : NeZero V := ⟨by omega⟩
  obtain ⟨b,k,g,H,hg,hp,hh,he⟩ := h
  refine ⟨b,k,g,H,hg,hp,hh,he,fun _ _ => channel_border_read hb hh,?_⟩
  intro s hs
  exact lt_of_mul_lt_mul_right ((channel_local_poincare hv hb hs hg.2 hh).trans_lt he) hp.le

#print axioms channel_extent
end
end GapChain.Thermal

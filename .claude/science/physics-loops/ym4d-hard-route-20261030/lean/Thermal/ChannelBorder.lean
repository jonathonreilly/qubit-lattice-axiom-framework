import Thermal.ChannelColumn

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

theorem channel_border_read [NeZero V] {b : ZMod V} {k : ℕ} {g H : C(ChannelSpace V,ℝ)}
    (hb : 0 ≤ β) (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    {z u : ChannelSpace V}
    (h : ChannelAgree (channelInside (channelRadius b) (k+1)) ∅ z u) : g z = g u := by
  let D := channelInside (channelRadius b) (k+1)
  let S := channelScore D β z u
  have hr : ChannelPairRatio D β 1 z u := by
    simpa only [Finset.card_empty,Nat.cast_zero,mul_zero,Real.exp_zero] using
      channel_column_ratio h hb (channel_cuts b k)
  have hz : channelForm (channelHaar V) S S = 0 := by
    have ht := channel_score_size hr
    exact le_antisymm (by simpa using ht) (channel_pos _ _)
  by_contra he
  let t := (H z + 1)/(g u - g z)
  have hf : ChannelFamily D β z (fun _ : Fin 1 => u) (fun _ => t) := by
    intro a
    dsimp only
    rw [Fin.sum_univ_one,Fin.sum_univ_one,smul_smul,channel_smul,channel_comm,channel_smul,
      hz,mul_zero,mul_zero]
    exact sq_nonneg _
  have hl := hh z _ _ _ hf
  rw [Fin.sum_univ_one,show t*(g u - g z) = H z+1 from
    div_mul_cancel₀ _ (sub_ne_zero.mpr (Ne.symm he))] at hl
  nlinarith only [hl,sq_nonneg (H z + 1/2)]

#print axioms channel_border_read
end
end GapChain.Thermal

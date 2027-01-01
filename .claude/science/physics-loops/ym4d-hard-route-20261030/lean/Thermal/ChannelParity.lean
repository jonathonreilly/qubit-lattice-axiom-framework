import Thermal.ChannelScale

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

def channelParity (b : ZMod V) (p : ℕ) (z u : ChannelSpace V) : Prop :=
  ∀ i, channelRadius b i % 2 ≠ p % 2 → z i = u i

theorem channel_update {b : ZMod V} {a n p : ℕ} {P Q : C(ChannelSpace V,ℝ)}
    (hs : ChannelSum (channelShellSpace β b a) n P Q)
    {z u : ChannelSpace V} (h : channelParity b p z u) :
    P z - P u = if (a+n)%2 = p%2 then Q z - Q u else -(Q z - Q u) := by
  induction hs with
  | @first f hf =>
    split
    · rfl
    · have he : f z = f u := hf.1 z u fun i hi => h i (by omega)
      rw [he,sub_self,neg_zero]
  | @step n P Q f hs hf w ih =>
    simp only [ContinuousMap.add_apply,ContinuousMap.sub_apply,ContinuousMap.smul_apply,smul_eq_mul]
    by_cases he : (a+(n+1))%2 = p%2
    · rw [if_pos he]
      rw [if_neg (by omega : (a+n)%2 ≠ p%2)] at ih
      linarith
    have hf' : f z = f u := hf.1 z u fun i hi => h i (by omega)
    rw [if_neg he,hf']
    rw [if_pos (by omega : (a+n)%2 = p%2)] at ih
    linarith

theorem channel_jump {b : ZMod V} {a n : ℕ} {P Q : C(ChannelSpace V,ℝ)}
    (hs : ChannelSum (channelShellSpace β b a) n P Q)
    {z u : ChannelSpace V} (h : ∃ p, channelParity b p z u) :
    (P z - P u)^2 ≤ 2*(Q z * Q z + Q u * Q u) := by
  obtain ⟨p,hp⟩ := h
  rw [channel_update hs hp]
  split <;> nlinarith [sq_nonneg (Q z + Q u)]

#print axioms channel_update
#print axioms channel_jump
end
end GapChain.Thermal

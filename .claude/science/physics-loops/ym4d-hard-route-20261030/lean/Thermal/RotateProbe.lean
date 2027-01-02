import Thermal.RotateBalance
import Thermal.RotateCompare

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p d n : ℕ} {β : ℝ} {g T H : C(ChannelSpace V,ℝ)}
  {b : ZMod V} {k : ℕ}

def rotatePair (β : ℝ) (g T : C(ChannelSpace V,ℝ)) (x : RotateIndex V → SU2) :=
  channelForm (channelLaw β V) (T.comp (rotateMap x)) g

def RotateProbe (n d : ℕ) (β : ℝ) (g T : C(ChannelSpace V,ℝ)) :=
  let F := rotatePair β g T
  (RotateDegree d F ∧ RotateLinear F ∧
    (∃ s, s.card ≤ n ∧ RotateReads s F) ∧ ∃ x, F x ≤ 0) ∨ (d = 1 ∧ RotateBalance n F)

theorem rotate_pair_local (hv : 2 ≤ V) (hb : 0 ≤ β)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hp : 24*β*d ≤ 2^p) (T : C(ChannelSpace V,ℝ))
    {x : RotateIndex V → SU2} (hx : RotateNear p d x) :
    let B := channelForm (channelLaw β V)
    (rotatePair β g T x - B g g)^2 ≤
      (2*Real.exp 4*B (g-T) (g-T) + 2*Real.exp 1*(∫ z, H z ∂channelLaw β V)) * B g g := by
  have : NeZero V := ⟨by omega⟩
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  let μ := channelLaw β V
  let E := (g-T)*(g-T)
  let f := T.comp (rotateMap x) - g
  have h₁ : Integrable (fun z => 2 * E (rotateField z x)) μ :=
    (ribbon_int (E.comp (rotateMap x)).continuous).const_mul 2
  have h₂ := (ribbon_int (μ := μ) H.continuous).const_mul (2*Real.exp 1)
  have h : channelForm μ f f ≤ ∫ z, 2 * E (rotateField z x) + 2*Real.exp 1 * H z ∂μ := by
    refine integral_mono (channel_integrable ..)
      (h₁.add h₂) fun z => ?_
    change (T (rotateField z x) - g z) * (T (rotateField z x) - g z) ≤
      2 * ((g (rotateField z x) - T (rotateField z x)) *
        (g (rotateField z x) - T (rotateField z x))) + 2*Real.exp 1 * H z
    linarith only [rotate_local hb hh hp z x hx,
      sq_nonneg (T (rotateField z x) - 2*g (rotateField z x) + g z)]
  rw [integral_add h₁ h₂,
    integral_const_mul,integral_const_mul] at h
  have ht := rotate_transport hb hp hx E (fun z => mul_self_nonneg _)
  change (∫ z, E (rotateField z x) ∂μ) ≤ Real.exp 4 * channelForm μ (g-T) (g-T) at ht
  have hs := channel_schwarz μ f g
  unfold f at hs
  rw [channel_sub] at hs
  change (rotatePair β g T x - channelForm μ g g)^2 ≤
    (2*Real.exp 4*channelForm μ (g-T) (g-T) + 2*Real.exp 1*(∫ z, H z ∂μ)) * channelForm μ g g
  exact hs.trans (mul_le_mul_of_nonneg_right (by linarith only [h,ht]) (channel_pos μ g))

#print axioms rotate_pair_local
end
end GapChain.Thermal

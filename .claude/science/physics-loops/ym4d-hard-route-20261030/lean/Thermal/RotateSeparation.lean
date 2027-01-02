import Thermal.RotateAverage
import Thermal.RotateLoopProbe

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p d n : ℕ} {β δ : ℝ} {g T H : C(ChannelSpace V,ℝ)}
  {b : ZMod V} {k : ℕ}

theorem rotate_separation (hv : 2 ≤ V) (hb : 0 ≤ β)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hp : 24*β*d ≤ 2^p) (hc : 32*δ*rotateCost n d p ≤ 1)
    (ht : RotateProbe n d β g T)
    (hg : 0 < channelForm (channelLaw β V) g g)
    (hl : (∫ z, H z ∂channelLaw β V) < δ * channelForm (channelLaw β V) g g) :
    let B := channelForm (channelLaw β V)
    B g g < 48 * Real.exp 4 * (rotatePrice n p ^ d)^2 * B (g-T) (g-T) := by
  dsimp only
  have h := rotate_averaged hv hb hh hp ht hg
  dsimp only at h
  unfold rotateCost at hc
  have ht' : 0 ≤ 18 * (rotatePrice n p ^ d)^2 * Real.exp 1 := by positivity
  linarith only [h,mul_le_mul_of_nonneg_right hc hg.le,mul_le_mul_of_nonneg_left hl.le ht',hg]

def RotateSeparate (d : ℕ) (a δ β : ℝ) {V : ℕ} (g : C(ChannelSpace V,ℝ)) :=
  ∃ p : ℕ, 24*β*d ≤ 2^p ∧
    ∀ n : ℕ, (1+(n:ℝ))^(4*d) * a ≤ 1 →
      32 * δ * rotateCost n d p ≤ 1 ∧
      ∀ T : C(ChannelSpace V,ℝ), RotateProbe n d β g T →
        let B := channelForm (channelLaw β V)
        B g g < 48 * Real.exp 4 * (rotatePrice n p ^ d)^2 * B (g-T) (g-T)

#print axioms rotate_separation
end
end GapChain.Thermal

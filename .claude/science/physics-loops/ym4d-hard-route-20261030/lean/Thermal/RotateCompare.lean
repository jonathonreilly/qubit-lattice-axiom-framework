import Thermal.RotateRate
import Thermal.RotateError

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p n d : ℕ} {β δ : ℝ} {b : ZMod V} {k : ℕ}
  {g H T : C(ChannelSpace V,ℝ)}

theorem rotate_compare (hv : 2 ≤ V) (hb : 0 ≤ β) (hδ : 0 ≤ δ)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hz : (∫ z, g z ∂channelLaw β V) = 0) (hp : 24*β*d ≤ 2^p)
    (hc : 32 * δ * rotateCost n d p ≤ 1) (ht : RotateTest n d T)
    {ε : ℝ} (he : ∀ z, (g z - T z)^2 ≤ ε) :
    32 * δ * channelForm (channelLaw β V) g g ≤ (∫ z, H z ∂channelLaw β V) + 16*ε := by
  have : NeZero V := ⟨by omega⟩
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  let U := H + ContinuousMap.const (ChannelSpace V) (16*ε)
  have hu (z u) : 16*δ*(g u - g z)^2 ≤ U z := by
    have hn : 0 ≤ H z := by
      have h := hh z 0 (fun _ => z) (fun _ => 0) (by intro a; simp [channelForm])
      simpa using h
    have he' := (sq_nonneg _).trans (he z)
    change _ ≤ H z + 16*ε
    linarith only [mul_le_mul_of_nonneg_left (rotate_error_point hb hh hp ht he z u)
      (show 0 ≤ 16*δ by positivity),mul_le_mul_of_nonneg_right hc
      (show 0 ≤ H z + 16*ε by positivity)]
  have h := channel_spread hv hz hu
  simp only [U,ContinuousMap.add_apply,ContinuousMap.const_apply] at h
  rw [integral_add (ribbon_int H.continuous) (integrable_const _),
    integral_const,probReal_univ,one_smul] at h
  linarith only [h]

def RotateFar (d : ℕ) (a δ β : ℝ) {V : ℕ} (g : C(ChannelSpace V,ℝ)) :=
  ∀ n : ℕ, (1+(n:ℝ))^(4*d) * a ≤ 1 → ∀ T : C(ChannelSpace V,ℝ),
    RotateTest n d T → ∃ z, δ * channelForm (channelLaw β V) g g < (g z - T z)^2

theorem rotate_far (hv : 2 ≤ V) (hb : 0 ≤ β) (hδ : 0 ≤ δ)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hz : (∫ z, g z ∂channelLaw β V) = 0)
    (hl : (∫ z, H z ∂channelLaw β V) < δ * channelForm (channelLaw β V) g g)
    (hp : 24*β*d ≤ 2^p) {a : ℝ}
    (hc : ∀ n : ℕ, (1+(n:ℝ))^(4*d) * a ≤ 1 → 32 * δ * rotateCost n d p ≤ 1) :
    RotateFar d a δ β g := by
  intro n hn T ht
  by_contra! he
  linarith only [rotate_compare hv hb hδ hh hz hp (hc n hn) ht he,hl,
    mul_nonneg hδ (channel_pos (channelLaw β V) g)]

#print axioms rotate_compare
#print axioms rotate_far
end
end GapChain.Thermal

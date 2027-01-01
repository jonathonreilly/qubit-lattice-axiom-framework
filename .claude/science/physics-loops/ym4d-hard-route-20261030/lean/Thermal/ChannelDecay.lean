import Thermal.ChannelWord
import Thermal.ChannelCenter

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

def Radial (β : ℝ) (V : ℕ) (r : ℝ) : Prop :=
  ∀ b : ZMod V, ChannelTest β (channelRadius b) r

theorem channel_cov {a n : ℕ} {b : ZMod V} (hv : 2 ≤ V)
    {m : ℝ} (hm : 0 < m) (ht : Radial β V (Real.exp m))
    {K M : ℝ} {f g : C(ChannelSpace V,ℝ)}
    (hf : channelReads (fun x => channelRadius b x ≤ a) f)
    (hg : channelReads (fun x => a+(n+2) ≤ channelRadius b x) g)
    (hf' : ∀ z, ‖f z‖ ≤ K) (hg' : ∀ z, ‖g z‖ ≤ M) :
    let μ := channelLaw β V
    |(∫ z, f z * g z ∂μ) - (∫ z, f z ∂μ) * ∫ z, g z ∂μ| ≤
      K*M / (Real.exp m - 1) * Real.exp (-m*n) := by
  let μ := channelLaw β V
  have : IsProbabilityMeasure μ := jointState_probability _ _ _ _ hv
  have : NeZero V := ⟨by omega⟩
  let r := Real.exp m
  have hr : 1 < r := Real.one_lt_exp_iff.mpr hm
  have hh : 0 < r-1 := by linarith
  have hK : 0 ≤ K := (norm_nonneg _).trans (hf' 1)
  have hM : 0 ≤ M := (norm_nonneg _).trans (hg' 1)
  obtain ⟨hz,he,hu⟩ := channel_centered μ f g
  let F := channelCenter μ f
  have hs : channelReads (fun x => channelRadius b x ≤ a) F := by
    intro z y hy
    simp only [F,channelCenter,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
      ContinuousMap.one_apply,hf _ _ hy]
  have hb := channel_bound (channel_radius_step b) hv hr (ht b) hs hz hg
  have hf₂ : channelForm μ F F ≤ K^2 := hu.trans (channel_square_bound μ f hf')
  have hg₂ : channelForm μ g g ≤ M^2 := channel_square_bound μ g hg'
  have hr' : 0 < r := by linarith
  have hr₂ : r ≤ r^2 := by nlinarith
  have hw : ((r-1)*r^(n+1) * |channelForm μ F g|)^2 ≤ (r*K*M)^2 := by
    rw [mul_pow,sq_abs,mul_pow (r*K) M,mul_pow r K]
    exact hb.trans (mul_le_mul (mul_le_mul hr₂ hf₂ (channel_pos μ _) (sq_nonneg _))
      hg₂ (channel_pos μ _) (by positivity))
  have hl := (sq_le_sq₀ (by positivity) (by positivity)).mp hw
  dsimp only
  rw [← he,neg_mul,Real.exp_neg,mul_comm m,Real.exp_nat_mul]
  change |channelForm μ F g| ≤ K*M/(r-1) * (r^n)⁻¹
  rw [← div_eq_mul_inv,le_div_iff₀ (by positivity),le_div_iff₀ hh]
  apply le_of_mul_le_mul_left _ hr'
  rw [pow_succ] at hl
  linarith only [hl]

#print axioms channel_cov
end
end GapChain.Thermal

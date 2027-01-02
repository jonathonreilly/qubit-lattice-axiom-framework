import Thermal.RotateLayer

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p d : ℕ} {x : RotateIndex V → SU2} {β : ℝ}

/-- Quasi-invariance for changing at most d spatial links, uniform in V. -/
theorem rotate_density (hb : 0 ≤ β) (hp : 24*β*d ≤ 2^p)
    (hx : RotateNear p d x) (z : ChannelSpace V) :
    channelWeight β V z ≤ Real.exp 4 * channelWeight β V (rotateField z x) := by
  obtain ⟨_,_,_,hs⟩ := rotate_near_support hx
  have ht := Finset.prod_le_prod (s := Finset.univ)
    (fun i _ => (channel_factor_pos β i z).le) (fun i _ => rotate_layer hb hs i)
  rw [Finset.prod_mul_distrib,← Real.exp_sum,← Finset.mul_sum,Finset.sum_add_distrib,
    ← Finset.mul_sum,Equiv.sum_comp (finRotate V).symm] at ht
  refine ht.trans (mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr ?_)
    (jointDensity_pos ..).le)
  have hw := mul_le_mul_of_nonneg_left (rotate_total hx) hb
  have hh : β * (d*(6/(2:ℝ)^p)) ≤ 1/4 := by
    rw [← mul_div_assoc,← mul_div_assoc,div_le_iff₀ (by positivity)]
    linarith only [hp]
  linarith only [hw,hh]

def rotateMap (x : RotateIndex V → SU2) : C(ChannelSpace V,ChannelSpace V) :=
  ⟨fun z => rotateField z x,by unfold rotateField; fun_prop⟩

theorem rotate_haar (x : RotateIndex V → SU2) (f : ChannelSpace V → ℝ) :
    (∫ z, f (rotateField z x) ∂channelHaar V) = ∫ z, f z ∂channelHaar V := by
  let y : ChannelSpace V := fun i => (1,fun e => x (i,e))
  have : (channelHaar V).IsMulLeftInvariant := by
    unfold channelHaar jointHaar rectGaugeHaar rectHaar; infer_instance
  have he (z : ChannelSpace V) : rotateField z x = y*z := by
    funext i
    exact Prod.ext (one_mul _).symm rfl
  simp only [he]
  exact integral_mul_left_eq_self f y

theorem rotate_transport (hb : 0 ≤ β) (hp : 24*β*d ≤ 2^p)
    (hx : RotateNear p d x) (f : C(ChannelSpace V,ℝ)) (hf : ∀ z, 0 ≤ f z) :
    (∫ z, f (rotateField z x) ∂channelLaw β V) ≤ Real.exp 4 * ∫ z, f z ∂channelLaw β V := by
  let w := channelWeight β V
  have hw : Continuous w := continuous_jointDensity ..
  have h₁ := ribbon_int (μ := channelHaar V) (hw.mul (f.comp (rotateMap x)).continuous)
  have h₂ := ribbon_int (μ := channelHaar V) ((hw.mul f.continuous).comp (rotateMap x).continuous)
  have h : (∫ z, w z * f (rotateField z x) ∂channelHaar V) ≤
      ∫ z, Real.exp 4 * (w (rotateField z x) * f (rotateField z x)) ∂channelHaar V := by
    refine integral_mono h₁ (h₂.const_mul _) fun z => ?_
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right (rotate_density hb hp hx z) (hf _)
  rw [integral_const_mul,rotate_haar x (fun z => w z * f z)] at h
  change (∫ z, (f.comp (rotateMap x)) z ∂channelLaw β V) ≤ _
  rw [channel_law_eval,channel_law_eval,← mul_div_assoc]
  exact div_le_div_of_nonneg_right h (integral_nonneg fun _ => (jointDensity_pos ..).le)

#print axioms rotate_density
#print axioms rotate_haar
#print axioms rotate_transport
end
end GapChain.Thermal

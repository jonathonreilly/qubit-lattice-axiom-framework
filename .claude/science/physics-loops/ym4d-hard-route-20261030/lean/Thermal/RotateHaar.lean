import Thermal.RotateProbe

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {g T : C(ChannelSpace V,ℝ)}
open Function

def rotateRaw (z : ChannelSpace V) (i : RotateIndex V) := (z i.1).2 i.2

/-- Average the translated correlation over the whole spatial rotation group. -/
theorem rotate_pair_zero (hv : 2 ≤ V) (hz : (∫ z, g z ∂channelLaw β V) = 0)
    (ht : ∀ z u, rotateRaw z = rotateRaw u → T z = T u) :
    ∃ x, rotatePair β g T x ≤ 0 := by
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  let μ := channelLaw β V
  let ν : Measure (RotateIndex V → SU2) := Measure.pi fun _ => linkHaar
  have : IsProbabilityMeasure ν := by unfold ν; infer_instance
  have : ν.IsMulLeftInvariant := by unfold ν; infer_instance
  let F (x : RotateIndex V → SU2) (z : ChannelSpace V) := T (rotateField z x⁻¹) * g z
  have hf : Continuous (Function.uncurry F) := by
    unfold F Function.uncurry rotateField
    fun_prop
  let A (x : RotateIndex V → SU2) := T (rotateField 1 x⁻¹)
  have he (x : RotateIndex V → SU2) (z : ChannelSpace V) :
      T (rotateField z x⁻¹) = A ((rotateRaw z)⁻¹ * x) := by
    unfold A
    rw [mul_inv_rev,inv_inv]
    apply ht
    funext i
    exact (mul_one _).symm
  have hh (z) : (∫ x, F x z ∂ν) = (∫ x, A x ∂ν) * g z := by
    simp only [F,he,integral_mul_const]
    rw [integral_mul_left_eq_self]
  have h := integral_integral_swap (μ := ν) (ν := μ) (f := F) (ribbon_int hf)
  change (∫ z, g z ∂μ) = 0 at hz
  simp only [hh,integral_const_mul,hz,mul_zero] at h
  by_contra! hn
  have hc : Continuous (fun x => ∫ z, F x z ∂μ) := by
    simpa only [Measure.restrict_univ] using
      continuous_parametric_integral_of_continuous (μ := μ) (f := F) hf
        (isCompact_univ : IsCompact (Set.univ : Set (ChannelSpace V)))
  exact (integral_pos_of_integrable_nonneg_nonzero (x := 1) hc
    (ribbon_int hc) (fun x => (hn x⁻¹).le) (hn (1⁻¹)).ne').ne' h

theorem rotate_pair_linear (hv : 2 ≤ V)
    (ht : ∀ z, RotateLinear (fun x => T (rotateField z x))) :
    RotateLinear (rotatePair β g T) := by
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  let μ := channelLaw β V
  intro x i
  let A (v : SU2) := T.comp (rotateMap (update x i v))
  let B := A sideTurn + A sideTurn⁻¹
  have he (u v : SU2) : A (u*v) + A (u⁻¹*v) =
      B + halfTrace u • ((2:ℝ) • A v - B) := by
    ext z
    obtain ⟨c,h⟩ := ht z x i
    have h₁ := h sideTurn 1
    have ha : halfTrace sideTurn = 0 := by simp [sideTurn,halfTrace,Matrix.trace,Fin.sum_univ_two]
    rw [ha,mul_one,mul_one] at h₁
    simp only [A,B,ContinuousMap.add_apply,ContinuousMap.smul_apply,ContinuousMap.sub_apply,
      ContinuousMap.comp_apply,rotateMap,ContinuousMap.coe_mk,smul_eq_mul]
    linear_combination h u v - (1-halfTrace u)*h₁
  refine ⟨channelForm μ B g/2, fun u v => ?_⟩
  change channelForm μ (A (u*v)) g + channelForm μ (A (u⁻¹*v)) g =
    _ + _ * (channelForm μ (A v) g - _)
  rw [← channel_add,he,channel_add,channel_smul,channel_sub,channel_smul]
  ring

#print axioms rotate_pair_zero
#print axioms rotate_pair_linear
end
end GapChain.Thermal

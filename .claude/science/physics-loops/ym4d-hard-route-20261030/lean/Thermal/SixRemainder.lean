import Thermal.SixMoment

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable (u v : Slice sixBox)

def fourthError (β : ℝ) := 3*(32*β)^4

theorem fourth_error_nonneg (β : ℝ) : 0 ≤ fourthError β := by
  unfold fourthError
  positivity

theorem even_spread {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/32) :
    baseline β ≤ evenMean u v β ∧ evenMean u v β ≤ baseline β + 2*fourthError β := by
  let μ := gaugeHaar sixBox
  let A (g) := 1+(β*gaugeSum u v g)^2/2
  let C (b : ℝ) (g) := Real.cosh (b*gaugeSum u v g)
  have hc := continuous_gaugeSum u v
  have hi : Integrable A μ :=
    Continuous.integrable_of_hasCompactSupport (by unfold A; fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj (b) : Integrable (C b) μ :=
    Continuous.integrable_of_hasCompactSupport (by unfold C; fun_prop) (HasCompactSupport.of_compactSpace _)
  have hh (g) : A g ≤ C β g ∧ C β g ≤ A g + (32*β)^4*(C (1/32) g-1) := by
    have h := cosh_remainder (by positivity : 0 ≤ 32*β) (by linarith) (1/32*gaugeSum u v g)
    rw [show 32*β*(1/32*gaugeSum u v g) = β*gaugeSum u v g by ring] at h
    exact h
  have ha : (∫ g, A g ∂μ) = baseline β := baseline_integral u v β
  have ht : Integrable (fun g => C (1/32) g - 1) μ := (hj _).sub (integrable_const _)
  refine ⟨ha.ge.trans (integral_mono hi (hj β) fun g => (hh g).1),?_⟩
  have h := integral_mono (hj β) (hi.add (ht.const_mul ((32*β)^4))) fun g => (hh g).2
  change (∫ g, C β g ∂μ) ≤ ∫ g, A g + (32*β)^4*(C (1/32) g-1) ∂μ at h
  rw [integral_add hi (ht.const_mul _),ha,integral_const_mul,integral_sub (hj _) (integrable_const _),
    integral_const,probReal_univ,one_smul] at h
  refine h.trans (add_le_add_right ?_ _)
  have hl : (∫ g, C (1/32) g ∂μ) ≤ 7 := even_ceiling u v
  unfold fourthError
  linarith only [mul_le_mul_of_nonneg_left hl (show 0 ≤ (32*β)^4 by positivity)]

def relativeError (β : ℝ) := fourthError β / (1+fourthError β)

theorem relative_range {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/63) :
    0 < relativeError β ∧ relativeError β ≤ 1/6 := by
  have hp : 0 < fourthError β := by unfold fourthError; positivity
  refine ⟨div_pos hp (by positivity), (div_le_iff₀ (by positivity : 0 < 1+fourthError β)).mpr ?_⟩
  have hx := pow_le_pow_left₀ (by positivity : 0 ≤ 32*β)
    (by linarith : 32*β ≤ 32/63) 4
  unfold fourthError
  linarith only [hx]

def anchor (β : ℝ) := minor β sixBox * (baseline β * (1+relativeError β))

theorem anchor_pos (β : ℝ) : 0 < anchor β := by
  have h := fourth_error_nonneg β
  have ha : 0 < baseline β := lt_of_lt_of_le zero_lt_one (baseline_ge β)
  unfold anchor relativeError minor
  positivity

theorem fourth_relative {β : ℝ} (hb : 0 < β) (hu : β ≤ 1/32) :
    |transferKernel β sixBox (u,v) -
      anchor β * halfWeight β sixBox u * halfWeight β sixBox v| ≤
      relativeError β * transferKernel β sixBox (u,v) := by
  let M := evenMean u v β
  let A := baseline β
  let r := fourthError β
  let t := relativeError β
  have hh : |M - A*(1+t)| ≤ t*M := by
    obtain ⟨hl,hh⟩ := even_spread u v hb hu
    have hp : 0 ≤ r := fourth_error_nonneg β
    have ht : t*(1+r) = r := div_mul_cancel₀ _ (by positivity)
    have hz : 0 ≤ t := div_nonneg hp (by positivity)
    have hx : 0 ≤ 1-t := sub_nonneg.mpr ((div_le_one (by positivity : 0 < 1+r)).mpr (by linarith))
    have ha : 1 ≤ A := baseline_ge β
    change A ≤ M at hl
    change M ≤ A+2*r at hh
    rw [abs_le]
    constructor
    · linarith only [hl,mul_le_mul_of_nonneg_left hl hz]
    · linarith only [mul_le_mul_of_nonneg_left hh hx,mul_le_mul_of_nonneg_left ha hz,ht]
  let w := halfWeight β sixBox
  let p := w u * w v * minor β sixBox
  have hp : 0 < p := mul_pos (mul_pos (Real.exp_pos _) (Real.exp_pos _)) (Real.exp_pos _)
  have he : transferKernel β sixBox (u,v) = p * M := by
    change w u * w v * (∫ g, temporal β sixBox (u,gaugeAction sixBox (v,g)) ∂gaugeHaar sixBox) = _
    rw [gauge_identity,← mul_assoc]
  have ht : anchor β * w u * w v = p * (A*(1+t)) := by unfold anchor p A t; ring
  rw [he,ht,← mul_sub,abs_mul,abs_of_pos hp,mul_left_comm (relativeError β)]
  exact mul_le_mul_of_nonneg_left hh hp.le

#print axioms fourth_error_nonneg
#print axioms even_spread
#print axioms relative_range
#print axioms anchor_pos
#print axioms fourth_relative
end
end GapChain.Thermal

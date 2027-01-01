import Mathlib

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
variable {X : Type} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsFiniteMeasure μ]

def channelForm (μ : Measure X) (f g : C(X,ℝ)) : ℝ := ∫ z, f z * g z ∂μ

theorem channel_integrable (μ : Measure X) [IsFiniteMeasure μ] (f g : C(X,ℝ)) :
    Integrable (fun z => f z * g z) μ :=
  (f.continuous.mul g.continuous).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

omit [CompactSpace X] [BorelSpace X] in
theorem channel_comm (μ : Measure X) (f g : C(X,ℝ)) :
    channelForm μ f g = channelForm μ g f := by
  simp only [channelForm,mul_comm]

omit [CompactSpace X] [BorelSpace X] in
theorem channel_pos (μ : Measure X) (f : C(X,ℝ)) : 0 ≤ channelForm μ f f :=
  integral_nonneg fun _ => mul_self_nonneg _

theorem channel_add (μ : Measure X) [IsFiniteMeasure μ] (f g h : C(X,ℝ)) :
    channelForm μ (f+g) h = channelForm μ f h + channelForm μ g h := by
  simp only [channelForm,ContinuousMap.add_apply,add_mul]
  exact integral_add (channel_integrable ..) (channel_integrable ..)

theorem channel_sub (μ : Measure X) [IsFiniteMeasure μ] (f g h : C(X,ℝ)) :
    channelForm μ (f-g) h = channelForm μ f h - channelForm μ g h := by
  simp only [channelForm,ContinuousMap.sub_apply,sub_mul]
  exact integral_sub (channel_integrable ..) (channel_integrable ..)

omit [CompactSpace X] [BorelSpace X] in
theorem channel_smul (μ : Measure X) (f g : C(X,ℝ)) (a : ℝ) :
    channelForm μ (a • f) g = a * channelForm μ f g := by
  simp only [channelForm,ContinuousMap.smul_apply,smul_eq_mul,mul_assoc,integral_const_mul]

theorem channel_plus (μ : Measure X) [IsFiniteMeasure μ] (f g : C(X,ℝ)) (w : ℝ) :
    channelForm μ (f+w • g) (f+w • g) =
      channelForm μ f f + 2*w*channelForm μ f g + w^2*channelForm μ g g := by
  rw [channel_add,channel_comm μ f,channel_smul,channel_comm μ g,
    channel_add,channel_smul,channel_add,channel_smul,channel_comm μ g f]
  ring

theorem channel_minus (μ : Measure X) [IsFiniteMeasure μ] (f g : C(X,ℝ)) (w : ℝ) :
    channelForm μ (w • g-f) (w • g-f) =
      channelForm μ f f - 2*w*channelForm μ f g + w^2*channelForm μ g g := by
  rw [channel_sub,channel_smul,channel_comm μ g,channel_comm μ f,
    channel_sub,channel_smul,channel_sub,channel_smul,channel_comm μ g f]
  ring

theorem channel_schwarz (μ : Measure X) [IsFiniteMeasure μ] (f g : C(X,ℝ)) :
    channelForm μ f g ^ 2 ≤ channelForm μ f f * channelForm μ g g := by
  have h (w : ℝ) := channel_pos μ (w • g-f)
  simp only [channel_minus] at h
  rcases (channel_pos μ g).eq_or_lt with he|hp
  · rw [← he,mul_zero]
    by_contra! hn
    have hb := h ((channelForm μ f f + 1) / (2 * channelForm μ f g))
    rw [← he,mul_zero,add_zero] at hb
    have hx : channelForm μ f g ≠ 0 := by exact fun h' => by simp [h'] at hn
    rw [show 2 * ((channelForm μ f f + 1) / (2 * channelForm μ f g)) * channelForm μ f g =
      channelForm μ f f + 1 by field_simp] at hb
    linarith
  have hb := h (channelForm μ f g / channelForm μ g g)
  field_simp at hb
  linarith

#print axioms channel_integrable
#print axioms channel_comm
#print axioms channel_pos
#print axioms channel_add
#print axioms channel_sub
#print axioms channel_smul
#print axioms channel_plus
#print axioms channel_minus
#print axioms channel_schwarz
end
end GapChain.Thermal

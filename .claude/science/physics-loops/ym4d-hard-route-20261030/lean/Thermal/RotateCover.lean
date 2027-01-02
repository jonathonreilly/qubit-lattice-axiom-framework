import Thermal.RotateFlip
import Thermal.RotateLoopProbe

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V n : ℕ} {T g : C(ChannelSpace V,ℝ)} {β : ℝ} {A : Type}

theorem rotate_cover (hv : 2 ≤ V) (hz : (∫ z, g z ∂channelLaw β V) = 0)
    (c : ℝ) (t : Finset A) (r : A → ℝ) (w : A → List (RotateIndex V × Bool))
    (hn : ∀ a ∈ t, ((w a).map Prod.fst).Nodup) (hc : RotateCover n t w)
    (he : ∀ z, T z = c + ∑ a ∈ t, r a * halfTrace (rotateWord (rotateRaw z) (w a))) :
    RotateProbe n 1 β g T := by
  refine .inr ⟨rfl,?_⟩
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  obtain ⟨s,b,hb,hm⟩ := hc
  have ht := rotate_loops T c t r w hn
    (d := t.sup (fun a => (w a).length)) (fun _ ha => Finset.le_sup (f := fun a => (w a).length) ha)
    (S := Finset.univ) le_rfl (fun _ _ _ _ => Finset.mem_univ _) he
  refine ⟨rotate_pair_linear hv (fun z => (ht z).2.1),s,b,hb,?_⟩
  let μ := channelLaw β V
  let U (i : RotateIndex V) := T.comp (rotateMap (Function.update 1 i centerMinus))
  let D (i : RotateIndex V) := fun z => (T z - U i z)*g z
  have hu (i) : Integrable (D i) μ := channel_integrable μ (T-U i) g
  have hid : T.comp (rotateMap 1) = T := by
    ext z
    exact congrArg T (rotate_one z)
  have hstep (i) : rotatePair β g T 1 - rotatePair β g T (Function.update 1 i centerMinus) =
      ∫ z, D i z ∂μ := by
    unfold rotatePair
    rw [hid,← channel_sub]
    rfl
  simp only [hstep,← integral_const_mul]
  rw [← integral_finsetSum s (fun i _ => (hu i).const_mul (b i))]
  have hx (z) : (∑ i ∈ s, b i * D i z) = 2 * (T z * g z - c * g z) := by
    simp only [D,← mul_assoc,← Finset.sum_mul]
    have hy : ∑ i ∈ s, b i * (T z - U i z) = 2*(T z-c) :=
      rotate_flip_sum c t r w hn he s b hm z
    rw [hy]
    ring
  change (∫ z, g z ∂μ) = 0 at hz
  simp only [hx,integral_const_mul,integral_sub (channel_integrable μ T g)
    ((ribbon_int g.continuous).const_mul c),hz,mul_zero,sub_zero]
  unfold rotatePair
  rw [hid]
  rfl

#print axioms rotate_cover
end
end GapChain.Thermal

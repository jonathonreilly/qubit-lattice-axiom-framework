import Thermal.RotateHaar
import Thermal.RotateSums

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V n d : ℕ} {β : ℝ} {g T : C(ChannelSpace V,ℝ)} {A : Type}

theorem rotate_word_cont (w : List (RotateIndex V × Bool)) :
    Continuous (fun z => rotateWord (rotateRaw z) w) := by
  induction w with
  | nil => exact continuous_const
  | cons a w ih =>
    obtain ⟨i,q⟩ := a
    simp only [rotateWord]
    apply Continuous.mul _ ih
    cases q <;> simp only [Bool.false_eq_true,↓reduceIte,rotateRaw] <;> fun_prop

theorem rotate_pair_degree (hv : 2 ≤ V) (β : ℝ) (g : C(ChannelSpace V,ℝ))
    (c : ℝ) (t : Finset A) (r : A → ℝ) (w : A → List (RotateIndex V × Bool))
    (hd : ∀ a ∈ t, (w a).length ≤ d)
    (he : ∀ z, T z = c + ∑ a ∈ t, r a * halfTrace (rotateWord (rotateRaw z) (w a))) :
    RotateDegree d (rotatePair β g T) := by
  classical
  have : IsProbabilityMeasure (channelLaw β V) := jointState_probability _ _ _ _ hv
  induction t using Finset.induction_on generalizing T with
  | empty =>
    refine .part (s := ∅) (by simp) (fun x y _ => ?_)
    have h : T.comp (rotateMap x) = T.comp (rotateMap y) := by
      ext z
      simp only [ContinuousMap.comp_apply,he,Finset.sum_empty]
    unfold rotatePair
    rw [h]
  | @insert a t ha ih =>
    simp only [Finset.mem_insert,forall_eq_or_imp] at hd
    let U : C(ChannelSpace V,ℝ) := ⟨fun z => r a * halfTrace (rotateWord (rotateRaw z) (w a)),
      continuous_const.mul (continuous_halfTrace.comp (rotate_word_cont (w a)))⟩
    have hm := ih (T := T-U) hd.2 (fun z => by
      rw [ContinuousMap.sub_apply,he,Finset.sum_insert ha]
      unfold U
      simp only [ContinuousMap.coe_mk]
      ring)
    have hl : RotateDegree d (rotatePair β g U) := by
      refine .part (s := ((w a).map Prod.fst).toFinset)
        ((List.toFinset_card_le _).trans (by simpa using hd.1)) (fun x y h => ?_)
      have h' : U.comp (rotateMap x) = U.comp (rotateMap y) := by
        ext z
        have h₁ : rotateWord (rotateRaw (rotateField z x)) (w a) =
            rotateWord (rotateRaw (rotateField z y)) (w a) := by
          apply rotate_word_read
          intro i hi
          exact congrArg (· * rotateRaw z i) (h i (List.mem_toFinset.mpr hi))
        simp only [ContinuousMap.comp_apply,rotateMap,U,ContinuousMap.coe_mk,h₁]
      unfold rotatePair
      rw [h']
    convert RotateDegree.add hm hl using 1
    funext x
    unfold rotatePair
    rw [← channel_add]
    congr 1
    ext z
    simp

theorem rotate_loop_probe (hv : 2 ≤ V) (hz : (∫ z, g z ∂channelLaw β V) = 0)
    (c : ℝ) (t : Finset A) (r : A → ℝ) (w : A → List (RotateIndex V × Bool))
    (hn : ∀ a ∈ t, ((w a).map Prod.fst).Nodup) (hd : ∀ a ∈ t, (w a).length ≤ d)
    {S : Finset (RotateIndex V)} (hc : S.card ≤ n)
    (hs : ∀ a ∈ t, ∀ i ∈ (w a).map Prod.fst, i ∈ S)
    (he : ∀ z, T z = c + ∑ a ∈ t, r a * halfTrace (rotateWord (rotateRaw z) (w a))) :
    RotateProbe n d β g T := by
  left
  refine ⟨rotate_pair_degree hv β g c t r w hd he,rotate_pair_linear hv
    (fun z => (rotate_loops T c t r w hn hd hc hs he z).2.1),
    ⟨S,hc,?_⟩,rotate_pair_zero hv hz (fun z u h => by rw [he,he,h])⟩
  intro x y h
  have hh : T.comp (rotateMap x) = T.comp (rotateMap y) := by
    ext z
    simp only [ContinuousMap.comp_apply,rotateMap,ContinuousMap.coe_mk,he]
    exact (rotate_sums c t r w hn hd hs (rotateRaw z)).2.2 x y h
  unfold rotatePair
  rw [hh]

#print axioms rotate_word_cont
#print axioms rotate_pair_degree
#print axioms rotate_loop_probe
end
end GapChain.Thermal

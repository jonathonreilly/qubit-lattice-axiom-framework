import Thermal.ChannelRadius

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 Stage3b YangMills YangMills.Construction TransferOperators
variable {V : ℕ}

theorem channel_word {J : Type} [Fintype J] {w : ℕ}
    (F : WordFamily (fun _ => V) V J w) (x : J → ℂ) (b : ZMod V)
    {G : ChannelSpace V → ℝ} (hG : ∀ z, (G z : ℂ) = F.value x b z)
    {S : Fin V → Prop}
    (hs : ∀ (i : Fin V) (k : Fin w), (i.val : ZMod V)-b = k.val →
      S i ∧ S ((finRotate V).symm i)) :
    Continuous G ∧ ∀ z u : ChannelSpace V, (∀ i, S i → z i = u i) → G z = G u := by
  have he : G = fun z => (F.value x b z).re := by
    funext z
    rw [← hG]
    rfl
  constructor
  · rw [he]
    exact Complex.continuous_re.comp (F.continuous_value x b)
  intro z u hu
  apply Complex.ofReal_injective
  rw [hG,hG]
  unfold WordFamily.value
  refine Finset.sum_congr rfl fun j _ => congrArg (fun y => x j * y) ?_
  unfold jointMark
  refine Finset.prod_congr rfl fun i _ => ?_
  by_cases h : (i.val : ZMod V)-b ∈ Set.range (fun k : Fin w => (k.val : ZMod V))
  · obtain ⟨k,hk⟩ := h
    obtain ⟨hi,hp⟩ := hs i k hk.symm
    rw [hu i hi,hu _ hp]
  dsimp only
  rw [F.support j _ h]
  rfl

theorem channel_near [NeZero V] {w : ℕ} (b : ZMod V) (hv : 2*w ≤ V)
    (i : Fin V) (k : Fin w) (h : (i.val : ZMod V)-b = k.val) :
    channelRadius b i ≤ w ∧ channelRadius b ((finRotate V).symm i) ≤ w := by
  have hi := channel_radius_pos (by omega) h (by omega)
  have hh := channel_radius_step b i
  omega

theorem channel_far [NeZero V] {a w n : ℕ} (b : ZMod V) (hv : 2*(a+n+w+3) ≤ V)
    (i : Fin V) (k : Fin w) (h : (i.val : ZMod V)-(b+((a+n+3:ℕ) : ZMod V)) = k.val) :
    a+(n+2) ≤ channelRadius b i ∧ a+(n+2) ≤ channelRadius b ((finRotate V).symm i) := by
  have ht : (i.val : ZMod V)-b = ((a+n+3+k.val:ℕ) : ZMod V) := by
    rw [Nat.cast_add,← h]
    abel
  have hi := channel_radius_pos (by omega) ht (by omega)
  have hh := channel_radius_step b i
  omega

#print axioms channel_word
#print axioms channel_near
#print axioms channel_far
end
end GapChain.Thermal

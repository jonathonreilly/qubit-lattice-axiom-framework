import Thermal.ChannelRadius

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

def channelCuts (D : Fin V → Prop) [DecidablePred D] :=
  Finset.univ.filter fun i => ¬(D i ↔ D ((finRotate V).symm i))

theorem channel_cut_edge [NeZero V] (b : ZMod V) (k : ℕ) (j : Fin V)
    (he : ¬(channelInside (channelRadius b) (k+1) (finRotate V j) ↔
        channelInside (channelRadius b) (k+1) j)) :
    ((j.val : ZMod V)-b).val = k ∨ ((j.val : ZMod V)-b).val = V-(k+1) := by
  have ht : ((finRotate V j).val : ZMod V) - b = ((j.val : ZMod V) - b)+1 := by
    have h : ((finRotate V j).val : ZMod V) = (j.val : ZMod V) + 1 := by
      have hh := zmod_val_rotate (j.val : ZMod V)
      have hu : (⟨(j.val : ZMod V).val,ZMod.val_lt _⟩ : Fin V) = j :=
        Fin.ext (ZMod.val_natCast_of_lt j.isLt)
      rw [hu] at hh
      rw [← hh,ZMod.natCast_zmod_val]
    rw [h]
    abel
  unfold channelInside channelRadius at he
  rw [ht,zmod_val_rotate,Stage4.finRotate_val_if] at he
  have h := ZMod.val_lt ((j.val : ZMod V)-b)
  dsimp only at he
  split_ifs at he <;> omega

theorem channel_cuts [NeZero V] (b : ZMod V) (k : ℕ) :
    (channelCuts (channelInside (channelRadius b) (k+1))).card ≤ 2 := by
  let s := channelCuts (channelInside (channelRadius b) (k+1))
  let f (i : Fin V) := ((((finRotate V).symm i).val : ZMod V)-b).val
  have hi : Set.InjOn f s := by
    intro i _ j _ h
    have he := congrArg (fun a : ℕ => (a : ZMod V)) h
    simp only [f,ZMod.natCast_zmod_val,sub_left_inj] at he
    have ht := congrArg ZMod.val he
    rw [ZMod.val_natCast_of_lt ((finRotate V).symm i).isLt,
      ZMod.val_natCast_of_lt ((finRotate V).symm j).isLt] at ht
    exact (finRotate V).symm.injective (Fin.ext ht)
  have hs : s.image f ⊆ ({k,V-(k+1)} : Finset ℕ) := by
    intro t ht
    obtain ⟨i,he,rfl⟩ := Finset.mem_image.mp ht
    have hh := (Finset.mem_filter.mp he).2
    simp only [Finset.mem_insert,Finset.mem_singleton]
    exact channel_cut_edge b k ((finRotate V).symm i) (by rw [Equiv.apply_symm_apply]; exact hh)
  rw [← Finset.card_image_of_injOn hi]
  exact (Finset.card_le_card hs).trans ((Finset.card_insert_le _ _).trans (by simp))

#print axioms channel_cut_edge
#print axioms channel_cuts
end
end GapChain.Thermal

import Thermal.ChannelBound

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ}

def channelRadius (b : ZMod V) (i : Fin V) : ℕ :=
  min ((i.val : ZMod V)-b).val (V-((i.val : ZMod V)-b).val)

theorem channel_radius_step [NeZero V] (b : ZMod V) :
    channelStep (channelRadius b) := by
  intro k
  obtain ⟨i,rfl⟩ := (finRotate V).surjective k
  rw [Equiv.symm_apply_apply]
  have ht : ((finRotate V i).val : ZMod V) - b = ((i.val : ZMod V) - b)+1 := by
    have h : ((finRotate V i).val : ZMod V) = (i.val : ZMod V) + 1 := by
      have hh := zmod_val_rotate (i.val : ZMod V)
      have hu : (⟨(i.val : ZMod V).val,ZMod.val_lt _⟩ : Fin V) = i :=
        Fin.ext (ZMod.val_natCast_of_lt i.isLt)
      rw [hu] at hh
      rw [← hh,ZMod.natCast_zmod_val]
    rw [h]
    abel
  unfold channelRadius
  rw [ht,zmod_val_rotate,Stage4.finRotate_val_if]
  have hu := ZMod.val_lt ((i.val : ZMod V)-b)
  dsimp only
  split_ifs <;> omega

theorem channel_radius_pos {b : ZMod V} {i : Fin V} {t : ℕ} (ht : 2*t ≤ V)
    (he : (i.val : ZMod V) - b = t) (hi : t < V) :
    channelRadius b i = t := by
  unfold channelRadius
  rw [he,ZMod.val_natCast_of_lt hi]
  omega

#print axioms channel_radius_step
#print axioms channel_radius_pos
end
end GapChain.Thermal

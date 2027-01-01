import Thermal.ChannelArea
import Thermal.ChannelTight

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

theorem channel_origin_cuts [NeZero V] (hv : 2 ≤ V) :
    (channelCuts (channelInside (channelRadius (0 : ZMod V)) 1)).card = 2 := by
  let D := channelInside (channelRadius (0 : ZMod V)) 1
  have hd (i : Fin V) : D i ↔ i.val = 0 := by
    simp only [D,channelInside,channelRadius,sub_zero,ZMod.val_natCast_of_lt i.isLt]
    omega
  let a : Fin V := ⟨0,by omega⟩
  have he : (finRotate V a).val = 1 := by rw [Stage4.finRotate_val_if]; dsimp [a]; split <;> omega
  have ha : D a := (hd a).mpr rfl
  have hb : ¬D (finRotate V a) := fun h => by have := (hd _).mp h; omega
  have hne : a ≠ finRotate V a := fun h => hb (h ▸ ha)
  have hc : ¬D ((finRotate V).symm a) := by
    intro h
    have hh : (finRotate V).symm a = a := Fin.ext ((hd _).mp h)
    exact hne ((finRotate V).symm_apply_eq.mp hh)
  have hs : ({a,finRotate V a} : Finset (Fin V)) ⊆ channelCuts D := by
    intro i hi
    simp only [Finset.mem_insert,Finset.mem_singleton] at hi
    rcases hi with rfl | rfl
    · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,fun h => hc (h.mp ha)⟩
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,fun h => hb (h.mpr (by
      rw [Equiv.symm_apply_apply]; exact ha))⟩
  exact le_antisymm (channel_cuts 0 0) (by
    have ht := Finset.card_le_card hs
    rw [Finset.card_pair hne] at ht
    exact ht)

theorem channel_ratio_iff (hv : 2 ≤ V) (hb : 0 ≤ β) (c : ℝ) :
    (∀ (b : ZMod V) (k : ℕ),
      ChannelRatio (channelInside (channelRadius b) (k+1)) β c) ↔
      c ≤ Real.exp (-24*β*V^3) := by
  have : NeZero V := ⟨by omega⟩
  constructor
  · intro h
    have he := channel_tight _ (h 0 0)
    rw [channel_origin_cuts hv,sq,← Real.exp_add] at he
    exact he.trans_eq (by congr 1; ring)
  intro h b k z u y w
  exact (mul_le_mul_of_nonneg_right h (mul_nonneg (jointDensity_pos ..).le
    (jointDensity_pos ..).le)).trans (channel_area _ hb (channel_cuts b k) z u y w)

#print axioms channel_origin_cuts
#print axioms channel_ratio_iff
end
end GapChain.Thermal

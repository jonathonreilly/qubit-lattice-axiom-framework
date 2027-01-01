import Thermal.ChannelSigns

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

open Wilson

theorem channel_extreme_factor (D : Fin V → Prop) [DecidablePred D] (i : Fin V)
    (β : ℝ) :
    let z := channelFlat V 1
    let u := channelFlat V centerMinus
    let F := channelFill (n := fun _ => V) D
    let T := channelFactor β i
    T (F z u) * T (F u z) = (if i ∈ channelCuts D then Real.exp (-12*β*V^3) else 1) *
      (T z * T u) := by
  let z := channelFlat V 1
  let u := channelFlat V centerMinus
  let F := channelFill (n := fun _ => V) D
  let S (v : ChannelSpace V) := (rectHalfWeight _ β zeroFlux (v ((finRotate V).symm i)).2)^2
  have he : S (F z u) * S (F u z) = S z * S u := by
    simp only [S,F,channelFill]
    split
    · exact mul_comm _ _
    rfl
  have hh : halfTrace 1 = 1 := by simpa using align_self 1
  have hm : halfTrace (centerMinus * 1⁻¹) = -1 := by rw [inv_one,halfTrace_centerMinus,hh]
  have ht : halfTrace (1 * centerMinus⁻¹) = -1 := by
    rw [← halfTrace_inv,mul_inv_rev,inv_inv,hm]
  have ha (g : SU2) : channelBond β i (channelFlat V g) = 1 := by
    rw [channel_flat (g := g) (h := g) i rfl rfl,align_self]
    simp
  change S (F z u) * channelBond β i (F z u) * (S (F u z) * channelBond β i (F u z)) =
    _ * (S z * channelBond β i z * (S u * channelBond β i u))
  rw [mul_mul_mul_comm (S (F z u)),he,ha 1,ha centerMinus,
    channel_extreme_bond D i β _ _ hm,channel_extreme_bond D i β _ _ ht]
  split
  · rw [← Real.exp_add,show (-6:ℝ)*β*V^3 + -6*β*V^3 = -12*β*V^3 by ring]
    ring
  ring

theorem channel_tight (D : Fin V → Prop) [DecidablePred D] {c : ℝ}
    (hr : ChannelRatio D β c) :
    c ≤ Real.exp (-12*β*V^3)^(channelCuts D).card := by
  let z := channelFlat V 1
  let u := channelFlat V centerMinus
  have eq (x : ChannelSpace V) : channelFill D x x = x := by funext i; simp [channelFill]
  have hh := hr z u u z
  dsimp only at hh
  rw [eq,eq] at hh
  apply le_of_mul_le_mul_right _ (mul_pos (show 0 < channelWeight β V z from jointDensity_pos ..)
    (show 0 < channelWeight β V u from jointDensity_pos ..))
  refine hh.trans_eq ?_
  have he := Finset.prod_congr (rfl : (Finset.univ : Finset (Fin V)) = Finset.univ)
    (fun (i : Fin V) _ => channel_extreme_factor D i β)
  rw [Finset.prod_mul_distrib,Finset.prod_mul_distrib,
    ← Finset.prod_filter,Finset.prod_const,Finset.prod_mul_distrib] at he
  simp only [Finset.filter_mem_eq_inter,Finset.univ_inter] at he
  exact he

#print axioms channel_extreme_factor
#print axioms channel_tight
end
end GapChain.Thermal

import Thermal.ChannelFaces

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

theorem channel_contact_of_bond (D : Fin V → Prop) [DecidablePred D] (x : ℝ)
    (z u y w : ChannelSpace V) (i : Fin V)
    (h : i ∈ channelCuts D →
      let F := channelFill (n := fun _ => V) D
      let B := channelBond β i
      x * (B (F z w) * B (F u y)) ≤ B (F z y) * B (F u w)) :
    let F := channelFill (n := fun _ => V) D
    let T := channelFactor β i
    (if i ∈ channelCuts D then x else 1) *
      (T (F z w) * T (F u y)) ≤ T (F z y) * T (F u w) := by
  let F := channelFill (n := fun _ => V) D
  let B := channelBond β i
  let S (v : ChannelSpace V) := (rectHalfWeight _ β zeroFlux (v ((finRotate V).symm i)).2)^2
  have he : S (F z w) * S (F u y) = S (F z y) * S (F u w) := by
    simp only [S,F,channelFill]
    split
    · exact mul_comm _ _
    rfl
  dsimp only
  split
  next hi =>
    change x * (S (F z w) * B (F z w) * (S (F u y) * B (F u y))) ≤
      S (F z y) * B (F z y) * (S (F u w) * B (F u w))
    rw [mul_mul_mul_comm (S (F z w)),mul_mul_mul_comm (S (F z y)),he,mul_left_comm x]
    exact mul_le_mul_of_nonneg_left (h hi) (mul_nonneg (sq_nonneg _) (sq_nonneg _))
  next h' =>
    have hi : D i ↔ D ((finRotate V).symm i) := of_not_not fun hn => h' (Finset.mem_filter.mpr ⟨Finset.mem_univ i,hn⟩)
    rw [one_mul]
    by_cases hd : D i
    · simp only [channelFactor,channelBond,channelFill,if_pos hd,if_pos (hi.mp hd)]
      exact (mul_comm _ _).le
    simp only [channelFactor,channelBond,channelFill,if_neg hd,if_neg (mt hi.mpr hd),le_refl]

theorem channel_contact (D : Fin V → Prop) [DecidablePred D] (hb : 0 ≤ β)
    (z u y w : ChannelSpace V) (i : Fin V) :
    let F := channelFill (n := fun _ => V) D
    let T := channelFactor β i
    (if i ∈ channelCuts D then Real.exp (-12*β*V^3) else 1) *
      (T (F z w) * T (F u y)) ≤ T (F z y) * T (F u w) := by
  let F := channelFill (n := fun _ => V) D
  let B := channelBond β i
  have h : Real.exp (-12*β*V^3) * (B (F z w) * B (F u y)) ≤ B (F z y) * B (F u w) := by
    have hq : 0 ≤ B (F u y) := (Real.exp_pos _).le.trans (channel_bond hb _ _).1
    have h₁ : B (F z w) * B (F u y) ≤ 1 :=
      (mul_le_of_le_one_left hq (channel_bond hb _ _).2).trans (channel_bond hb _ _).2
    refine (mul_le_of_le_one_right (Real.exp_pos _).le h₁).trans ?_
    rw [show (-12:ℝ)*β*V^3 = -6*β*V^3 + -6*β*V^3 by ring,Real.exp_add]
    exact mul_le_mul (channel_bond hb _ _).1 (channel_bond hb _ _).1
      (Real.exp_pos _).le ((Real.exp_pos _).le.trans (channel_bond hb _ _).1)
  exact channel_contact_of_bond D _ z u y w i (fun _ => h)

#print axioms channel_contact_of_bond
#print axioms channel_contact
end
end GapChain.Thermal

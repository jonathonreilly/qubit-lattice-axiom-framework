import Thermal.RotateDistance
import Thermal.ChannelColumn

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ} {D : Fin V → Prop} [DecidablePred D]
  {z u : ChannelSpace V} {p : ℕ} {s : Finset (ChannelLinks V)}

def RotateClose (D : Fin V → Prop) [DecidablePred D] (p : ℕ) (z u : ChannelSpace V) :=
  ∀ i ∈ channelCuts D, ∀ e,
    ((2:ℝ)^p)^2 * loss (channelBorder D i z e) (channelBorder D i u e) ≤ 2

theorem rotate_reverse (h : RotateClose D p z u) : RotateClose D p u z := by
  intro i hi e
  rw [loss_swap]
  exact h i hi e

theorem rotate_face (h : RotateClose D p z u) (i : Fin V) (hi : i ∈ channelCuts D)
    (y : ChannelSpace V) (e : ChannelLinks V) :
    channelFace i (channelFill D u y) e ≤ channelFace i (channelFill D z y) e + 6/2^p := by
  let j := (finRotate V).symm i
  have ht := (Finset.mem_filter.mp hi).2
  have hx := rotate_lipschitz (h i hi e)
  by_cases hd : D i
  · have hj : ¬D j := fun hj => ht (iff_of_true hd hj)
    simpa only [channelFace,channelFill,channelBorder,if_pos hd,if_neg hj,loss,j]
      using hx (rectGauge (fun _ => V) ((y i).2,(y i).1) e)
  have hj : D j := of_not_not fun hn => ht (iff_of_false hd hn)
  have hb := hx ((y j).2 e)
  rw [loss_swap,loss_swap ((y j).2 e)] at hb
  simpa only [channelFace,channelFill,channelBorder,if_pos hj,if_neg hd,loss,j] using hb

theorem rotate_bond (hb : 0 ≤ β) (h : RotateClose D p z u) (hs : ChannelAgree D s z u)
    (i : Fin V) (hi : i ∈ channelCuts D) (y : ChannelSpace V) :
    Real.exp (-(6*β*s.card/2^p)) * channelBond β i (channelFill D z y) ≤
      channelBond β i (channelFill D u y) := by
  let F (v : ChannelSpace V) := channelFill D v y
  have hh : ∑ e, channelFace i (F u) e ≤
      ∑ e, (channelFace i (F z) e + if e ∈ s then 6/2^p else 0) := by
    refine Finset.sum_le_sum fun e _ => ?_
    by_cases he : e ∈ s
    · rw [if_pos he]
      exact rotate_face h i hi y e
    rw [if_neg he,add_zero]
    exact (channel_face_agree hs i hi y e he).symm.le
  rw [Finset.sum_add_distrib,← Finset.sum_filter,Finset.sum_const,nsmul_eq_mul] at hh
  simp only [Finset.filter_mem_eq_inter,Finset.univ_inter] at hh
  rw [channel_face_sum,channel_face_sum,← Real.exp_add,Real.exp_le_exp]
  unfold F at hh
  simp only [div_eq_mul_inv] at hh ⊢
  linarith only [mul_le_mul_of_nonneg_left hh hb]

theorem rotate_ratio (hb : 0 ≤ β) (h : RotateClose D p z u) (hs : ChannelAgree D s z u)
    (hk : (channelCuts D).card ≤ 2) :
    ChannelPairRatio D β (Real.exp (-(24*β*s.card/2^p))) z u := by
  let r := 6*β*s.card/2^p
  rw [show 24*β*s.card/2^p = 2*(r+r) by unfold r; ring]
  apply channel_two D (by unfold r; positivity) hk z u
  intro y w i
  apply channel_contact_of_bond
  intro hi
  have ht := mul_le_mul (rotate_bond hb (rotate_reverse h) (s := s)
    (fun j hj e he => (hs j hj e he).symm) i hi y) (rotate_bond hb h hs i hi w)
    (mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le) (Real.exp_pos _).le
  dsimp only
  rw [neg_add,Real.exp_add,mul_comm (channelBond β i (channelFill D z w)),mul_mul_mul_comm]
  exact ht

#print axioms rotate_reverse
#print axioms rotate_face
#print axioms rotate_bond
#print axioms rotate_ratio
end
end GapChain.Thermal

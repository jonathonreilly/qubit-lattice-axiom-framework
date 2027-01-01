import Thermal.ChannelFaces

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

def channelBorder (D : Fin V → Prop) [DecidablePred D] (i : Fin V) (z : ChannelSpace V) :=
  if D i then (z ((finRotate V).symm i)).2 else rectGauge (fun _ => V) ((z i).2,(z i).1)

def ChannelAgree (D : Fin V → Prop) [DecidablePred D] (s : Finset (ChannelLinks V))
    (z u : ChannelSpace V) :=
  ∀ i ∈ channelCuts D, ∀ b, b ∉ s → channelBorder D i z b = channelBorder D i u b

def channelFace (i : Fin V) (z : ChannelSpace V) (b : ChannelLinks V) : ℝ :=
  1 - Wilson.halfTrace (rectGauge (fun _ => V) ((z i).2,(z i).1) b *
    ((z ((finRotate V).symm i)).2 b)⁻¹)

theorem channel_face_sum (β : ℝ) (i : Fin V) (z : ChannelSpace V) :
    channelBond β i z = Real.exp (-β * ∑ b, channelFace i z b) := by
  have hc : closingCut zeroFlux i = zeroFlux := by simp [closingCut]
  unfold channelBond
  rw [hc,rectFlip_zero]
  rfl

variable {D : Fin V → Prop} [DecidablePred D] {s : Finset (ChannelLinks V)} {z u : ChannelSpace V}

theorem channel_face_agree (h : ChannelAgree D s z u) (i : Fin V) (hi : i ∈ channelCuts D)
    (v : ChannelSpace V) (b : ChannelLinks V) (hb : b ∉ s) :
    channelFace i (channelFill D z v) b = channelFace i (channelFill D u v) b := by
  have he := h i hi b hb
  have ht := (Finset.mem_filter.mp hi).2
  by_cases hd : D i
  · have hj : ¬D ((finRotate V).symm i) := fun hj => ht (iff_of_true hd hj)
    simp only [channelBorder,if_pos hd] at he
    simp only [channelFace,channelFill,if_pos hd,if_neg hj,he]
  have hj : D ((finRotate V).symm i) := of_not_not fun hj => ht (iff_of_false hd hj)
  simp only [channelBorder,if_neg hd] at he
  simp only [channelFace,channelFill,if_neg hd,if_pos hj,he]

theorem channel_edge_bond (h : ChannelAgree D s z u) (hb : 0 ≤ β) (i : Fin V)
    (hi : i ∈ channelCuts D) (v : ChannelSpace V) :
    Real.exp (-2*β*s.card) * channelBond β i (channelFill D z v) ≤
      channelBond β i (channelFill D u v) := by
  have ht (x : ChannelSpace V) (e : ChannelLinks V) :
      0 ≤ channelFace i x e ∧ channelFace i x e ≤ 2 := by
    unfold channelFace
    refine ⟨sub_nonneg.mpr (Wilson.halfTrace_le_one _),?_⟩
    refine (le_abs_self _).trans ?_
    rw [← Real.norm_eq_abs,← Complex.norm_real]
    exact wilsonFace_norm _
  classical
  let F (x) := channelFill (n := fun _ => V) D x v
  have hh : ∑ b, channelFace i (F u) b ≤ ∑ b, (channelFace i (F z) b + if b ∈ s then 2 else 0) := by
    refine Finset.sum_le_sum fun b _ => ?_
    by_cases he : b ∈ s
    · rw [if_pos he]
      linarith only [(ht (F u) b).2,(ht (F z) b).1]
    rw [if_neg he,add_zero,channel_face_agree h i hi v b he]
  rw [Finset.sum_add_distrib,← Finset.sum_filter,Finset.sum_const,nsmul_eq_mul] at hh
  simp only [Finset.filter_mem_eq_inter,Finset.univ_inter] at hh
  rw [channel_face_sum,channel_face_sum,← Real.exp_add,Real.exp_le_exp]
  unfold F at hh
  linarith only [mul_le_mul_of_nonneg_left hh hb]

#print axioms channel_face_sum
#print axioms channel_face_agree
#print axioms channel_edge_bond
end
end GapChain.Thermal

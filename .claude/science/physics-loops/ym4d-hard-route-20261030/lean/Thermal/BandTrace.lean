import Thermal.FlipBands

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

theorem band_face_trace (hv : R.Valid) (i : Edge R) (k : Fin 3) (g : SU2)
    (x : Vertex R) (p : SpatialPlane) :
    faceLoss x p (rotateLink i g * 1) - faceLoss x p 1 =
      (1-halfTrace g)/2 * faceCharge i x p ∧
    faceLoss x p (bandSigns i k) - faceLoss x p (rotateLink i g * bandSigns i k) =
      (1-halfTrace g)/2 * faceCharge i x p := by
  have hh : halfTrace 1 = 1 := by simpa using align_self 1
  have hm : halfTrace centerMinus = -1 := by simpa [hh] using halfTrace_centerMinus 1
  have hc : centerMinus * centerMinus = 1 := by
    simpa only [flip_inv] using mul_inv_cancel centerMinus
  have h := p.property.ne
  have h₁ := step_distinct hv x p.val.1
  have h₂ := step_distinct hv x p.val.2
  have h₃ := step_coord_ne hv x p.val.1
  have h₄ := step_coord_ne hv x p.val.2
  have ha' : spatialStep x p.val.2 p.val.1 = x p.val.1 := by simp [spatialStep,h]
  have hb' : spatialStep x p.val.1 p.val.2 = x p.val.2 := by simp [spatialStep,h.symm]
  by_cases ha : (x,p.val.1) = i
  · subst i
    fin_cases k <;> norm_num [faceLoss,loss,rotateLink,bandSigns,edgeBand,
      faceCharge,edgeCharge,h,h.symm,h₁,h₂,h₃,ha',flip_inv,hh,hm,hc,flip_comm,halfTrace_centerMinus,halfTrace_inv] <;>
      norm_num [Fin.ext_iff,flip_inv,hh,hm,hc,flip_comm,halfTrace_centerMinus,halfTrace_inv] <;> ring
  by_cases hb : (spatialStep x p.val.1,p.val.2) = i
  · subst i
    fin_cases k <;> norm_num [faceLoss,loss,rotateLink,bandSigns,edgeBand,
      faceCharge,edgeCharge,h,h.symm,h₁.symm,h₂,h₄,hb',flip_inv,hh,hm,hc,flip_comm,halfTrace_centerMinus,halfTrace_inv] <;>
      norm_num [Fin.ext_iff,flip_inv,hh,hm,hc,flip_comm,halfTrace_centerMinus,halfTrace_inv] <;> ring
  by_cases hd : (spatialStep x p.val.2,p.val.1) = i
  · subst i
    fin_cases k <;> norm_num [faceLoss,loss,rotateLink,bandSigns,edgeBand,
      faceCharge,edgeCharge,h,h.symm,h₁,h₂.symm,h₃,ha',flip_inv,hh,hm,hc,flip_comm,halfTrace_centerMinus,halfTrace_inv] <;>
      norm_num [Fin.ext_iff,flip_inv,hh,hm,hc,flip_comm,halfTrace_centerMinus,halfTrace_inv] <;> ring
  by_cases he : (x,p.val.2) = i
  · subst i
    fin_cases k <;> norm_num [faceLoss,loss,rotateLink,bandSigns,edgeBand,
      faceCharge,edgeCharge,h,h.symm,h₁,h₂,h₄,hb',flip_inv,hh,hm,hc,flip_comm,halfTrace_centerMinus,halfTrace_inv] <;>
      norm_num [Fin.ext_iff,flip_inv,hh,hm,hc,flip_comm,halfTrace_centerMinus,halfTrace_inv] <;> ring
  have heq (w : Slice R) : faceLoss x p (rotateLink i g * w) = faceLoss x p w := by
    unfold faceLoss
    rw [rotate_apply _ _ _ _ ha,rotate_apply _ _ _ _ hb,rotate_apply _ _ _ _ hd,
      rotate_apply _ _ _ _ he]
  rw [heq,heq]
  simp only [faceCharge,edgeCharge,if_neg ha,if_neg hb,if_neg hd,if_neg he,
    add_zero,mul_zero,sub_self,and_self]

theorem band_trace (hv : R.Valid) (i : Edge R) (k : Fin 3) (g : SU2) :
    spatialAction (rotateLink i g * 1) - spatialAction (1 : Slice R) = 4*(1-halfTrace g) ∧
    spatialAction (bandSigns i k) - spatialAction (rotateLink i g * bandSigns i k) =
      4*(1-halfTrace g) := by
  have he (v : Slice R) : spatialAction v = ∑ x, ∑ p, faceLoss x p v := rfl
  rw [show 4*(1-halfTrace g) = (1-halfTrace g)/2 * 8 by ring,← spatial_charge i]
  simp only [he,← Finset.sum_sub_distrib,Finset.mul_sum]
  exact ⟨Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ =>
    (band_face_trace hv i k g x p).1, Finset.sum_congr rfl fun x _ =>
    Finset.sum_congr rfl fun p _ => (band_face_trace hv i k g x p).2⟩

theorem band_flip (hv : R.Valid) (i : Edge R) (k : Fin 3) (x : Vertex R) (p : SpatialPlane) :
    faceLoss x p (turn i (dark R) 1) - faceLoss x p 1 +
    (faceLoss x p (bandSigns i k) - faceLoss x p (turn i (dark R) (bandSigns i k))) =
      2 * faceCharge i x p := by
  have hh : halfTrace 1 = 1 := by simpa using align_self 1
  have hm : halfTrace centerMinus = -1 := by simpa [hh] using halfTrace_centerMinus 1
  have he (w : Slice R) : turn i (dark R) w = rotateLink i centerMinus * w := by
    funext j
    by_cases hj : j = i <;> simp [turn,rotateLink,dark,hj,flip_inv]
  rw [he,he]
  obtain ⟨ha,hb⟩ := band_face_trace hv i k centerMinus x p
  rw [ha,hb,hm]
  ring

theorem band_action (hv : R.Valid) (i : Edge R) (k : Fin 3) :
    spatialAction (turn i (dark R) 1) - spatialAction (1 : Slice R) +
    (spatialAction (bandSigns i k) - spatialAction (turn i (dark R) (bandSigns i k))) = 16 := by
  have he (v : Slice R) : spatialAction v = ∑ x, ∑ p, faceLoss x p v := rfl
  rw [show (16:ℝ) = 2*8 by norm_num,← spatial_charge i]
  simp only [he,← Finset.sum_sub_distrib,← Finset.sum_add_distrib,Finset.mul_sum]
  exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => band_flip hv i k x p

#print axioms band_face_trace
#print axioms band_trace
#print axioms band_flip
#print axioms band_action
end
end GapChain.Thermal

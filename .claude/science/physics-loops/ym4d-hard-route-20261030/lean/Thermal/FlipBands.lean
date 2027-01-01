import Thermal.FlatFlip

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

/-- One parallel link, one transverse link at each end of the given link. -/
def edgeBand (i j : Edge R) : Fin 3 :=
  if j.2 = i.2 then 0 else if j.1 i.2 = i.1 i.2 then 1 else 2

def bandSigns (i : Edge R) (k : Fin 3) : Slice R := fun j =>
  if j = i then 1 else if edgeBand i j = k then centerMinus else 1

theorem step_coord_ne (hv : R.Valid) (x : Vertex R) (i : Fin 3) :
    spatialStep x i i ≠ x i := by
  intro h
  apply step_distinct hv x i
  funext j
  by_cases he : j = i
  · subst j; exact h
  simp [spatialStep,he]

theorem band_flip (hv : R.Valid) (i : Edge R) (k : Fin 3) (x : Vertex R) (p : SpatialPlane) :
    faceLoss x p (turn i (dark R) 1) - faceLoss x p 1 +
    (faceLoss x p (bandSigns i k) - faceLoss x p (turn i (dark R) (bandSigns i k))) =
      2 * faceCharge i x p := by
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
    fin_cases k <;> norm_num [faceLoss,turn,dark,rotateLink,bandSigns,edgeBand,
      faceCharge,edgeCharge,h,h.symm,h₁,h₂,h₃,ha',flip_inv,hh,hm,hc] <;>
      norm_num [Fin.ext_iff,flip_inv,hh,hm,hc]
  by_cases hb : (spatialStep x p.val.1,p.val.2) = i
  · subst i
    fin_cases k <;> norm_num [faceLoss,turn,dark,rotateLink,bandSigns,edgeBand,
      faceCharge,edgeCharge,h,h.symm,h₁.symm,h₂,h₄,hb',flip_inv,hh,hm,hc] <;>
      norm_num [Fin.ext_iff,flip_inv,hh,hm,hc]
  by_cases hd : (spatialStep x p.val.2,p.val.1) = i
  · subst i
    fin_cases k <;> norm_num [faceLoss,turn,dark,rotateLink,bandSigns,edgeBand,
      faceCharge,edgeCharge,h,h.symm,h₁,h₂.symm,h₃,ha',flip_inv,hh,hm,hc] <;>
      norm_num [Fin.ext_iff,flip_inv,hh,hm,hc]
  by_cases he : (x,p.val.2) = i
  · subst i
    fin_cases k <;> norm_num [faceLoss,turn,dark,rotateLink,bandSigns,edgeBand,
      faceCharge,edgeCharge,h,h.symm,h₁,h₂,h₄,hb',flip_inv,hh,hm,hc] <;>
      norm_num [Fin.ext_iff,flip_inv,hh,hm,hc]
  have hf : faceCharge i x p = 0 := by
    simp only [faceCharge,edgeCharge,if_neg ha,if_neg hb,if_neg hd,if_neg he,add_zero]
  rw [outside_face i x p hf,outside_face i x p hf,hf]
  ring

theorem band_action (hv : R.Valid) (i : Edge R) (k : Fin 3) :
    spatialAction (turn i (dark R) 1) - spatialAction (1 : Slice R) +
    (spatialAction (bandSigns i k) - spatialAction (turn i (dark R) (bandSigns i k))) = 16 := by
  have he (v : Slice R) : spatialAction v = ∑ x, ∑ p, faceLoss x p v := rfl
  rw [show (16:ℝ) = 2*8 by norm_num,← spatial_charge i]
  simp only [he,← Finset.sum_sub_distrib,← Finset.sum_add_distrib,Finset.mul_sum]
  exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => band_flip hv i k x p

#print axioms step_coord_ne
#print axioms band_flip
#print axioms band_action
end
end GapChain.Thermal

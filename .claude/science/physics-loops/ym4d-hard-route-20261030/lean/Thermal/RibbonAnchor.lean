import Thermal.RibbonSeam

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {U V : Config N} {E : Finset (Site N)}

def anchored (E : Finset (Site N)) := ∀ x ∈ E, step x 2 ∉ E

def anchorSet (E : Finset (Site N)) : Plaquettes N := E.image (fun x => (x,ribbonSide))

def endpointCost (U V : Config N) (x : Site N) := loss (U (x,1)) (V (x,1))

theorem endpoint_nonneg (U V : Config N) (x : Site N) : 0 ≤ endpointCost U V x :=
  sub_nonneg.mpr (halfTrace_le_one _)

theorem ribbon_delta_bound (hm : mates U V) (x : Site N) :
    ribbonDelta U V x ≤ endpointCost U V x + endpointCost U V (step x 0) := by
  let a := U (x,1) * U (step x 1,0)
  let b := U (x,0) * U (step x 0,1)
  let c := V (x,1) * V (step x 1,0)
  let d := V (x,0) * V (step x 0,1)
  have hac : loss a c = endpointCost U V x := by
    simp [loss,a,c,endpointCost,hm (step x 1) 0 (by decide),mul_assoc]
  have hbd : loss b d = endpointCost U V (step x 0) := by
    unfold b d
    rw [hm x 0 (by decide),loss,mul_inv_rev,← mul_assoc,mul_assoc (V (x,0)),halfTrace_conjugate]
    rfl
  exact (cross_loss a b c d).trans_eq (congrArg₂ (· + ·) hac hbd)

theorem ribbon_side_loss (U : Config N) (x : Site N) :
    ribbonFace U x ribbonSide = loss (U (x,1) * U (step x 1,2)) (U (x,2) * U (step x 2,1)) := by
  simp [ribbonFace,ribbonSide,transport,loss,mul_assoc]

theorem endpoint_charge (hm : mates U V) (x : Site N) (ha : U (step x 2,1) = V (step x 2,1)) :
    endpointCost U V x ≤ 2*(ribbonFace U x ribbonSide + ribbonFace V x ribbonSide) := by
  rw [ribbon_side_loss,ribbon_side_loss,ha,hm x 2 (by decide),hm (step x 1) 2 (by decide)]
  simpa only [mul_one,endpointCost] using
    ribbon_anchor (U (x,1)) (V (x,1)) (V (step x 1,2)) (V (x,2) * V (step x 2,1)) 1

theorem anchor_sum (E : Finset (Site N)) (U : Config N) :
    totalLoss (anchorSet E) U = ∑ x ∈ E, ribbonFace U x ribbonSide := by
  unfold totalLoss anchorSet
  rw [Finset.sum_image (by intro a _ b _ h; exact congrArg Prod.fst h)]
  rfl

theorem endpoint_sum (ha : anchored E) (U Y Z : Config N) :
    let V := refit E U Y
    let W := refit E U Z
    ∑ x, endpointCost V W x ≤ 2*(totalLoss (anchorSet E) V + totalLoss (anchorSet E) W) := by
  dsimp only
  rw [anchor_sum,anchor_sum,← Finset.sum_add_distrib,Finset.mul_sum]
  rw [← Finset.sum_subset (Finset.subset_univ E) (f := endpointCost (refit E U Y) (refit E U Z))
    (by intro x _ hx; simp [endpointCost,refit,hx,loss,show halfTrace 1 = 1 by simpa using align_self 1])]
  exact Finset.sum_le_sum fun x hx =>
    endpoint_charge (refit_mates E U Y Z) x (by simp [refit,ha x hx])

#print axioms endpoint_nonneg
#print axioms ribbon_delta_bound
#print axioms ribbon_side_loss
#print axioms endpoint_charge
#print axioms anchor_sum
#print axioms endpoint_sum
end
end GapChain.Thermal

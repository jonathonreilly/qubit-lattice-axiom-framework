import Thermal.RotateBill

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ}

def rotateShift (i : spatialAxis) : Equiv.Perm (RectSite (fun _ => V)) where
  toFun x := rectStep x i
  invFun x j := if j = i then (finRotate V).symm (x j) else x j
  left_inv x := by
    funext j; by_cases h : j = i <;> simp only [rectStep,h,↓reduceIte,Equiv.symm_apply_apply]
  right_inv x := by
    funext j; by_cases h : j = i <;> simp only [rectStep,h,↓reduceIte,Equiv.apply_symm_apply]

theorem rotate_line {f : ChannelLinks V → ℝ} (hf : ∀ e, 0 ≤ f e)
    (i j : spatialAxis) :
    (∑ x, f (x,j)) ≤ ∑ e, f e ∧
    (∑ x, f (rectStep x i,j)) ≤ ∑ e, f e := by
  have hh : (∑ x, f (x,j)) ≤ ∑ e, f e := by
    rw [Fintype.sum_prod_type]
    exact Finset.sum_le_sum fun x _ =>
      Finset.single_le_sum (f := fun k => f (x,k)) (fun k _ => hf _) (Finset.mem_univ j)
  exact ⟨hh,(Equiv.sum_comp (rotateShift i) (fun x => f (x,j))).le.trans hh⟩

theorem rotate_spatial {f : ChannelLinks V → ℝ} (hf : ∀ e, 0 ≤ f e)
    {u v : RectSlice (fun _ => V)} (h : ∀ e, RotateBill (u e) (v e) (f e)) :
    rectSpatialAction zeroFlux v ≤ rectSpatialAction zeroFlux u + 12 * ∑ e, f e := by
  have ht (p : RectSpatialPlane) :
      (∑ x, rectFaceTerm zeroFlux v v (fun _ => 1) x p.val) ≤
      (∑ x, rectFaceTerm zeroFlux u u (fun _ => 1) x p.val) + 4 * ∑ e, f e := by
    let i := firstSpatial p.val
    let j : spatialAxis := ⟨p.val.val.2,p.property⟩
    let R (x : RectSite (fun _ => V)) :=
      f (x,i) + f (rectStep x i,j) + f (rectStep x j,i) + f (x,j)
    have hr : ∑ x, R x ≤ 4 * ∑ e, f e := by
      simp only [R,Finset.sum_add_distrib]
      linarith only [(rotate_line hf i j).1,(rotate_line hf i j).2,
        (rotate_line hf j i).1,(rotate_line hf j i).2]
    refine le_trans ?_ (add_le_add_right hr _)
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_le_sum fun x _ => ?_
    simp only [rectFaceTerm,dif_neg p.property]
    exact rotate_bill_sign (rotate_bill_mul (rotate_bill_mul
      (rotate_bill_mul (h (x,i)) (h (rectStep x i,j)))
      (rotate_bill_inv (h (rectStep x j,i)))) (rotate_bill_inv (h (x,j)))) _
  have hh := Finset.sum_le_sum (s := Finset.univ) fun p _ => ht p
  rw [Finset.sum_add_distrib,Finset.sum_const,Finset.card_univ,
    show Fintype.card RectSpatialPlane = 3 from by decide,nsmul_eq_mul] at hh
  unfold rectSpatialAction
  rw [Finset.sum_comm,Finset.sum_comm (f := fun x p =>
    rectFaceTerm zeroFlux u u (fun _ => 1) x (p : RectSpatialPlane).val)]
  push_cast at hh
  linarith only [hh]

#print axioms rotate_line
#print axioms rotate_spatial
end
end GapChain.Thermal

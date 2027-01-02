import Thermal.RotateSpatial

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p : ℕ} {z : ChannelSpace V} {x : RotateIndex V → SU2}
    {β : ℝ}

def rotateLayer (p : ℕ) (x : RotateIndex V → SU2) (i : Fin V) :=
  ∑ e : ChannelLinks V, rotateFee p (x (i,e))

theorem rotate_fee_nn (p : ℕ) (x : SU2) : 0 ≤ rotateFee p x := by
  unfold rotateFee
  split <;> positivity

theorem rotate_temporal (hx : ∀ i, rotateSmall p (x i)) (i : Fin V) :
    (∑ e, channelFace i (rotateField z x) e) ≤
    (∑ e, channelFace i z e) + (rotateLayer p x i + rotateLayer p x ((finRotate V).symm i)) := by
  unfold rotateLayer
  rw [← Finset.sum_add_distrib,← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun e _ => ?_
  let j := (finRotate V).symm i
  have hg := rotate_bill_mul (rotate_bill_mul (rotate_free ((z i).1 e.1))
    (rotate_bill (hx (i,e)) ((z i).2 e))) (rotate_free (((z i).1 (rectStep e.1 e.2))⁻¹))
  have h := rotate_bill_mul hg (rotate_bill_inv (rotate_bill (hx (j,e)) ((z j).2 e))) 1
  simp only [loss,inv_one,mul_one,zero_add,add_zero] at h
  exact h

theorem rotate_layer (hb : 0 ≤ β) (hx : ∀ i, rotateSmall p (x i)) (i : Fin V) :
    channelFactor β i z ≤
      Real.exp (β * (rotateLayer p x i + 13*rotateLayer p x ((finRotate V).symm i))) *
        channelFactor β i (rotateField z x) := by
  let j := (finRotate V).symm i
  have hs : rectSpatialAction zeroFlux (rotateField z x j).2 ≤
      rectSpatialAction zeroFlux (z j).2 + 12*rotateLayer p x j :=
    rotate_spatial (fun _ => rotate_fee_nn ..) (fun e => rotate_bill (hx (j,e)) _)
  have ht := rotate_temporal (z := z) hx i
  simp only [channelFactor,rectHalfWeight,ContinuousMap.coe_mk,channel_face_sum,sq,
    ← Real.exp_add,Real.exp_le_exp]
  unfold j at hs
  linarith only [mul_le_mul_of_nonneg_left hs hb,mul_le_mul_of_nonneg_left ht hb]

theorem rotate_total {d : ℕ} (hx : RotateNear p d x) :
    ∑ i, rotateLayer p x i ≤ d*(6/2^p) := by
  obtain ⟨s,hs,hh,_⟩ := rotate_near_support hx
  have ht : ∑ i, rotateFee p (x i) ≤ ∑ i, if i ∈ s then (6:ℝ)/2^p else 0 := by
    refine Finset.sum_le_sum fun i _ => ?_
    by_cases hi : i ∈ s
    · rw [if_pos hi,rotateFee]
      split <;> first | exact le_rfl | positivity
    simp [rotateFee,hh i hi,hi]
  rw [← Finset.sum_filter,Finset.sum_const,nsmul_eq_mul] at ht
  simp only [Finset.filter_mem_eq_inter,Finset.univ_inter] at ht
  rw [Fintype.sum_prod_type] at ht
  exact ht.trans (mul_le_mul_of_nonneg_right (by exact_mod_cast hs) (by positivity))

#print axioms rotate_fee_nn
#print axioms rotate_temporal
#print axioms rotate_layer
#print axioms rotate_total
end
end GapChain.Thermal

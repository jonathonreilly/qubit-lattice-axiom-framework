import Thermal.TurnFace

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

theorem turn_spatial (hv : R.Valid) {S : Finset (Edge R)} {d : Fin 3}
    (hs : straight S d) (g : SU2) (x : Slice R) :
    spatialAction (turnLine S g * x) + spatialAction (turnLine S g⁻¹ * x) ≤
      2 * spatialAction x + 8 * S.card * (1 - halfTrace g) := by
  have hc : ∑ z, ∑ p, ∑ e ∈ S, faceCharge e z p = 8 * (S.card:ℝ) := by
    simp_rw [Finset.sum_comm (s := (Finset.univ : Finset SpatialPlane)) (t := S)]
    rw [Finset.sum_comm]
    simp [spatial_charge,mul_comm]
  rw [← hc,mul_comm _ (1-halfTrace g)]
  simp only [spatialAction,Finset.mul_sum,← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun z _ => Finset.sum_le_sum fun p _ => ?_
  simpa only [loss,mul_inv_rev,mul_assoc,Finset.mul_sum] using turn_face hv hs g x z p

theorem turn_time (S : Finset (Edge R)) (g : SU2) (x y : Slice R) :
    temporalAction (turnLine S g * x,y) + temporalAction (turnLine S g⁻¹ * x,y) ≤
      2 * temporalAction (x,y) + 2 * S.card * (1 - halfTrace g) := by
  have hc : ∑ e, lineMark S e = (S.card : ℝ) := by
    simp [lineMark]
  rw [← hc,mul_right_comm (2:ℝ) _ (1-halfTrace g)]
  simp only [temporalAction,Finset.mul_sum,← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun e _ => ?_
  by_cases he : e ∈ S
  · have ht := loss_turn (x e) (y e) g
    rw [loss_swap _ (y e),loss_swap (g⁻¹ * x e),loss_swap (x e)] at ht
    simpa [loss,turnLine,lineMark,he] using ht
  simp [turnLine,lineMark,he,two_mul]

#print axioms turn_spatial
#print axioms turn_time
end
end GapChain.Thermal

import Thermal.Alternating

/-! The eight spatial centre shifts preserve the one-step Wilson
kernel under simultaneous translation of both endpoints. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

abbrev Bits := Fin 3 → Bool

def seam (R : Box) (b : Bits) : Slice R := fun e =>
  if b e.2 = true ∧ (e.1 e.2).val = 0 then centerMinus else 1

variable {R : Box}

theorem seam_comm (b : Bits) (e : Edge R) (a : SU2) :
    a * seam R b e = seam R b e * a := by
  unfold seam
  split
  · exact flip_comm _
  · simp

theorem seam_step (b : Bits) (x : Vertex R) {i j : Fin 3} (h : j ≠ i) :
    seam R b (spatialStep x i,j) = seam R b (x,j) := by
  simp [seam,spatialStep,h]

theorem seam_action (b : Bits) (u : Slice R) : spatialAction (seam R b * u) = spatialAction u := by
  unfold spatialAction
  refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => ?_
  have hp : p.val.1 ≠ p.val.2 := p.property.ne
  simp only [Pi.mul_apply,seam_step _ _ hp,seam_step _ _ hp.symm,mul_inv_rev]
  have ht (s t a b' c d : SU2) (hs : ∀ y, y*s = s*y) (hu : ∀ y, y*t = t*y) :
      s*a*(t*b')*(c⁻¹*s⁻¹)*(d⁻¹*t⁻¹) = a*b'*c⁻¹*d⁻¹ := by
    rw [← mul_assoc (s*a), ← mul_assoc _ c⁻¹, ← mul_assoc _ d⁻¹,
      mul_assoc s a t, mul_assoc s _ b', mul_assoc s _ c⁻¹,
      ← hs (a*t*b'*c⁻¹),mul_inv_cancel_right,hu a,mul_assoc t,mul_assoc t,mul_assoc t,
      ← hu (a*b'*c⁻¹*d⁻¹),mul_inv_cancel_right]
  rw [ht _ _ _ _ _ _ (seam_comm b _) (seam_comm b _)]

theorem seam_temporal (b : Bits) (u v : Slice R) (g : Gauges R) :
    temporalAction (seam R b * u,gaugeAction R (seam R b * v,g)) =
      temporalAction (u,gaugeAction R (v,g)) := by
  unfold temporalAction
  refine Finset.sum_congr rfl fun e _ => ?_
  simp only [gaugeAction,ContinuousMap.coe_mk,Pi.mul_apply,mul_inv_rev]
  rw [← mul_assoc (g e.1),seam_comm,mul_assoc (seam R b e),mul_assoc (seam R b e),
    ← mul_assoc _ _ (seam R b e)⁻¹,mul_assoc (seam R b e),← seam_comm,mul_inv_cancel_right]

theorem seam_kernel (β : ℝ) (b : Bits) (u v : Slice R) :
    transferKernel β R (seam R b * u,seam R b * v) = transferKernel β R (u,v) := by
  change Real.exp (-β * spatialAction (seam R b * u) / 2) *
    Real.exp (-β * spatialAction (seam R b * v) / 2) *
    (∫ g, Real.exp (-β * temporalAction (seam R b * u,gaugeAction R (seam R b * v,g)))
      ∂gaugeHaar R) = _
  simp_rw [seam_action,seam_temporal]
  rfl

#print axioms seam_comm
#print axioms seam_step
#print axioms seam_action
#print axioms seam_temporal
#print axioms seam_kernel
end
end GapChain.Thermal

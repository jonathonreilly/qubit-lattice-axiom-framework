import Thermal.CylinderFlip
import Thermal.Travel

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box} {β : ℝ}

theorem entry_tilt (x y v : ℝ) :
    2*(x*y-x*v) ≤ x*x + y*y + v*v - 2*(v*y) := by
  linarith only [sq_nonneg (x-y+v)]

theorem trace_tilt (x y v : SU2) :
    halfTrace (y*x⁻¹) - halfTrace (v*x⁻¹) ≤ 1/2 + loss y v := by
  have ha := align_self x
  have hb := align_self y
  have hc := align_self v
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    Finset.sum_le_sum (s := Finset.univ) (fun j _ =>
      add_le_add (entry_tilt (x.val i j).re (y.val i j).re (v.val i j).re)
        (entry_tilt (x.val i j).im (y.val i j).im (v.val i j).im)))
  simp only [loss,halfTrace_mul_inv_entries,Fin.sum_univ_two] at *
  linarith only [ha,hb,hc,h]

theorem temporal_tilt (e : Edge R) {y v : Slice R}
    (h : ∀ f, f ≠ e → v f = y f) (x : Slice R) (g : Gauges R) :
    temporalAction (x,gaugeAction R (v,g)) ≤
      temporalAction (x,gaugeAction R (y,g)) + (1/2 + loss (y e) (v e)) := by
  let a := gaugeAction R
  have hl : loss (a (y,g) e) (a (v,g) e) = loss (y e) (v e) := by
    change 1 - halfTrace (g e.1 * y e * (g (spatialStep e.1 e.2))⁻¹ *
      (g e.1 * v e * (g (spatialStep e.1 e.2))⁻¹)⁻¹) = _
    rw [show g e.1 * y e * (g (spatialStep e.1 e.2))⁻¹ *
      (g e.1 * v e * (g (spatialStep e.1 e.2))⁻¹)⁻¹ =
        g e.1 * (y e * (v e)⁻¹) * (g e.1)⁻¹ by group,halfTrace_conjugate]
    rfl
  rw [← sub_le_iff_le_add',temporalAction,temporalAction,← Finset.sum_sub_distrib]
  rw [Finset.sum_eq_single_of_mem e (Finset.mem_univ _) (fun j _ hj => by
    simp only [gaugeAction,ContinuousMap.coe_mk,h j hj,sub_self])]
  rw [← hl]
  linarith only [trace_tilt (x e) (gaugeAction R (y,g) e) (gaugeAction R (v,g) e)]

#print axioms entry_tilt
#print axioms trace_tilt
#print axioms temporal_tilt
end
end GapChain.Thermal

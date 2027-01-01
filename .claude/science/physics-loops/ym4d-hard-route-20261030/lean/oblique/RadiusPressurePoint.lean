import RadiusPressureSpin

/-! Control the scalar defect using the transverse squares and a single central reflection. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

theorem tangent_norm (t : SU) : ∑ i : Fin 3, (coord t i.succ)^2 = 1 - (τ t)^2 := by
  have h := Response.norm t
  rw [Fin.sum_univ_succ] at h
  have k : coord t 0 = τ t := (reTrace t).symm
  rw [k] at h
  linarith

theorem negative_part (bp : 0 ≤ β) (t : SU) :
    β * ((τ t)^2 - τ t) * oneWeight β t ≤ oneWeight β (Seam.center*t) := by
  have a := abs_le.mp (scalar_bound t)
  change -1 ≤ τ t ∧ τ t ≤ 1 at a
  have p : 0 < oneWeight β t := Real.exp_pos _
  rcases le_total 0 (τ t) with h|h
  · exact le_trans (mul_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos bp (by nlinarith)) p.le) (Real.exp_pos _).le
  have w : β * ((τ t)^2 - τ t) ≤ Real.exp (-(2*β)*τ t) := by
    refine le_trans ?_ (Real.add_one_le_exp _)
    have e : (τ t)^2 ≤ -τ t := by nlinarith
    linarith only [mul_le_mul_of_nonneg_left e bp]
  refine (mul_le_mul_of_nonneg_right w p.le).trans_eq ?_
  change Real.exp _ * Real.exp (-β*(1-τ t)) = Real.exp (-β*(1-τ (Seam.center*t)))
  rw [← Real.exp_add,Seam.center_trace]
  congr 1
  ring

def twin (d : Response.Step) (i : Fin 3) (t : G.Carrier) :=
  oneWeight β ((show G.Carrier from spin d i true) * t) +
    oneWeight β ((show G.Carrier from spin d i false) * t)

theorem pressure_point (bp : 0 ≤ β) (d : Response.Step) (a : β*(1-d.x) = 1/2)
    (b : β ≤ 2*β^2*d.y^2) (t : G.Carrier) :
    β * defect t * oneWeight β t ≤
      16 * (∑ i, twin β d i t) + oneWeight β (Seam.minus*t) := by
  have h : (∑ i : Fin 3, β * coord t i.succ ^ 2 * oneWeight β t) ≤
      ∑ i : Fin 3, 16 * twin β d i t :=
    sum_le_sum (fun i _ => two_spins β d a b t i)
  rw [← sum_mul,← mul_sum,tangent_norm t,← mul_sum] at h
  have k : β * ((τ t)^2 - τ t) * oneWeight β t ≤ oneWeight β (Seam.minus*t) :=
    negative_part β bp t
  change β * (1 - τ t) * oneWeight β t ≤ _
  linarith only [h,k]


#print axioms tangent_norm
#print axioms negative_part
#print axioms pressure_point
end Line
end ObliqueWilson.Time.Staple.Radius

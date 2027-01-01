import ArmProduct

/-! Use the explicit telescoping trial on f itself. Its Wilson
second moment conditional on D is the square of the desired
prediction times the product of opposite Haar densities. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Raw
open ObliqueWilson.Local
variable (D : Region N)

theorem terminal (f : Obs G N) (U : Field G N) :
    stage β D univ f U = D.avg (mass β N * f) U / weight β U := by
  let A := keep D univ
  let g := mass β N * f
  have v : A.sub D := by intro x h; simpa [A,kept_at] using h
  have e : A.avg g = D.avg g := by
    rw [← A.tower D v g,haar_fixed A _ (D.reads_mono A (retains D _) (D.reads_avg g))]
  exact congrArg (fun h : Obs G N => h U / weight β U) e

theorem square (f : Obs G N) :
    let h := stage β D univ f
    let a := D.avg (mass β N * f)
    mass β N * (h*h) = mass (-β) N * (a*a) := by
  ext U
  simp only [ContinuousMap.mul_apply,terminal]
  change weight β U * (_ * _) = weight (-β) U * _
  have e : weight (-β) U = (weight β U)⁻¹ := by
    rw [weight,weight,neg_neg,neg_mul,Real.exp_neg,inv_inv]
  rw [e]
  have a : 0 < weight β U := Real.exp_pos _
  field_simp

theorem cost_identity (f : Obs G N) (U : Field G N) :
    let h := stage β D univ f
    D.given ct β (h*h) U =
      D.density ct β U * D.density ct (-β) U * (D.given ct β f U)^2 := by
  let a := D.avg (mass β N * f)
  let h := stage β D univ f
  change D.avg (mass β N * (h*h)) U / D.density ct β U =
    D.density ct β U * D.density ct (-β) U * (a U / D.density ct β U)^2
  have k : D.reads (a*a) := by
    intro V T
    have e : a (D.join V T) = a V := D.reads_avg _ V T
    exact congrArg (fun t => t*t) e
  rw [show mass β N * (h*h) = mass (-β) N * (a*a) from square β D f,
    D.extract _ _ k]
  change D.density ct (-β) U * (a U * a U) / D.density ct β U = _
  have p := D.pos ct β U
  field_simp

#print axioms terminal
#print axioms square
#print axioms cost_identity
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward

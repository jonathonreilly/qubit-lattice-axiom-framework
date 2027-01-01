import RadiusPatchKernel

/-! The central element of SU(2) reverses the sign of the bottom plaquette under each of three link rotations. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Tube Spatial.Spin
def center : SU := axes 0 false

theorem center_trace (t : SU) : τ (center*t) = -τ t :=
  (evaluate t 0 false).trans (congrArg Neg.neg (reTrace t).symm)

theorem center_middle (a t b : SU) : τ (a * (center*t) * b) = -τ (a*t*b) := by
  rw [mul_assoc a,Response.cyc a,mul_assoc center,mul_assoc center,center_trace,
    mul_assoc a,Response.cyc a,mul_assoc t]

theorem center_inverse (a t b : SU) : τ (a * (center*t)⁻¹ * b) = -τ (a*t⁻¹*b) := by
  rw [← trace_inv,← trace_inv (a*t⁻¹*b),_root_.mul_inv_rev,_root_.mul_inv_rev,inv_inv,
    _root_.mul_inv_rev (a*t⁻¹),_root_.mul_inv_rev,inv_inv,← mul_assoc b⁻¹ (center*t),← mul_assoc b⁻¹ t]
  exact center_middle b⁻¹ t a⁻¹

variable (U : Field G N) (hn : 4 ≤ N)
omit [NeZero N]
include hn

theorem bottom_rotated (i j k : G.Carrier) :
    loopTrace (twist U i j k 1 1) =
      τ (i * U 0 0 * (j * U (axisAt N 0) 1) *
        (k * U (axisAt N 1) 0)⁻¹ * (U 0 1)⁻¹) := by
  obtain ⟨a,b,c,d⟩ := bottom U i j k 1 1 hn
  simp only [loopTrace,plaquette,Shear.edge,offset,↓reduceIte,a,b,c,d,one_mul]

omit hn in
theorem idle : twist U 1 1 1 1 1 = U := by
  funext y j
  simp [Tube.twist,turns]

theorem stable_source (i j k : G.Carrier) : source (twist U i j k 1 1) = source U := by
  have e := oriented U 1 1 1 1 1 hn
  rw [idle U] at e
  exact (oriented U i j k 1 1 hn).trans e.symm

def minus : G.Carrier := center

theorem bottom_sign :
    loopTrace (twist U minus 1 1 1 1) = -loopTrace U ∧
    loopTrace (twist U 1 minus 1 1 1) = -loopTrace U ∧
    loopTrace (twist U 1 1 minus 1 1) = -loopTrace U := by
  have h := bottom_rotated U hn 1 1 1
  rw [idle U] at h
  rw [bottom_rotated U hn,bottom_rotated U hn,bottom_rotated U hn,h]
  simp only [one_mul]
  let a := U 0 0
  let b := U (axisAt N 0) 1
  let c := U (axisAt N 1) 0
  let d := (U 0 1)⁻¹
  refine ⟨?_,?_,center_inverse (a*b) c d⟩
  · simp only [mul_assoc]
    exact center_trace (a * (b * (c⁻¹ * d)))
  rw [mul_assoc (_ * (minus*_)),mul_assoc (U 0 0 * U _ _)]
  exact center_middle a b (c⁻¹*d)


#print axioms center_trace
#print axioms center_middle
#print axioms center_inverse
#print axioms stable_source
#print axioms bottom_sign
end Seam
end ObliqueWilson.Time.Staple.Radius

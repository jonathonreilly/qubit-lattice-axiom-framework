import RadiusNoiseRows

/-! A signed pair of small rotations recovers the exact tangent component of any transported trace. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

variable (d : Step) (i : Fin 3) (a b x : SU)

def spun (s : Bool) := a * Response.spin d i s * b

theorem trace_diff :
    τ (spun d i a b true) - τ (spun d i a b false) = 2*d.y * τ (frame a b i.succ) := by
  have k (z : SU) : τ (a*z*b) = τ (z*(b*a)) := by
    rw [mul_assoc,Response.cyc,mul_assoc]
  simp only [spun,frame,k,Response.linear,τ,G,Overlap.Two.evaluate,↓reduceIte,
    Bool.false_eq_true]
  ring

theorem contract_diff :
    contraction (spun d i a b true) x - contraction (spun d i a b false) x =
      2*d.y * contraction (frame a b i.succ) x := by
  have k (z : SU) : τ ((a*z*b)⁻¹*x) = τ (a*z*(b*x⁻¹)) := by
    rw [← trace_inv (_⁻¹*x),_root_.mul_inv_rev,inv_inv,Response.cyc,mul_assoc (a*z)]
  have e : τ ((spun d i a b true)⁻¹*x) - τ ((spun d i a b false)⁻¹*x) =
      2*d.y * τ ((frame a b i.succ)⁻¹*x) := by
    simp only [spun,frame,k]
    exact trace_diff d i a (b*x⁻¹)
  unfold Tangent.contraction
  linear_combination e - τ x * trace_diff d i a b

theorem contract_second :
    contraction x (spun d i a b true) - contraction x (spun d i a b false) =
      2*d.y * contraction x (frame a b i.succ) := by
  simp only [flip x]
  exact contract_diff d i a b x

#print axioms trace_diff
#print axioms contract_diff
#print axioms contract_second
end Noise
end ObliqueWilson.Time.Staple.Radius

import RadiusSpinRules

/-! The trace-free contraction selects the nonscalar part of the signal. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

theorem avg_inner (a b x : SU) :
    spinAvg (fun t => τ ((a*t*b)⁻¹*x)) = 0 := by
  have e (t : SU) : τ ((a*t*b)⁻¹*x) = τ (a*t*(b*x⁻¹)) := by
    rw [← trace_inv (_⁻¹*x),_root_.mul_inv_rev,inv_inv,Response.cyc,mul_assoc (a*t)]
  simp_rw [e]
  exact zero_trace _ _

theorem avg_project (a b x y : SU) :
    spinAvg (fun t => contraction (a*t*b) x * τ ((a*t*b)⁻¹*y)) = contraction x y / 4 := by
  have e (z : SU) : τ z = τ (z⁻¹*1) := by rw [mul_one,trace_inv]
  have s (z : SU) : contraction z x * τ (z⁻¹*y) =
      τ (z⁻¹*x) * τ (z⁻¹*y) - τ (z⁻¹*1) * τ (z⁻¹*y) * τ x := by
    rw [Tangent.contraction,← e]
    ring
  simp_rw [s]
  rw [avg_minus,avg_scale,reproduces,reproduces,inv_one,one_mul,Tangent.contraction]
  ring

theorem avg_self (a b : SU) :
    spinAvg (fun t => contraction (a*t*b) (a*t*b)) = 3/4 := by
  have u : τ 1 = 1 := by simp [τ,G,reTrace]
  have e (z : SU) : contraction z z = 1 - τ (z⁻¹*1) * τ (z⁻¹*1) := by
    rw [Tangent.contraction,inv_mul_cancel,u,mul_one,trace_inv]
  simp_rw [e]
  rw [avg_minus,constant,reproduces,inv_one,one_mul,u]
  norm_num

theorem avg_other (a b x : SU) :
    spinAvg (fun t => contraction x (a*t*b)) = 0 := by
  have e (z : SU) : contraction x z = τ (z⁻¹*x) - τ z * τ x := by
    rw [Tangent.contraction,mul_comm (τ z)]
    exact congrArg (· - τ x * τ z) (TraceApprox.symmetric _ _)
  simp_rw [e]
  rw [avg_minus,avg_scale,avg_inner,zero_trace,zero_mul,sub_zero]

#print axioms avg_inner
#print axioms avg_project
#print axioms avg_self
#print axioms avg_other
end Tube
end ObliqueWilson.Time.Staple.Radius

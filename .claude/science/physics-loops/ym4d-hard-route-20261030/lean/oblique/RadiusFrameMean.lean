import RadiusFlatSignal

/-! A signed frame integrates the required constant, linear and quadratic trace expressions exactly. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def spinAvg (f : SU → ℝ) : ℝ := (∑ i : Fin 4, (f (Overlap.Two.axes i true) + f (Overlap.Two.axes i false))) / 8

theorem constant (x : ℝ) : spinAvg (fun _ => x) = x := by
  unfold spinAvg
  rw [Fin.sum_univ_four]
  ring

theorem zero_trace (a b : SU) : spinAvg (fun t => τ (a*t*b)) = 0 := by
  unfold spinAvg
  have e (t : SU) : τ (a*t*b) = τ (t*(b*a)) := by
    rw [mul_assoc,Response.cyc,mul_assoc]
  simp_rw [e]
  simp only [τ,G,evaluate,↓reduceIte,Bool.false_eq_true,add_neg_cancel,sum_const_zero,zero_div]

theorem product_trace (a b c d : SU) :
    spinAvg (fun t => τ (a*t*b) * τ (c*t*d)) = τ ((b*a)⁻¹*(d*c))/4 := by
  have e (x y t : SU) : τ (x*t*y) = τ (t*(y*x)) := by
    rw [mul_assoc,Response.cyc,mul_assoc]
  unfold spinAvg
  change _ = TraceApprox.inner (b*a) (d*c)/4
  rw [TraceApprox.dot]
  simp_rw [e]
  simp only [τ,G,evaluate,Bool.false_eq_true,↓reduceIte,neg_mul_neg,sum_add_distrib]
  ring

theorem reproduces (a b x y : SU) :
    spinAvg (fun t => τ ((a*t*b)⁻¹*x) * τ ((a*t*b)⁻¹*y)) = τ (x⁻¹*y)/4 := by
  have e (t z : SU) : τ ((a*t*b)⁻¹*z) = τ (a*t*(b*z⁻¹)) := by
    rw [← trace_inv (_⁻¹*z),_root_.mul_inv_rev,inv_inv,Response.cyc,mul_assoc (a*t)]
  simp_rw [e]
  rw [product_trace]
  have k : (b*x⁻¹*a)⁻¹*(b*y⁻¹*a) = a⁻¹*(x*y⁻¹)*a := by group
  rw [k,trace_conj,← trace_inv (x*y⁻¹),_root_.mul_inv_rev,inv_inv,Response.cyc y]

#print axioms constant
#print axioms zero_trace
#print axioms product_trace
#print axioms reproduces
end Tube
end ObliqueWilson.Time.Staple.Radius

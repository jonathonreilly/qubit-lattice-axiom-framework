import RadiusFrameMean

/-! Linear rules for the signed frame and both orientations of a transported link. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

variable (F H : SU → ℝ) (k : ℝ)

theorem avg_scale : spinAvg (fun t => F t * k) = spinAvg F * k := by
  unfold spinAvg
  simp only [← add_mul,← sum_mul]
  ring

theorem avg_plus : spinAvg (fun t => F t + H t) = spinAvg F + spinAvg H := by
  unfold spinAvg
  simp only [sum_add_distrib]
  ring

theorem avg_minus : spinAvg (fun t => F t - H t) = spinAvg F - spinAvg H := by
  unfold spinAvg
  simp only [sum_add_distrib,sum_sub_distrib]
  ring

theorem avg_move (a b c d p : SU) :
    spinAvg (fun t => τ (c*(a*t*b)*d) * τ ((a*t*b)⁻¹*p)) = τ (c*p*d)/4 := by
  have e (x : SU) : τ (c*x*d) = τ (x⁻¹*(d*c)⁻¹) := by
    rw [← trace_inv (x⁻¹*_⁻¹),_root_.mul_inv_rev,inv_inv,inv_inv,mul_assoc d,
      Response.cyc d]
  simp_rw [e]
  rw [reproduces]
  exact congrArg (· / 4) (TraceApprox.symmetric _ _)

theorem avg_reverse (a b c d p : SU) :
    spinAvg (fun t => τ (c*(a*t*b)⁻¹*d) * τ ((a*t*b)⁻¹*p)) = τ (c*p⁻¹*d)/4 := by
  have e (x : SU) : τ (c*x⁻¹*d) = τ (x⁻¹*(d*c)) := by
    rw [mul_assoc,Response.cyc,mul_assoc]
  simp_rw [e]
  rw [reproduces,← trace_inv ((d*c)⁻¹*p),_root_.mul_inv_rev,inv_inv]

#print axioms avg_scale
#print axioms avg_plus
#print axioms avg_minus
#print axioms avg_move
#print axioms avg_reverse
end Tube
end ObliqueWilson.Time.Staple.Radius

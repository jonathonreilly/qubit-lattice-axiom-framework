import RadiusFrameContraction

/-! Three temporal trace factors transport a spatial plaquette past the three links absent from the insertion. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def channel (a b t : SU) := a*t*b

def faceProduct (w x y z p q r : SU) :=
  τ (w*x*y⁻¹*z⁻¹) * τ (w⁻¹*p) * τ (x⁻¹*q) * τ (y⁻¹*r)

theorem transport (a b c d e g z p q r : SU) :
    spinAvg (fun k => spinAvg (fun j => spinAvg (fun i =>
      faceProduct (channel a b i) (channel c d j) (channel e g k) z p q r))) =
        τ (p*q*r⁻¹*z⁻¹) / 64 := by
  have first (x y : SU) :
      spinAvg (fun i => faceProduct (channel a b i) x y z p q r) =
      τ (p*x*y⁻¹*z⁻¹) / 4 * τ (x⁻¹*q) * τ (y⁻¹*r) := by
    have h (w) : τ (w*x*y⁻¹*z⁻¹) = τ (1*w*(x*y⁻¹*z⁻¹)) := by
      simp only [one_mul,mul_assoc]
    unfold faceProduct channel
    simp_rw [h]
    rw [avg_scale,avg_scale,avg_move]
  have second (y : SU) :
      spinAvg (fun j => τ (p*channel c d j*y⁻¹*z⁻¹) / 4 * τ ((channel c d j)⁻¹*q) *
        τ (y⁻¹*r)) = τ (p*q*y⁻¹*z⁻¹) / 16 * τ (y⁻¹*r) := by
    have h (x : SU) : τ (p*x*y⁻¹*z⁻¹) / 4 * τ (x⁻¹*q) =
        τ (p*x*(y⁻¹*z⁻¹)) * τ (x⁻¹*q) * (1/4) := by
      rw [mul_assoc (p*x)]
      ring
    simp_rw [h]
    unfold channel
    rw [avg_scale,avg_scale,avg_move,mul_assoc (p*q)]
    ring
  have third (y : SU) : τ (p*q*y⁻¹*z⁻¹) / 16 * τ (y⁻¹*r) =
      τ (p*q*y⁻¹*z⁻¹) * τ (y⁻¹*r) * (1/16) := by ring
  simp_rw [first,second,third]
  unfold channel
  rw [avg_scale,avg_reverse]
  ring

#print axioms transport
end Tube
end ObliqueWilson.Time.Staple.Radius

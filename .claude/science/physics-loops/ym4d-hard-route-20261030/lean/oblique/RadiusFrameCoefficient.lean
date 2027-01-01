import RadiusFrameElectric

/-! Signed five-link average of the third-order tube integrand in arbitrary SU(2) backgrounds. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def integrand (h : ℝ) (u v y z p q r s m₁ m₂ m₃ : SU) : ℝ :=
  faceProduct u v y z p q r * signed h (z*s⁻¹) (p*q*r⁻¹*s⁻¹) m₁ m₂ m₃

theorem coefficient (h : SU → ℝ) (a b c d e g l n p q r s x y w : SU) :
    spinAvg (fun t => spinAvg (fun u => spinAvg (fun k =>
      spinAvg (fun j => spinAvg (fun i =>
        integrand (h t) (channel a b i) (channel c d j) (channel e g k) (channel l n u)
          p (t*q) r s x y w))))) = -3/16384 := by
  have three (t z m : SU) :
      spinAvg (fun k => spinAvg (fun j => spinAvg (fun i =>
        integrand (h t) (channel a b i) (channel c d j) (channel e g k) z p m r s x y w))) =
      τ (p*m*r⁻¹*z⁻¹) / 64 * signed (h t) (z*s⁻¹) (p*m*r⁻¹*s⁻¹) x y w := by
    unfold integrand
    simp_rw [avg_scale]
    rw [Tube.transport]
  simp_rw [three]
  unfold channel
  simp_rw [fourth]
  have z (t : SU) : p*(t*q)*r⁻¹*s⁻¹ = p*t*(q*r⁻¹*s⁻¹) := by simp only [mul_assoc]
  simp_rw [z]
  rw [avg_scale,orient]
  norm_num

#print axioms coefficient
end Tube
end ObliqueWilson.Time.Staple.Radius

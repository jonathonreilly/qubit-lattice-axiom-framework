import RadiusFrameTransport

/-! The fourth link is shared by both plaquettes in the backward electric insertion. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

/-- Remaining terms independent of the four lower links
are collected into h. The signs here track the two nested alternatives. -/
def signed (h : ℝ) (e m x y w : SU) :=
  h - (contraction e m - contraction e x - (contraction e y - contraction e w)) * (1/16)

def projection (m x y w : SU) :=
  contraction m m - contraction x m - (contraction y m - contraction w m)

theorem electric (h : ℝ) (a b m x y w : SU) :
    spinAvg (fun t => signed h (a*t*b) m x y w * τ ((a*t*b)⁻¹*m)) =
      -projection m x y w / 64 := by
  have k (e : SU) :
      signed h e m x y w * τ (e⁻¹*m) =
        τ (e⁻¹*m) * h - (contraction e m * τ (e⁻¹*m) -
          contraction e x * τ (e⁻¹*m) - (contraction e y * τ (e⁻¹*m) -
          contraction e w * τ (e⁻¹*m))) * (1/16) := by
    unfold signed
    ring
  simp_rw [k]
  rw [avg_minus,avg_scale,avg_scale,avg_minus,avg_minus,avg_minus,
    avg_inner,avg_project,avg_project,avg_project,avg_project]
  unfold projection
  ring

theorem orient (a b x y w : SU) :
    spinAvg (fun t => projection (a*t*b) x y w) = 3/4 := by
  unfold projection
  rw [avg_minus,avg_minus,avg_minus,avg_self,avg_other,avg_other,avg_other]
  ring

theorem fourth (h : ℝ) (a b p q r s x y w : SU) :
    spinAvg (fun t => (τ (p*q*r⁻¹*(a*t*b)⁻¹) / 64) *
      signed h (a*t*b*s⁻¹) (p*q*r⁻¹*s⁻¹) x y w) =
        projection (p*q*r⁻¹*s⁻¹) x y w * (-1/4096) := by
  let m := p*q*r⁻¹*s⁻¹
  have k (z : SU) : τ (p*q*r⁻¹*z⁻¹) / 64 * signed h (z*s⁻¹) m x y w =
      signed h (z*s⁻¹) m x y w * τ ((z*s⁻¹)⁻¹*m) * (1/64) := by
    have e : τ ((z*s⁻¹)⁻¹*m) = τ (p*q*r⁻¹*z⁻¹) := by
      rw [show (z*s⁻¹)⁻¹*m = (s⁻¹)⁻¹*(z⁻¹*(p*q*r⁻¹))*s⁻¹ by unfold m; group,
        trace_conj,Response.cyc]
    rw [e]
    ring
  change spinAvg (fun t => τ (p*q*r⁻¹*(a*t*b)⁻¹) / 64 * signed h (a*t*b*s⁻¹) m x y w) =
    projection m x y w * (-1/4096)
  simp_rw [k,mul_assoc (a*_) b s⁻¹]
  rw [avg_scale,electric]
  ring

#print axioms electric
#print axioms orient
#print axioms fourth
end Tube
end ObliqueWilson.Time.Staple.Radius

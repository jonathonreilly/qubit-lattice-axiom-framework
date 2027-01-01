import RadiusRarePhysical

/-! A four-axis trace identity in any transported frame. Removing the scalar component of the contraction costs one dimension. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

def frame (a b : SU) (i : Fin 4) := a * Overlap.Two.axes i true * b

theorem read (a b x : SU) (i : Fin 4) :
    τ ((frame a b i)⁻¹ * x) = coord (b * x⁻¹ * a) i := by
  rw [← trace_inv (_⁻¹ * x),_root_.mul_inv_rev,inv_inv,frame,Response.cyc,
    mul_assoc,mul_assoc a,Response.cyc a]
  simp only [mul_assoc]
  exact Overlap.Two.evaluate (b * (x⁻¹*a)) i true

theorem resolve (a b x y : SU) :
    ∑ i, τ ((frame a b i)⁻¹ * x) * τ ((frame a b i)⁻¹ * y) = τ (x⁻¹ * y) := by
  simp_rw [read]
  rw [← TraceApprox.dot]
  change τ ((b*x⁻¹*a)⁻¹*(b*y⁻¹*a)) = _
  rw [show (b*x⁻¹*a)⁻¹*(b*y⁻¹*a) = a⁻¹*(x*y⁻¹)*a by group,
    trace_conj,← trace_inv (x*y⁻¹),_root_.mul_inv_rev,inv_inv,Response.cyc y]

theorem flip (x y : SU) : contraction x y = contraction y x := by
  unfold Tangent.contraction
  rw [← trace_inv (x⁻¹*y),_root_.mul_inv_rev,inv_inv,mul_comm]

theorem scalar (a b : SU) : ∑ i, τ (frame a b i)^2 = 1 := by
  have k := resolve a b 1 1
  have o : τ 1 = 1 := by simp [τ,G,reTrace]
  simp only [mul_one,trace_inv,← sq] at k
  exact k.trans o

#print axioms read
#print axioms resolve
#print axioms flip
#print axioms scalar
end Noise
end ObliqueWilson.Time.Staple.Radius

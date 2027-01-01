import RadiusFeatureStep

/-! Add a family of seam coordinates back into the density. Each Taylor degree supplies a lower bound. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} {D F : Fn N} {ι : Type} [Fintype ι] (X : ι → Fn N)
  (u : ∀ i, Upper B (X i))

def extend (D : Fn N) : Fn N := fun U => Real.exp (β * coupling X U) * D U

include u
theorem extend_ge (z : RP B D) (bp : 0 ≤ β) (a : Upper B F) (n : ℕ) :
    TraceApprox.coeff β n * energy (layer X D n) F ≤ energy (Seam.extend β X D) F := by
  let H : Fn N := fun U => D U * (F U * F (J U))
  have v (k : ℕ) : 0 ≤ ∫ U, coupling X U ^ k * H U ∂base G N := by
    have h := (layer_rp X u z k).pos F a
    simpa only [energy,layer,H,mul_assoc] using h
  have c : Continuous H := z.c.mul (a.c.mul (a.c.comp J_cont))
  simpa only [energy,layer,Seam.extend,H,mul_assoc] using retain β bp
    (coupling_cont X (fun i => (u i).c)) c v n

theorem extend_rp (z : RP B D) (bp : 0 ≤ β) : RP B (Seam.extend β X D) := by
  have c := coupling_cont X (fun i => (u i).c)
  refine ⟨(Real.continuous_exp.comp (continuous_const.mul c)).mul z.c,?_,?_⟩
  · intro U
    rw [Seam.extend,Seam.extend,reflect_coupling,z.eq]
  intro F a
  exact (mul_nonneg (coeff_pos β bp 0) ((layer_rp X u z 0).pos _ a)).trans
    (extend_ge β X u z bp a 0)

#print axioms extend_ge
#print axioms extend_rp
end Seam
end ObliqueWilson.Time.Staple.Radius

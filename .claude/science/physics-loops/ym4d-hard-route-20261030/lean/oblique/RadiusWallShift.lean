import RadiusWallOrthogonal

/-! Site reflection of a translated function is link reflection. The associated bilinear form is symmetric. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

def advance (f : Obs G N) := slide 2 1 f

omit [NeZero N] in
theorem rho_as_shift (f : Obs G N) : rho f = slide 2 (-1) (theta 0 f) := by
  unfold Columns.slide
  rw [Pi.single_neg]
  rfl

omit [NeZero N] in
theorem theta_advance (f : Obs G N) : theta 0 (advance f) = rho f := by
  ext U
  change f (Fold.move (Pi.single 2 1) (Time.reflect 0 U)) = f (J U)
  apply congrArg f
  funext x k
  have e : Time.rev 0 (Pi.single 2 (1:ZMod N) + x) = -(Pi.single 2 1) + Time.rev 0 x := by
    funext j
    by_cases a : j = 2 <;> simp [Time.rev,a,add_comm]
  by_cases a : k = 2 <;> simp [Fold.move,LinkMirror.J,Time.reflect,invert,perm,e,a,add_sub_assoc]

omit [NeZero N] in
theorem rho_step (f : Obs G N) : rho (advance f) = slide 2 (-1) (rho f) := by
  rw [rho_as_shift,theta_advance]

theorem rho_bil (f g : Obs G N) :
    bil β (rho f) g = bil β (rho g) f := by
  have e := translate_int (-(Pi.single 2 1) : Site N) ct β
    (fun U => g (Time.reflect 0 U) * f (J (Time.reflect 0 U)))
  have a := integral_rev 0 ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β
    (fun U : Field G N => g U * f (J U))
  change (∫ U, g (J U) * f (J (J U)) ∂law G N β) =
    ∫ U, g (Time.reflect 0 U) * f (J (Time.reflect 0 U)) ∂law G N β at e
  simp_rw [Seam.twice] at e
  exact (e.trans a).symm.trans (Columns.sym β f (rho g))

theorem shift_form (f g : Obs G N) :
    bil β (rho f) (advance g) = bil β (rho (advance f)) g := by
  rw [rho_step]
  have e := Columns.invariant β (Pi.single 2 (-1)) (rho f) (advance g)
  change bil β (slide 2 (-1) (rho f)) (slide 2 (-1) (advance g)) = _ at e
  rw [show slide 2 (-1) (advance g) = g by rw [advance,← slide_add,neg_add_cancel,slide_zero]] at e
  exact e.symm

#print axioms theta_advance
#print axioms rho_step
#print axioms rho_bil
#print axioms shift_form
end Surface
end ObliqueWilson.Time.Staple.Radius

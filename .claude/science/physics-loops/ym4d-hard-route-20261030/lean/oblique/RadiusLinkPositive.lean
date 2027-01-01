import RadiusLinkAction

/-! Link reflection positivity in the finite periodic
SU(2) Wilson law at every nonnegative coupling. Observables
on the first half must be gauge invariant. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B : ℕ}

omit [NeZero N] in
theorem J_gauge (g : Site N → G.Carrier) (U : Field G N) :
    J (Fold.gauge g U) = Fold.gauge (g ∘ flipSite) (J U) := by
  funext x i
  by_cases a : i = 2
  · subst i
    simp [at_link,Fold.gauge,flipSite,Time.along,mul_assoc]
  simp [at_link,Fold.gauge,flipSite,a,Time.across _ _ a,add_sub_right_comm]

theorem density_fix (per : N = 2*B) (size : 2 ≤ B)
    (inv : Band.invariant f) (h : reads B f) :
    (∫ U, weight β U * (f U * f (J U)) ∂base G N) =
      ∫ U, weight β (fixLinks B U) * (f U * f (J U)) ∂base G N := by
  have c : Continuous (fun U => weight β U * (f U * f (J U))) :=
    (weight_cont ct β).mul (f.continuous.mul (f.continuous.comp J_cont))
  rw [fix_int per size c (by
    intro g U
    simp only [weight,action,gauge_face (su_cyclic 2 (by decide)),J_gauge,inv g,inv (g ∘ flipSite)])]
  simp only [commute per,ignored per h]

theorem positive (per : N = 2*B) (size : 2 ≤ B) (bp : 0 ≤ β)
    (inv : Band.invariant f) (h : reads B f) :
    0 ≤ ∫ U, f U * f (J U) ∂law G N β := by
  rw [law_int ct,density_fix β per size inv h]
  apply div_nonneg _ (integral_nonneg fun _ => (Real.exp_pos _).le)
  let A := fun U => Real.exp (-β * half B U) * f U
  have c : Continuous A :=
    (Real.continuous_exp.comp (continuous_const.mul (part_cont B))).mul f.continuous
  have a : reads B A := fun U V e => by simp only [A,part_reads B U V e,h U V e]
  have eq (U) : weight β (fixLinks B U) * (f U * f (J U)) =
      Real.exp (β * coupling (X B) U) * (A U * A (J U)) := by
    rw [factor_weight β per]
    unfold A
    ring
  simp_rw [eq]
  exact exponential β bp (coupling_cont _ (X_cont B)) (c.mul (c.comp J_cont))
    (power_integral _ (X_cont B) (X_reads per) per c a)

#print axioms J_gauge
#print axioms density_fix
#print axioms positive
end LinkMirror
end ObliqueWilson.Time.Staple.Radius

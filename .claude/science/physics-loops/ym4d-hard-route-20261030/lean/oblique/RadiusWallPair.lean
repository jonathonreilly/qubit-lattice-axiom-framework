import RadiusWallShift

/-! Move the corrected form at lag two to a mixed link pairing, keeping the first contact term intact. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

include per size
theorem H_reads : reads B (H β N) := by
  intro U V h
  apply support β per size
  intro x t
  have e : (x 2).val ≤ 1 := by
    rcases t with t|t
    · simp [t]
    rw [t,← Nat.cast_one (R:=ZMod N),ZMod.val_natCast_of_lt (by omega)]
  exact funext fun i => h x i ⟨by omega,fun _ => by omega⟩

theorem H_advance : reads B (advance (H β N)) := by
  have e : Columns.near (H β N) := fun U V h =>
    support β per size U V (fun x m => h x (Or.inr m))
  simpa only [advance,Nat.cast_one] using moved_reads per e (t:=1) le_rfl size

theorem opposite (a : reads B f) : ignores (rho f) := by
  intro U V e
  apply a (J U) (J V)
  intro x k h
  apply LinkMirror.outside per h U V
  intro y l g
  apply congrFun
  apply e
  intro r
  apply g
  rw [LinkMirror.active,r,ZMod.val_zero]
  exact ⟨by omega,fun _ => by omega⟩

omit [NeZero N] per size in
theorem rho_gauge (a : Band.invariant f) : Band.invariant (rho f) := by
  intro g U
  change f (J (Fold.gauge g U)) = _
  rw [J_gauge,a (g ∘ flipSite)]
  rfl

def firstCost (β : ℝ) (N : ℕ) [NeZero N] := bil β (rho (H β N)) (H β N)

theorem mixed (bp : 0 ≤ β) :
    bil β (theta 0 (advance (H β N))) (advance (H β N)) =
      4 * β * bil β (rho (advance (clover N))) (H β N) := by
  rw [theta_advance,shift_form,replace_H β (by omega) bp (opposite per size (H_advance β per size))
    (rho_gauge (moved_gauge (project_gauge _) _)),rho_bil,shift_form]

#print axioms H_reads
#print axioms H_advance
#print axioms opposite
#print axioms rho_gauge
#print axioms mixed
end Surface
end ObliqueWilson.Time.Staple.Radius

import ArmComparison

/-! Reveal the two distant parallel slices in addition to the patch.
The increase of the predicted second moment is the squared norm
of a conditional score difference. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (L : Slab N) (d s : ℕ)

def remote (x : Site N) := (Information.both L).has (Time.point d + x)

theorem same_time {x y : Site N} (e : x 2 = y 2) :
    remote L d x ↔ remote L d y := by
  simp only [remote,at_both,Pi.add_apply,e]

def joint : Region N :=
  Patch.mask (fun x => (Patch.patch N s).has x ∨ remote L d x) (by
    intro x
    rw [Patch.patch_at,Patch.patch_at,Patch.flip_range,
      same_time L d (x:=Fold.mirror x) (y:=x) rfl]
    rfl)

theorem joint_at (x : Site N) :
    (joint L d s).has x ↔ (Patch.patch N s).has x ∨ remote L d x :=
  Patch.in_mask _ _ _

def gain (f : Obs G N) :=
  Q β ((joint L d s).given ct β f) - Q β ((Patch.patch N s).given ct β f)

theorem gain_eq (f : Obs G N) :
    gain β L d s f =
      Q β ((joint L d s).given ct β f - (Patch.patch N s).given ct β f) := by
  let J := joint L d s
  let C := Patch.patch N s
  let v := J.given ct β f
  let w := C.given ct β f
  have r : C.reads w := project_kept _ _ _ _ _
  have a : J.reads w := C.reads_mono J (fun x h => (joint_at L d s x).mpr (Or.inl h)) r
  have b : bil β w v = bil β w w :=
    (pair_project ct β J w a f).symm.trans (pair_project ct β C w r f)
  change Q β v - Q β w = Q β (v-w)
  rw [Q,Q,Q,map_sub,Columns.sym β (v-w) v,Columns.sym β (v-w) w,map_sub,map_sub,
    Columns.sym β v w,b]
  ring

/-- A test of the distant walls, in patch coordinates. -/
def sees (f : Obs G N) :=
  ∀ U V : Field G N, (∀ x, remote L d x → U x = V x) → f U = f V

theorem turned {h : Obs G N} (a : sees L d h) (i : Fin 4) (v : i ≠ 2) :
    sees L d (turnBack i h) := by
  intro U V e
  apply a (Ward.mirror i U) (Ward.mirror i V)
  intro x hx
  have b := e (flip i x) ((same_time L d (mirror_time i v x)).mpr hx)
  have c := e (flip i x - Pi.single i 1)
    ((same_time L d (y:=x) (by simp [mirror_time i v,Ne.symm v])).mpr hx)
  funext k
  rw [mirror_link,mirror_link,b,c]

theorem pull_wall {Y : Obs G N} (r : (Information.both L).reads Y) :
    sees L d (tr (-(Time.point d)) Y) := by
  intro U V e
  apply Band.same_kept L.depth r (U:=Fold.move (-(Time.point d)) U)
    (V:=Fold.move (-(Time.point d)) V)
  intro x hx
  apply e
  rw [remote,add_neg_cancel_left]
  exact hx

#print axioms gain_eq
#print axioms turned
#print axioms pull_wall
end Arm
end ObliqueWilson.Time.Shear.Ward

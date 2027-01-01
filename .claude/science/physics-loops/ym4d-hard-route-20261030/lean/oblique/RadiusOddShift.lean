import RadiusLinkPositive

/-! Translate a gauge invariant three-slice observable
inside a half. The link reflection sends height t to −1−t.
An odd insertion acquires a minus sign. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B t : ℕ}

def rho (f : Obs G N) : Obs G N := ⟨fun U => f (J U),f.continuous.comp J_cont⟩

omit [NeZero N] in
theorem moved_gauge (inv : Band.invariant f) (r : ZMod N) :
    Band.invariant (slide 2 r f) := by
  intro g U
  let a : Site N := Pi.single 2 r
  change f (Fold.move a (Fold.gauge g U)) = f (Fold.move a U)
  rw [← inv (fun y => g (a+y)) (Fold.move a U)]
  apply congrArg f
  funext x i
  simp [Fold.move,Fold.gauge,add_assoc]

omit [NeZero N] in
theorem moved_reads (per : N = 2*B) (near : Columns.near f) (lo : 1 ≤ t)
    (hi : t+3 ≤ B) : reads B (slide 2 (t:ZMod N) f) := by
  intro U V e
  apply near (Fold.move _ _)
  intro x h
  let y : Site N := Pi.single 2 (t:ZMod N) + x
  have a : (y 2).val ≤ t+1 := by
    have p : y 2 = (t:ZMod N)+x 2 := by simp [y]
    rcases h with r|r|r
    · rw [p,r,← sub_eq_add_neg,← Nat.cast_one (R:=ZMod N),← Nat.cast_sub lo,
        ZMod.val_natCast_of_lt (by omega)]
      omega
    · rw [p,r,add_zero,ZMod.val_natCast_of_lt (by omega)]
      omega
    rw [p,r,← Nat.cast_one (R:=ZMod N),← Nat.cast_add,ZMod.val_natCast_of_lt (by omega)]
  exact funext fun i => e y i ⟨by omega,fun _ => by omega⟩

omit [NeZero N] in
theorem J_slide (h : f ∈ oddSlab) (r : ZMod N) :
    rho (slide 2 r f) = -slide 2 (-1-r) f := by
  have e : theta 0 (slide 2 r f) = slide 2 (-r) (theta 0 f) := by
    ext U
    apply congrArg f
    funext x i
    have z : Time.rev 0 (Pi.single 2 r + x) = Pi.single 2 (-r) + Time.rev 0 x := by
      funext j
      by_cases a : j = 2 <;> simp [Time.rev,a,add_comm]
    by_cases a : i = 2 <;> simp [Fold.move,Time.reflect,invert,perm,z,a,add_sub_assoc]
  have w : rho (slide 2 r f) = slide 2 (-1) (theta 0 (slide 2 r f)) := by
    conv_rhs => rw [Columns.slide,Pi.single_neg]
    rfl
  rw [w,e,h.2,mul_zero,slide_zero,map_neg,map_neg,← slide_add,sub_eq_add_neg]

#print axioms moved_gauge
#print axioms moved_reads
#print axioms J_slide
end LinkMirror
end ObliqueWilson.Time.Staple.Radius

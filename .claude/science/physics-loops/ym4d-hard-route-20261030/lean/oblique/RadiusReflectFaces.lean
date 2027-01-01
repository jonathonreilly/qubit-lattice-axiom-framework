import RadiusReflectLinks

/-! The reflected face is based one step earlier for
a temporal plaquette. The noncrossing faces split into a
half and its reflected copy. -/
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

def temporal (p : Face N) := p.val.2.1 = 2 ∨ p.val.2.2 = 2

open scoped Classical in
def flipFace (p : Face N) : Face N :=
  ⟨(if temporal p then flipSite p.val.1 - Pi.single 2 1 else flipSite p.val.1, p.val.2),
    p.property⟩

def crosses (B : ℕ) (p : Face N) := temporal p ∧ seam B p.val.1

omit [NeZero N] in
theorem face_twice (p : Face N) : flipFace (flipFace p) = p := by
  apply Subtype.ext
  by_cases h : p.val.2.1 = 2 ∨ p.val.2.2 = 2 <;>
    simp [flipFace,temporal,h,flip_shift,flip_twice]

omit [NeZero N] in
theorem energy_flip (U : Field G N) (p : Face N) :
    YangMills.Wilson.energy G (J U) p = YangMills.Wilson.energy G U (flipFace p) := by
  rw [J,energy_rev 0 (su_symm 2 (by decide)) (su_cyclic 2 (by decide))]
  obtain ⟨⟨x,i,j⟩,h⟩ := p
  by_cases a : i = 2 ∨ j = 2 <;>
    simp only [YangMills.Wilson.energy,Time.face,flipFace,temporal,a,↓reduceIte,Fold.move,
      flipSite,← add_assoc,sub_eq_add_neg] <;>
    rw [add_comm (-(Pi.single 2 1))]

theorem across (per : N = 2*B) (p : Face N) :
    crosses B (flipFace p) ↔ crosses B p := by
  by_cases a : temporal p
  · have h : temporal (flipFace p) := a
    simp only [crosses,h,a,true_and]
    simp only [flipFace,a,↓reduceIte,seam_flip per]
  have b : ¬temporal (flipFace p) := a
  simp only [crosses,b,a,false_and]

theorem partition (per : N = 2*B) (p : Face N) (h : ¬crosses B p) :
    ((flipFace p).val.1 2).val < B ↔ ¬ (p.val.1 2).val < B := by
  have := (p.val.1 2).val_lt
  by_cases t : temporal p
  · have k : ¬seam B p.val.1 := fun a => h ⟨t,a⟩
    unfold seam at k
    simp only [flipFace,t,↓reduceIte,back_val,if_neg (not_or.mp k).2]
    omega
  simp only [flipFace,t,↓reduceIte,time_val]
  omega

#print axioms face_twice
#print axioms energy_flip
#print axioms across
#print axioms partition
end LinkMirror
end ObliqueWilson.Time.Staple.Radius

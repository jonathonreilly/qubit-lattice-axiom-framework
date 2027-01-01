import RadiusStripBound

/-! A plaquette containing the chosen axis is displaced by one lattice step under reflection. Pair adjacent copies in the other case. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

def shiftAt (p : Face N) (t : ZMod N) := addSite (Pi.single 2 t) p
def tile (p : Face N) (t : ZMod N) (U : Field G N) :=
  YangMills.Wilson.energy G U (shiftAt p t)
def cell (p : Face N) (t : ZMod N) (U : Field G N) :=
  tile p t U + tile p (t+(1-disp p)) U

variable {p : Face N} (h : p.val.1 2 = 0)

omit [NeZero N] in
theorem tile_cont (p : Face N) (t : ZMod N) : Continuous (tile p t) :=
  face_cont G ct _

omit [NeZero N] in
theorem tile_slide (p : Face N) (t r : ZMod N) (U : Field G N) :
    tile p t (Fold.move (Pi.single 2 r) U) = tile p (r+t) U := by
  obtain ⟨⟨x,i,j⟩,e⟩ := p
  simp only [tile,YangMills.Wilson.energy,shiftAt,addSite,Fold.move,Pi.single_add,add_assoc]

include h
omit [NeZero N] in
theorem tile_mirror (t : ZMod N) (U : Field G N) :
    tile p t (Time.reflect 0 U) = tile p (-t-disp p) U := by
  rw [tile,tile,energy_rev 0 (su_symm 2 (by decide)) (su_cyclic 2 (by decide))]
  apply congrArg (YangMills.Wilson.energy G U)
  apply Subtype.ext
  simp only [shiftAt,addSite,Time.face,Prod.mk.injEq,and_true]
  funext i
  by_cases e : i = 2
  · subst i
    by_cases w : p.val.2.1 = 2 ∨ p.val.2.2 = 2 <;> simp [rev,h,disp,w]
  by_cases w : p.val.2.1 = 2 ∨ p.val.2.2 = 2 <;> simp [rev,e,w]

omit [NeZero N] in
theorem cell_mirror (t : ZMod N) (U : Field G N) :
    cell p t (Time.reflect 0 U) = cell p (-t-1) U := by
  rw [cell,cell,tile_mirror h,tile_mirror h,add_comm (tile p _ U)]
  congr 2 <;> abel

theorem cell_reads (per : N = 2*B) (k : ℕ) (hk : k < B) :
    Wall.reads B (cell p k) := by
  have a (t : ZMod N) : (shiftAt p t).val.1 2 = t := by simp [shiftAt,addSite,h]
  have e : ((k:ZMod N)).val = k := ZMod.val_natCast_of_lt (by omega)
  have w : Wall.top B (shiftAt p k) := by
    simp only [Wall.top,Wall.upper,a,e,hk,true_or,and_self]
  have z : Wall.top B (shiftAt p (k+(1-disp p))) := by
    by_cases u : p.val.2.1 = 2 ∨ p.val.2.2 = 2
    · simpa only [disp,if_pos u,sub_self,add_zero] using w
    have v : ((k:ZMod N)+1).val = k+1 := by
      rw [← Nat.cast_add_one,ZMod.val_natCast_of_lt (by omega)]
    simp only [Wall.top,Wall.upper,a,disp,if_neg u,sub_zero,v]
    simp only [shiftAt,addSite]
    omega
  intro U V t
  exact congrArg₂ (· + ·) (Wall.on_top per w U V t) (Wall.on_top per z U V t)

theorem cell_fits (per : N = 2*B) : Fits B (cell p) := by
  refine ⟨fun _ => (tile_cont p _).add (tile_cont p _),?_,cell_mirror h,cell_reads h per⟩
  intro t r U
  simp only [cell,tile_slide,add_assoc]

#print axioms tile_slide
#print axioms tile_mirror
#print axioms cell_mirror
#print axioms cell_reads
#print axioms cell_fits
end Board
end ObliqueWilson.Time.Staple.Radius

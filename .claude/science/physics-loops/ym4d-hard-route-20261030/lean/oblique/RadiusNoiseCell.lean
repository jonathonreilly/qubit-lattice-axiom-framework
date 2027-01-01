import RadiusNoisePrivate

/-! The source at time four reads the closed slab from three to five. The centered part is orthogonal to every function of the complement of the open interval. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable (hn : 8 ≤ N)

theorem times_in (x : Site N) (hx : x 2 = -1 ∨ x 2 = 0 ∨ x 2 = 1) :
    (cell hn).closed.has (Pi.single 2 (4:ZMod N) + x) := by
    rw [Slab.in_closed]
    change 3 ≤ ((Pi.single 2 4 + x : Site N) 2).val ∧ ((Pi.single 2 4 + x : Site N) 2).val ≤ 5
    simp only [Pi.add_apply,Pi.single_eq_same]
    rcases hx with a|a|a
    · rw [a,show (4:ZMod N)+ -1 = ↑(3:ℕ) by push_cast; ring,
        ZMod.val_natCast_of_lt (by omega : 3 < N)]
      omega
    · rw [a,show (4:ZMod N)+0 = ↑(4:ℕ) by push_cast; ring,
        ZMod.val_natCast_of_lt (by omega : 4 < N)]
      omega
    rw [a,show (4:ZMod N)+1 = ↑(5:ℕ) by push_cast; ring,
      ZMod.val_natCast_of_lt (by omega : 5 < N)]
    omega
theorem at_four (h : Columns.near f) : (cell hn).closed.reads (slide 2 4 f) := by
  intro U V
  refine h (Fold.move (Pi.single 2 4) ((cell hn).closed.join U V))
    (Fold.move (Pi.single 2 4) U) (fun x hx => ?_)
  let y := Pi.single 2 (4:ZMod N) + x
  have a : (cell hn).closed.k ((cell hn).closed.d.r y) = true := times_in hn x hx
  change (cell hn).closed.join U V y = U y
  simp only [Region.join,sew,a,↓reduceIte]

theorem center_reads : (cell hn).closed.reads (center N) :=
  at_four hn (Shear.odd (N:=N)).1

def forecast (hn : 8 ≤ N) := (both (cell hn)).given ct β (center N)
def error (hn : 8 ≤ N) := center N - forecast β hn

theorem forecast_on : (both (cell hn)).reads (forecast β hn) :=
  project_kept _ _ _ _ _

theorem forecast_around : (cell hn).around.reads (forecast β hn) :=
  (both (cell hn)).reads_mono _ (by
    intro x hx
    rw [at_both] at hx
    rw [Slab.in_around]
    omega) (forecast_on β hn)

theorem error_outer {g : Obs G N} (h : (cell hn).around.reads g) :
    bil β (error β hn) g = 0 := by
  have a := screen β (cell hn) h (center_reads hn)
  have c := Band.self_project (cell hn).depth ct β Split.wall (center N) g
  change bil β (forecast β hn) g = bil β (center N) ((both (cell hn)).given ct β g) at c
  rw [error,Columns.sym,map_sub,Columns.sym β g,Columns.sym β g,a,c,sub_self]

#print axioms times_in
#print axioms at_four
#print axioms center_reads
#print axioms forecast_on
#print axioms forecast_around
#print axioms error_outer
end Noise
end ObliqueWilson.Time.Staple.Radius

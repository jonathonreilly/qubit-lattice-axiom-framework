import RadiusConsecutiveCell

/-! Residuals of different closed-slab observables, with all interior variables integrated conditionally against the Wilson law. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable (hn : 8 ≤ N) {g : Obs G N}

def innovation (f : Obs G N) := f - (both (cell hn)).given ct β f

theorem walls_in (f : Obs G N) : (cell hn).closed.reads ((both (cell hn)).given ct β f) := by
  refine (both (cell hn)).reads_mono _ ?_ (project_kept _ _ _ _ _)
  intro x hx
  rw [at_both] at hx
  rw [Slab.in_closed]
  have := (cell hn).span
  omega

theorem walls_out (f : Obs G N) : (cell hn).around.reads ((both (cell hn)).given ct β f) := by
  refine (both (cell hn)).reads_mono _ ?_ (project_kept _ _ _ _ _)
  intro x hx
  rw [at_both] at hx
  rw [Slab.in_around]
  omega

theorem inner_reads (k : (cell hn).closed.reads f) : (cell hn).closed.reads (innovation β hn f) := by
  intro U W
  exact congrArg₂ (· - ·) (k U W) (walls_in β hn f U W)

theorem cancel_other (k : (cell hn).closed.reads f) (h : (cell hn).around.reads g) :
    bil β (innovation β hn f) g = 0 := by
  have a := screen β (cell hn) h k
  have c := Band.self_project (cell hn).depth ct β Split.wall f g
  change bil β ((both (cell hn)).given ct β f) g = bil β f ((both (cell hn)).given ct β g) at c
  rw [innovation,Columns.sym,map_sub,Columns.sym β g,Columns.sym β g,a,c,sub_self]

theorem cancel_wall (k : (cell hn).closed.reads f) :
    bil β (innovation β hn f) f = Q β (innovation β hn f) := by
  have e := cancel_other β hn k (walls_out β hn f)
  change _ = bil β (innovation β hn f) (f - _)
  rw [map_sub,e,sub_zero]

#print axioms walls_in
#print axioms walls_out
#print axioms inner_reads
#print axioms cancel_other
#print axioms cancel_wall
end Noise
end ObliqueWilson.Time.Staple.Radius

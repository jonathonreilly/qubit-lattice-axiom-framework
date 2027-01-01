import RadiusBackMean

/-! Conditioning the clover on the two neighboring planes keeps all correlations at displacements other than zero and its two neighbors. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable (hn : 8 ≤ N) {u : ZMod N}

omit [NeZero N] in
theorem reverse_away (h : away u) : away (-u) := by
  refine ⟨neg_ne_zero.mpr h.1,fun v => h.2.2 ?_,fun v => h.2.1 ?_⟩
  · rw [← v,neg_neg]
  exact neg_injective v

theorem change_first (h : away u) (k : (cell hn).closed.reads f) :
    Columns.cross β 2 (center N) f u = Columns.cross β 2 (forecast β hn) f u := by
  have e := error_outer β hn (elsewhere hn h k)
  rw [error,Columns.sym,map_sub,Columns.sym β _ (center N),Columns.sym β _ (forecast β hn)] at e
  exact sub_eq_zero.mp e

theorem swap (g : Obs G N) :
    Columns.cross β 2 f g u = Columns.cross β 2 g f (-u) := by
  have e := Columns.shift_pair β 2 u (-u) g f
  rw [add_neg_cancel,slide_zero,Columns.sym] at e
  exact e

theorem kept (h : away u) :
    Columns.cross β 2 (clover N) (clover N) u =
      Columns.cross β 2 (forecast β hn) (forecast β hn) u := by
  have e := Columns.shift_pair β 2 4 u (clover N) (clover N)
  rw [add_comm,slide_add] at e
  refine e.symm.trans ?_
  change Columns.cross β 2 (center N) (center N) u = _
  rw [change_first β hn h (center_reads hn),swap,change_first β hn (reverse_away h)
    (forecast_closed β hn),swap β (u:=-u),neg_neg]

#print axioms reverse_away
#print axioms change_first
#print axioms swap
#print axioms kept
end Noise
end ObliqueWilson.Time.Staple.Radius

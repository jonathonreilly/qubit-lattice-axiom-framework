import RadiusNoiseSpacing

/-! In the pairing against shifted residuals, both the clover and the residual give exactly the same diagonal matrix on the even times. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable {B : ℕ} (hn : 8 ≤ N) (per : N = 2*B)
def atIndex (i : ℕ) := slide 2 (evenAt N i)

theorem error_reads : (cell hn).closed.reads (error β hn) := by
  intro U V
  exact congrArg₂ (· - ·) (center_reads hn U V) (forecast_closed β hn U V)

theorem self_pair (h : f = center N ∨ f = error β hn) :
    bil β (error β hn) f = Q β (error β hn) := by
  rcases h with rfl|rfl
  · have k := error_outer β hn (forecast_around β hn)
    change _ = bil β (error β hn) (center N - forecast β hn)
    rw [map_sub,k,sub_zero]
  rfl

include per
theorem diagonal_pair (h : f = center N ∨ f = error β hn)
    {i j : ℕ} (hi : i < B) (hj : j < B) :
    bil β (atIndex (N:=N) i (error β hn)) (atIndex j f) =
      if i = j then Q β (error β hn) else 0 := by
  split_ifs with e
  · subst j
    exact (invariant β _ _ _).trans (self_pair β hn h)
  have k : (cell hn).closed.reads f := by
    rcases h with rfl|rfl
    · exact center_reads hn
    exact error_reads β hn
  have r := error_outer β hn (elsewhere hn (offsets per hi hj e) k)
  have a := Columns.shift_pair β 2 (evenAt N i) (evenAt N j - evenAt N i) (error β hn) f
  rw [add_sub_cancel] at a
  exact a.trans r

#print axioms error_reads
#print axioms self_pair
#print axioms diagonal_pair
end Noise
end ObliqueWilson.Time.Staple.Radius

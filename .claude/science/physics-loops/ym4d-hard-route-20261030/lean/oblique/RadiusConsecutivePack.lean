import RadiusConsecutiveResidual

/-! A Bessel estimate for different local insertions at the distinct even offsets. The common boundary planes can be shared. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

def pack (B : ℕ) (F : ℕ → Obs G N) := ∑ i ∈ range B, atIndex i (F i)

variable {B : ℕ} (hn : 8 ≤ N) (per : N = 2*B)
    (F : ℕ → Obs G N) (k : ∀ i, (cell hn).closed.reads (F i))
include per k

theorem pack_pair (H : ℕ → Obs G N) (h : ∀ j, H j = F j ∨ H j = innovation β hn (F j)) :
    bil β (pack B (fun i => innovation β hn (F i))) (pack B H) =
      ∑ i ∈ range B, Q β (innovation β hn (F i)) := by
  unfold pack
  rw [bil_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [map_sum,sum_eq_single_of_mem i hi]
  · rw [show bil β (atIndex i (innovation β hn (F i))) (atIndex i (H i)) =
        bil β (innovation β hn (F i)) (H i) from invariant β _ _ _]
    rcases h i with e|e
    · rw [e,cancel_wall β hn (k i)]
    rw [e]
    rfl
  intro j hj ne
  have w : (cell hn).closed.reads (H j) := by
    rcases h j with e|e
    · rw [e]; exact k j
    rw [e]; exact inner_reads β hn (k j)
  have m := Columns.shift_pair β 2 (evenAt N i) (evenAt N j - evenAt N i)
    (innovation β hn (F i)) (H j)
  rw [add_sub_cancel] at m
  exact m.trans (cancel_other β hn (k i) (elsewhere hn
    (offsets per (mem_range.mp hi) (mem_range.mp hj) ne.symm) w))

theorem pack_bound :
    ∑ i ∈ range B, Q β (innovation β hn (F i)) ≤ Q β (pack B F) := by
  have e := pack_pair β hn per F k (fun i => innovation β hn (F i)) (fun _ => Or.inr rfl)
  rw [← e]
  apply min_square (law G N β)
  exact (pack_pair β hn per F k F (fun _ => Or.inl rfl)).trans e.symm

#print axioms pack_pair
#print axioms pack_bound
end Noise
end ObliqueWilson.Time.Staple.Radius

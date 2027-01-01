import RadiusClipDistance

/-! Split a periodic list of slice labels into two outward-facing halves. -/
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

variable {ι : Type} (v w : ZMod N → ι)

def other (t : ZMod N) := v (-t-1)
def joinLabels (B : ℕ) (t : ZMod N) :=
  if t.val < B then v t else w (-t-1)

omit [NeZero N] in
theorem other_twice : other (other v) = v := by
  funext t
  simp only [other,show -(-t-1)-1 = t by abel]

omit [NeZero N] in
theorem join_other (B : ℕ) : joinLabels v (other v) B = v := by
  funext t
  simp [joinLabels,other]

theorem halves (per : N = 2*B) (f : ZMod N → ℝ) :
    ∑ t, f t = (∑ k ∈ range B, f k) + ∑ k ∈ range B, f (-(k:ZMod N)-1) := by
  have n := NeZero.pos N
  rw [← sum_period]
  conv_lhs => arg 1; rw [show N = B+B by omega]
  rw [sum_range_add,← sum_range_reflect (fun k => f ((B+k:ℕ):ZMod N)) B]
  congr 1
  refine sum_congr rfl ?_
  intro k hk
  have t := mem_range.mp hk
  have e : ((B+(B-1-k):ℕ):ZMod N) + k + 1 = 0 := by
    rw [← Nat.cast_add,← Nat.cast_add_one,show B+(B-1-k)+k+1 = N by omega,ZMod.natCast_self]
  apply congrArg f
  apply sub_eq_zero.mp
  convert e using 1
  abel

omit [NeZero N] in
theorem labels_first (per : N = 2*B) {k : ℕ} (hk : k < B) :
    joinLabels v w B k = v k := by
  rw [joinLabels,if_pos]
  exact (ZMod.val_natCast_of_lt (by omega : k < N)).trans_lt hk

theorem labels_back (per : N = 2*B) {k : ℕ} (hk : k < B) :
    joinLabels v w B (-(k:ZMod N)-1) = w k := by
  rw [joinLabels,if_neg,show -(-(k:ZMod N)-1)-1 = k by abel]
  rw [Wall.val_back,ZMod.val_natCast_of_lt (by omega : k < N)]
  omega

#print axioms other_twice
#print axioms join_other
#print axioms halves
#print axioms labels_first
#print axioms labels_back
end Board
end ObliqueWilson.Time.Staple.Radius

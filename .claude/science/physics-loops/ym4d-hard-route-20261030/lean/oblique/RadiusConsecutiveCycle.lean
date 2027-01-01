import RadiusConsecutiveLower

/-! Moving an adjacent coefficient across the period. All identities include the seam, with no boundary error. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

def ahead (B : ℕ) (d : ℕ → ℝ) (i : ℕ) := if i+1=B then d 0 else d (i+1)
def behindIndex (B : ℕ) (d : ℕ → ℝ) (i : ℕ) := if i=0 then d (B-1) else d (i-1)

variable {B : ℕ} (per : N = 2*B) (d : ℕ → ℝ) (f : Obs G N)

omit [NeZero N]

theorem inverse_train :
    train B (ahead B (behindIndex B d)) f = train B d f := by
  apply sum_congr rfl
  intro i hi
  have w := mem_range.mp hi
  by_cases e : i+1 = B
  · simp [ahead,e,behindIndex,show B-1=i by omega]
  simp [ahead,e,behindIndex]

include per
theorem cycle_train : train B (ahead B d) (slide 2 1 f) = train B d (slide 2 (-1) f) := by
  let F := fun i => (if i=B then d 0 else d i) • atIndex i (slide 2 (-1) f)
  have m : evenAt N B = 0 := by
    have a := ZMod.natCast_self N
    change 2*(B:ZMod N) = 0
    have w : ((2*B:ℕ):ZMod N) = 0 := by rw [← per]; exact a
    simpa only [Nat.cast_mul,Nat.cast_ofNat] using w
  have w : F B = F 0 := by simp [F,atIndex,m,show evenAt N 0 = 0 by simp [evenAt]]
  have e := sum_range_succ' F B
  rw [sum_range_succ,w] at e
  refine (sum_congr (s₂:=range B) (g:=fun i => F (i+1)) rfl ?_).trans
    ((add_right_cancel e).symm.trans (sum_congr rfl ?_))
  · intro i _
    simp only [F,ahead,atIndex,← slide_add]
    rw [show evenAt N (i+1) + (-1) = evenAt N i + 1 by unfold evenAt; push_cast; ring]
  intro i hi
  simp only [F,if_neg (mem_range.mp hi).ne]

#print axioms inverse_train
#print axioms cycle_train
end Noise
end ObliqueWilson.Time.Staple.Radius

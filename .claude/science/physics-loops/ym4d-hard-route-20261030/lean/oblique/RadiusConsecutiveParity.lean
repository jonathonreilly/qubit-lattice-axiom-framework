import RadiusConsecutiveCycle

/-! Arrange two independent trains on the two parities. Reassembling the two halves recovers an arbitrary time line. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

def twin (N B : ℕ) (a d : ℕ → ℝ) :=
  train B a (center N) + train B d (slide 2 (-1) (center N))

variable {B : ℕ} (per : N = 2*B) (a d : ℕ → ℝ)

omit [NeZero N]
theorem move_train (u : ZMod N) (f : Obs G N) :
    slide 2 u (train B a f) = train B a (slide 2 u f) := by
  simp only [train,atIndex,map_sum,map_smul,← slide_add,add_comm u]

include per

theorem group_twin :
    twin N B a d = train B a (center N) + train B d (inward N true)
      + train B (ahead B d) (inward N false) := by
  have l : inward N true = slide 2 (-1) (slide 2 4 (petal N true)) := by
    rw [inward,← slide_add,if_pos rfl,show (4:ZMod N)-1 = -1+4 by ring]
  have r : inward N false = slide 2 1 (slide 2 4 (petal N false)) := by
    rw [inward,← slide_add,if_neg (by decide : false ≠ true),show (4:ZMod N)- -1 = 1+4 by ring]
  have p : center N = slide 2 4 (petal N true) + slide 2 4 (petal N false) := by
    rw [center,petals,map_add]
  rw [l,r,cycle_train per,add_assoc,twin,p]
  simp only [train,map_add,smul_add,sum_add_distrib]

theorem turn_twin :
    slide 2 1 (twin N B a d) = twin N B d (behindIndex B a) := by
  rw [twin,twin,map_add,move_train,move_train d,← slide_add,add_neg_cancel,slide_zero,
    ← cycle_train per,inverse_train,add_comm]

#print axioms move_train
#print axioms group_twin
#print axioms turn_twin
end Noise
end ObliqueWilson.Time.Staple.Radius

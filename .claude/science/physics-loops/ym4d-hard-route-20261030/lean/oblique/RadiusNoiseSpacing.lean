import RadiusNoiseOutside

/-! Two distinct even offsets within one period are neither identical nor nearest neighbors, in either order. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable {B : ℕ} (per : N = 2*B)

def evenAt (N i : ℕ) : ZMod N := 2*i

include per
omit [NeZero N]

theorem coord_time {i : ℕ} (hi : i < B) :
    (evenAt N i).val = 2*i ∧ (evenAt N i + 1).val = 2*i+1 := by
  have a := ZMod.val_natCast_of_lt (n:=N) (show 2*i < N by omega)
  have b := ZMod.val_natCast_of_lt (n:=N) (show 2*i+1 < N by omega)
  push_cast at a b
  exact ⟨a,b⟩

theorem offsets {i j : ℕ} (hi : i < B) (hj : j < B) (ne : i ≠ j) :
    away (evenAt N j - evenAt N i) := by
  obtain ⟨a,b⟩ := coord_time per hi
  obtain ⟨c,d⟩ := coord_time per hj
  refine ⟨fun h => ?_,fun h => ?_,fun h => ?_⟩
  · rw [sub_eq_zero.mp h] at c
    omega
  · rw [show evenAt N i + 1 = evenAt N j by rw [← h]; abel] at b
    omega
  rw [show evenAt N j + 1 = evenAt N i by linear_combination h] at d
  omega

#print axioms coord_time
#print axioms offsets
end Noise
end ObliqueWilson.Time.Staple.Radius

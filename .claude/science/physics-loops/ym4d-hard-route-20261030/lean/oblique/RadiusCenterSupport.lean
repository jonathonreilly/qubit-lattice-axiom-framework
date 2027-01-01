import RadiusCenterFlip

/-! Each of the three center operations acts at just one link. A previous vertical trace cannot detect a later operation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (hx : x ∈ origins N) (z : x 2 = 0) (l : a < 2) (e : singleAt x a U V)

omit [NeZero N]
theorem single_I (U : Field G N) : singleAt 0 0 (Tube.twist U minus 1 1 1 1) U := by
  intro y i h
  by_cases w : i = 0
  · have g : y ≠ 0 := fun t => h ⟨t,w⟩
    simp [Tube.twist,turns,w,g]
  simp [Tube.twist,turns,w]

theorem single_II (U : Field G N) :
    singleAt (axisAt N 0) 1 (Tube.twist U 1 minus 1 1 1) U := by
  intro y i h
  by_cases w : i = 1
  · have g : y ≠ axisAt N 0 := fun t => h ⟨t,w⟩
    simp [Tube.twist,turns,w,g]
  simp [Tube.twist,turns,w]

theorem single_III (U : Field G N) :
    singleAt (axisAt N 1) 0 (Tube.twist U 1 1 minus 1 1) U := by
  intro y i h
  by_cases w : i = 0
  · have g : y ≠ axisAt N 1 := fun t => h ⟨t,w⟩
    simp [Tube.twist,turns,w,g]
  simp [Tube.twist,turns,w]

include z l e
theorem through_same (hn : 4 ≤ N) {y : Site N} {i : Fin 4} (w : y 2 = 0) (d : i < 2)
    (n : ¬ (y = x ∧ i = a)) : throughTime U y i = throughTime V y i := by
  have k (t) := e t 2 (fun b => l.ne' b.2)
  have f : y + axisAt N 2 ≠ x := by
    intro r
    have s := congrFun r 2
    exact z1 hn (by simpa [axisAt,w,z] using s)
  rw [temporal_trace U _ _ d,temporal_trace V _ _ d]
  simp only [YangMills.Wilson.energy,e y i n,k,e (y + axisAt N 2) i (fun b => f b.1)]


#print axioms single_I
#print axioms single_II
#print axioms single_III
#print axioms through_same
end Seam
end ObliqueWilson.Time.Staple.Radius

import RadiusRaisedCost

/-! Separate the last two rotations of the five-link average. Compare their residual weights to the unrotated weight. -/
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
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

variable (U : Field G N) (i j k u t : G.Carrier)
include per size
theorem initial_twists :
    residual B (Tube.twist U i j k u t) = residual B (Tube.twist U 1 1 1 u t) := by
  have f : singleAt 0 0 (Tube.twist U i j k u t) (Tube.twist U 1 j k u t) := by
    intro y m h
    by_cases e : m = 0
    · have a : y ≠ 0 := fun w => h ⟨w,e⟩
      simp [Tube.twist,turns,e,a]
    simp [Tube.twist,turns,e]
  have g : singleAt (axisAt N 0) 1 (Tube.twist U 1 j k u t) (Tube.twist U 1 1 k u t) := by
    intro y m h
    by_cases e : m = 1
    · have a : y ≠ axisAt N 0 := fun w => h ⟨w,e⟩
      simp [Tube.twist,turns,e,a]
    simp [Tube.twist,turns,e]
  have l : singleAt (axisAt N 1) 0 (Tube.twist U 1 1 k u t) (Tube.twist U 1 1 1 u t) := by
    intro y m h
    by_cases e : m = 0
    · have a : y ≠ axisAt N 1 := fun w => h ⟨w,e⟩
      simp [Tube.twist,turns,e,a]
    simp [Tube.twist,turns,e]
  rw [static_panel per size f (by simp),static_panel per size g (by simp),
    static_panel per size l (by simp)]

theorem final_twists :
    |residual B (Tube.twist U 1 1 1 u t) - residual B U| ≤ 24 := by
  let W := Tube.twist U 1 1 1 1 t
  have f : singleAt 0 1 (Tube.twist U 1 1 1 u t) W := by
    intro y m h
    by_cases e : m = 1
    · have a : y ≠ 0 := fun w => h ⟨w,e⟩
      simp [W,Tube.twist,turns,e,a]
    simp [W,Tube.twist,turns,e]
  have g : singleAt (axisAt N 2 + axisAt N 0) 1 W U := by
    intro y m h
    by_cases e : m = 1
    · have a : y ≠ axisAt N 2 + axisAt N 0 := fun w => h ⟨w,e⟩
      simp [W,Tube.twist,turns,e,a]
    simp [W,Tube.twist,turns,e]
  have d : ((axisAt N 2 + axisAt N 0 : Site N) 2).val = 1 := by
    simpa [axisAt] using ZMod.val_natCast_of_lt (n:=N) (show 1 < N by omega)
  exact (abs_sub_le _ (residual B W) _).trans
    ((add_le_add (fourth_cost per size f) (raised_cost per size d g)).trans (by norm_num))

include bp small in
theorem final_cost :
    |density β B (Tube.twist U 1 1 1 u t) - density β B U| ≤ 1/1024 * density β B U := by
  let W := Tube.twist U 1 1 1 u t
  let q := -β * (residual B W - residual B U)
  have h : |q| ≤ 1/2048 := by
    unfold q
    rw [abs_mul,abs_neg,abs_of_nonneg bp]
    exact (mul_le_mul_of_nonneg_left (final_twists per size U u t) bp).trans
      (by linarith only [small])
  have e : density β B W - density β B U = (Real.exp q - 1) * density β B U := by
    unfold density q
    rw [sub_mul,one_mul,← Real.exp_add]
    ring_nf
  rw [e,abs_mul,abs_of_pos (show 0 < density β B U from Real.exp_pos _)]
  apply mul_le_mul_of_nonneg_right _ (Real.exp_pos _).le
  linarith only [h,Real.abs_exp_sub_one_le (h.trans (by norm_num))]


#print axioms initial_twists
#print axioms final_twists
#print axioms final_cost
end Seam
end ObliqueWilson.Time.Staple.Radius

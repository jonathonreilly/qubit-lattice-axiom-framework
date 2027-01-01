import RadiusResidualAction

/-! The first three bottom rotations leave the residual action fixed. Rotating the fourth link costs at most two. -/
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

include per size
theorem static_panel (e : singleAt x a U V)
    (p : x = 0 ∧ a = 0 ∨ x = axisAt N 0 ∧ a = 1 ∨ x = axisAt N 1 ∧ a = 0) :
    residual B U = residual B V := by
  have hn : 4 ≤ N := by omega
  have l : (0:Fin 4) < 2 := by decide
  have m : (1:Fin 4) < 2 := by decide
  have z : (0 : Site N) 2 = 0 := rfl
  have d : axisAt N 0 2 = 0 := by simp [axisAt]
  have g : axisAt N 1 2 = 0 := by simp [axisAt]
  unfold residual panel
  rcases p with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · rw [through_same z l e hn d m (by simp),through_same z l e hn g l (by simp [unit_ne hn])]
    linarith only [core_change per size (by simp [origins]) z l e]
  · rw [through_same d m e hn z l (by simp),through_same d m e hn g l (by simp)]
    linarith only [core_change per size (by simp [origins]) d m e]
  rw [through_same g l e hn z l (by simp [Ne.symm (unit_ne hn 1)]),
    through_same g l e hn d m (by simp)]
  linarith only [core_change per size (by simp [origins]) g l e]

theorem fourth_cost (e : singleAt 0 1 U V) :
    |residual B U - residual B V| ≤ 2 := by
  have hn : 4 ≤ N := by omega
  have m : (1:Fin 4) < 2 := by decide
  have z : (0 : Site N) 2 = 0 := rfl
  have t : residual B U - residual B V = throughTime V 0 1 - throughTime U 0 1 := by
    unfold residual panel
    rw [through_same z m e hn z (by decide : (0:Fin 4) < 2) (by simp),
      through_same z m e hn (by simp [axisAt] : axisAt N 0 2 = 0) m (by simp [unit_ne hn]),
      through_same z m e hn (by simp [axisAt] : axisAt N 1 2 = 0) (by decide : (0:Fin 4) < 2) (by simp)]
    linarith only [core_change per size (by simp [origins]) z m e]
  rw [t]
  have b (W : Field G N) : |throughTime W 0 1| ≤ 1 := su_bound 2 (by decide) _
  exact (abs_sub _ _).trans ((add_le_add (b V) (b U)).trans (by norm_num))


#print axioms static_panel
#print axioms fourth_cost
end Seam
end ObliqueWilson.Time.Staple.Radius

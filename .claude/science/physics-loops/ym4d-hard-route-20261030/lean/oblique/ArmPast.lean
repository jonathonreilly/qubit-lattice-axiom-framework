import ArmResidual
import WilsonPlanePast
import WilsonPlaneInvariant

/-! Identify the past by reflecting a test of the upper arm.
Account for the shift of temporal links under reflection. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B) (L : Slab N) (l : L.a = 5) (op : L.opposed)

omit [NeZero N] in
theorem centered (r : ℕ) (f : Obs G N) :
    theta (r:ZMod N) (tr (Time.point r) f) = tr (Time.point r) (theta 0 f) := by
  ext U
  change f (Fold.move (Time.point r) (Time.reflect _ U)) =
    f (Time.reflect _ (Fold.move (Time.point r) U))
  apply congrArg f
  funext x i
  have a : rev (r:ZMod N) (Time.point r+x) = Time.point r+rev 0 x := by
    funext k
    by_cases h : k = 2 <;> simp [rev,Time.point,h]; ring
  simp only [Fold.move,Time.reflect,invert,perm,a]
  by_cases h : i = 2 <;> simp [h,add_sub_assoc]

include per l op

theorem past_site (x : Site N) (h : (x 2).val ≤ B) :
    L.around.has (Time.point 5+rev 0 x) := by
  have := L.right
  have := L.span
  unfold Slab.opposed at op
  rw [L.in_around,Information.shifted _ (by omega : 5 < N)]
  simp only [rev,↓reduceIte,zero_add,zero_sub]
  by_cases p : (x 2).val = 0
  · rw [show x 2 = 0 from ZMod.val_injective _ (p.trans ZMod.val_zero.symm),neg_zero,ZMod.val_zero]; split_ifs <;> omega
  rw [Wall.val_neg (show 0 < (x 2).val by omega)]
  split_ifs <;> omega

theorem past_edge (x : Site N) (h : (x 2).val < B) :
    L.around.has (Time.point 5+(rev 0 x-Pi.single 2 1)) := by
  have := L.right
  unfold Slab.opposed at op
  rw [L.in_around,Information.shifted _ (by omega : 5 < N)]
  simp only [Pi.sub_apply,Pi.single_eq_same,rev,↓reduceIte,zero_add,zero_sub,Wall.val_back]
  split_ifs <;> omega

theorem past {f : Obs G N} (h : Wall.reads B f) :
    L.around.reads (tr (Time.point 5) (theta 0 f)) := by
  intro U V
  apply h (Time.reflect 0 (Fold.move (Time.point 5) (L.around.join U V)))
    (Time.reflect 0 (Fold.move (Time.point 5) U))
  intro x i e
  have m (y : Site N) (r : L.around.has (Time.point 5+y)) :
      Fold.move (Time.point 5) (L.around.join U V) y = Fold.move (Time.point 5) U y := if_pos r
  by_cases hi : i = 2
  · have k : (x 2).val < B := e.resolve_right (fun t => t.2 hi)
    simp [Time.reflect,invert,perm,hi,m _ (past_edge per L l op x k)]
  have k : (x 2).val ≤ B := e.elim Nat.le_of_lt (fun t => t.1.le)
  simp [Time.reflect,invert,perm,hi,m _ (past_site per L l op x k)]

theorem lower (j : Fin 3) (i : Fin 4) (a : i ≠ 2) :
    L.around.reads (tr (Time.point 5) (corrected β j i N - signal β j i N)) := by
  have e : corrected β j i N - signal β j i N =
      theta 0 (corrected β j i N + signal β j i N) := by
    ext U
    exact (upper_rev β per j i a U).symm
  rw [e]
  exact past per L l op (f:=corrected β j i N + signal β j i N) (upper_reads β per j i a)

#print axioms centered
#print axioms past
#print axioms lower
end Arm
end ObliqueWilson.Time.Shear.Ward

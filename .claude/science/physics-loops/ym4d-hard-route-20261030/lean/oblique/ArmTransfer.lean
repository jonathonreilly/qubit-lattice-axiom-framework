import ArmFuture

/-! The part of the score minus the signal lying in the past
can be paired against a prediction. The signal reverses sign. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (L : Slab N) (l : L.a = 5) (op : L.opposed) {H : Obs G N}
  (k : Kept L.depth (tailMask 6) H)

include k in
theorem across {A : Obs G N} (h : L.around.reads A) :
    bil β A H = bil β A ((Information.both L).given ct β H) := by
  rw [← Smeared.two_walls L β H (future L k)]
  exact pair_project ct β _ _ h _

include l op k in
theorem reflected_norm (r : L.around.reads (theta ((5:ℕ):ZMod N) H)) :
    Q β ((Information.both L).given ct β H) = bil β H (theta ((5:ℕ):ZMod N) H) := by
  let D := Information.both L
  let X := D.given ct β H
  let z : ZMod N := (5:ℕ)
  have p : bil β X H = bil β X X := pair_project ct β D X (project_kept _ _ _ _ _) H
  have a : bil β X (theta z H) = bil β H (theta z X) :=
    adjoint ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β z X H
  rw [Columns.sym β H,across β L k r,Columns.sym]
  change bil β X X = bil β X (theta z H)
  rw [← p,a,show theta z X = X from even β L l op k,Columns.sym]

include l op k in
theorem odd_zero {P : Obs G N} (v : theta ((5:ℕ):ZMod N) P = -P) :
    bil β ((Information.both L).given ct β H) P = 0 := by
  let X := (Information.both L).given ct β H
  let z : ZMod N := (5:ℕ)
  have e : bil β (theta z X) (theta z P) = bil β X P :=
    Time.isometry ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β z X P
  rw [show theta z X = X from even β L l op k,show theta z P = -P from v,map_neg] at e
  change bil β X P = 0
  linarith only [e]

variable {B : ℕ} (per : N = 2*B) (j : Fin 3) (i : Fin 4) (a : i ≠ 2)
include per a in
theorem odd_signal : theta 0 (signal β j i N) = -signal β j i N := by
  ext U
  have v := upper_rev β per j i a U
  have w := upper_rev β per j i a (Time.reflect 0 U)
  rw [invol] at w
  change signal β j i N (Time.reflect 0 U) = -signal β j i N U
  linarith only [v,w]

include per a l op k in
theorem transfer (w : bil β H (tr (Time.point 5) (corrected β j i N)) = 0) :
    bil β H (tr (Time.point 5) (signal β j i N)) =
      -bil β ((Information.both L).given ct β H) (tr (Time.point 5) (corrected β j i N)) := by
  have e := across β L k (lower β per L l op j i a)
  rw [Columns.sym, Columns.sym β _ ((Information.both L).given ct β H),map_sub,map_sub,map_sub,
    w,odd_zero β L l op k (P:=tr (Time.point 5) (signal β j i N))
      (by rw [centered,odd_signal β per j i a,map_neg])] at e
  linarith only [e]

#print axioms across
#print axioms reflected_norm
#print axioms odd_zero
#print axioms odd_signal
#print axioms transfer
end Arm
end ObliqueWilson.Time.Shear.Ward

import ArmTransfer
import ArmPatch

/-! Pair a local corrected score with a general separated insertion.
Use the squared norm of the prediction and retain the option to
subtract what is predicted from the patch alone. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

def readout (A : Region N) (f : Obs G N) :=
  tr (-(Time.point 5)) (A.given ct β (tr (Time.point 5) f))

def localScore (s : ℕ) (j : Fin 3) (i : Fin 4) (N : ℕ) [NeZero N] :=
  readout β (Patch.patch N s) (corrected β j i N)

def gram (t : ℕ) (h : Obs G N) :=
  bil β (slide 2 (t:ZMod N) h) (theta 0 (slide 2 (t:ZMod N) h))

theorem undo (A : Region N) (f : Obs G N) :
    tr (Time.point 5) (readout β A f) = A.given ct β (tr (Time.point 5) f) := by
  rw [readout,← tr_add,add_neg_cancel,tr_zero]

theorem test_readout (A : Region N) (f h : Obs G N) :
    bil β h (readout β A f) =
      bil β (A.given ct β (tr (Time.point 5) h)) (tr (Time.point 5) f) := by
  rw [← Columns.invariant β (Time.point 5),undo,Columns.sym]
  have a (u v : Obs G N) : bil β (A.given ct β u) v =
      bil β (A.given ct β u) (A.given ct β v) := pair_project ct β _ _ (project_kept _ _ _ _ _) _
  rw [a,Columns.sym]
  exact (a _ _).symm

variable {B t : ℕ} (per : N = 2*B) (lo : 4 ≤ t) (hi : t+4 ≤ B)
  {h : Obs G N} (nh : near h)
  (L : Slab N) (l : L.a = 5) (op : L.opposed)
include per lo hi nh l op

theorem gram_eq :
    Q β ((Information.both L).given ct β (tr (Time.point 5) (slide 2 (t:ZMod N) h))) =
      gram β t h := by
  rw [reflected_norm β L l op (deep per lo hi nh L l op),centered,Columns.invariant]
  · rfl
  rw [centered]
  exact past per L l op (ahead per lo hi nh)

variable (j : Fin 3) (i : Fin 4) (a : i ≠ 2) (b : i ≠ 0)
include a b

theorem exact_score (bp : 0 ≤ β) :
    bil β (slide 2 (t:ZMod N) h) (signal β j i N) =
      -bil β (slide 2 (t:ZMod N) h) (readout β (Information.both L) (corrected β j i N)) := by
  rw [test_readout,← Columns.invariant β (Time.point 5) _ (signal β j i N)]
  apply transfer β L l op (deep per lo hi nh L l op) per j i a
  rw [Columns.invariant]
  exact away β per lo hi nh bp j i b

omit per lo hi nh op a b in
theorem nested_pair (s : ℕ) (H Z : Obs G N) :
    (-bil β ((Information.both L).given ct β H) Z +
      bil β H ((Patch.patch N s).given ct β Z))^2 =
      (bil β ((Information.both L).given ct β H) (Tangent.residue β L s Z))^2 := by
  let C := Patch.patch N s
  let D := Information.both L
  let Y := D.given ct β H
  have p : bil β Y Z = bil β Y (D.given ct β Z) :=
    pair_project ct β D Y (project_kept _ _ _ _ _) Z
  have m : bil β H (C.given ct β Z) = bil β Y (C.given ct β Z) := by
    rw [Columns.sym,Columns.sym β Y]
    exact pair_project ct β D _ (C.reads_mono D (Patch.contained _ L l) (project_kept _ _ _ _ Z)) H
  rw [Tangent.projected β L l,map_sub]
  change (-bil β Y Z + bil β H (C.given ct β Z))^2 =
    (bil β Y (D.given ct β Z) - bil β Y (C.given ct β Z))^2
  rw [p,m]
  ring

theorem individual (bp : 0 ≤ β) {s : ℕ} {K : ℝ}
    (bound : Q β (Tangent.residue β L s (tr (Time.point 5) (corrected β j i N))) ≤ K) :
    (bil β (slide 2 (t:ZMod N) h) (signal β j i N + localScore β s j i N))^2 ≤
      K * gram β t h := by
  let C := Patch.patch N s
  let D := Information.both L
  let H := tr (Time.point 5) (slide 2 (t:ZMod N) h)
  let Z := tr (Time.point 5) (corrected β j i N)
  let Y := D.given ct β H
  rw [map_add,exact_score β per lo hi nh L l op j i a b bp,test_readout,
    localScore,← Columns.invariant β (Time.point 5) _ (readout β C _),undo]
  change (-bil β Y Z + bil β H (C.given ct β Z))^2 ≤ _
  have d := nested_pair β L l s H Z
  have e : Q β Y = gram β t h := gram_eq β per lo hi nh L l op
  let X := Tangent.residue β L s Z
  have c : Q β X ≤ K := bound
  have w : bil β Y X ^ 2 ≤ Q β Y * Q β X := Orbit.cs β Y X
  rw [← e,mul_comm]
  exact d.trans_le (w.trans (mul_le_mul_of_nonneg_left c (nonneg β Y)))

theorem loss_bound (bp : 1 ≤ β) {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N) :
    (bil β (slide 2 (t:ZMod N) h) (signal β j i N + localScore β (2*q+3) j i N))^2 ≤
      cost β q * gram β t h :=
  individual β per lo hi nh L l op j i a b (by linarith)
    (corrected_bound β j i a b L l bp op large fit)

#print axioms test_readout
#print axioms gram_eq
#print axioms exact_score
#print axioms loss_bound
end Arm
end ObliqueWilson.Time.Shear.Ward

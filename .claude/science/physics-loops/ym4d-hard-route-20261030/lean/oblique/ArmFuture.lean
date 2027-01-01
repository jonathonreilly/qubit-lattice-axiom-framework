import ArmPast

/-! Translate a three-plane test into the interior. The two-wall
prediction is fixed by reflection, even for a gauge-dependent test. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B t : ℕ} (per : N = 2*B) (lo : 4 ≤ t) (hi : t+4 ≤ B)
  {h : Obs G N} (nh : near h)

include per lo hi

omit [NeZero N] in
theorem position (x : Site N) (hx : x 2 = -1 ∨ x 2 = 0 ∨ x 2 = 1) :
    3 ≤ ((Time.point t+x : Site N) 2).val ∧ ((Time.point t+x : Site N) 2).val + 3 ≤ B := by
  simp only [Time.point,Pi.add_apply,Pi.single_eq_same]
  rcases hx with e|e|e
  · rw [e,← sub_eq_add_neg,← Nat.cast_one (R:=ZMod N),← Nat.cast_sub (by omega : 1 ≤ t),
      ZMod.val_natCast_of_lt (by omega)]
    omega
  · rw [e,add_zero,ZMod.val_natCast_of_lt (by omega)]
    omega
  rw [e,← Nat.cast_one (R:=ZMod N),← Nat.cast_add,ZMod.val_natCast_of_lt (by omega)]
  omega

include nh

omit [NeZero N] in
theorem ahead : Wall.reads B (slide 2 (t:ZMod N) h) := by
  intro U V e
  apply nh (Fold.move (Time.point t) U) (Fold.move (Time.point t) V)
  intro x hx
  funext i
  have a := position per lo hi x hx
  exact e _ i (Or.inl (show ((Time.point t+x : Site N) 2).val < B by omega))

theorem away (bp : 0 ≤ β) (j : Fin 3) (i : Fin 4) (b : i ≠ 0) :
    bil β (slide 2 (t:ZMod N) h) (corrected β j i N) = 0 := by
  apply orthogonal β j i (by omega) bp b
  intro u s U
  apply nh (Fold.move (Time.point t) _) (Fold.move (Time.point t) _)
  intro x hx
  have ne : Time.point t + x ≠ 0 := by
    intro e
    have v := (position per lo hi x hx).1
    rw [e] at v
    simp at v
  funext k
  simp [Fold.move,act,changeLinks,ne]

variable (L : Slab N) (l : L.a = 5) (op : L.opposed)
include l op

theorem deep :
    Kept L.depth (tailMask 6) (tr (Time.point 5) (slide 2 (t:ZMod N) h)) := by
  intro U V
  apply nh (Fold.move (Time.point t) (Fold.move (Time.point 5) _))
    (Fold.move (Time.point t) (Fold.move (Time.point 5) _))
  intro x hx
  have a := position per lo hi x hx
  have k : 6 ≤ L.depth.r (Time.point 5+(Time.point t+x)) := by
    change 6 ≤ L.level _
    rw [Information.shifted _ (by omega : 5 < N)]
    unfold Slab.opposed at op
    unfold Slab.level
    split_ifs <;> omega
  simp [Fold.move,sew,tailMask,k]

omit per lo hi nh l op in
theorem future {H : Obs G N} (k : Kept L.depth (tailMask 6) H) :
    Cylinder.forward L H := by
  intro U V eq
  apply Band.same_kept _ k
  intro x a
  apply eq
  change 3 ≤ L.depth.r x
  simp only [tailMask,decide_eq_true_eq] at a
  omega

omit per lo hi nh in
theorem even {H : Obs G N} (k : Kept L.depth (tailMask 6) H) :
    theta ((5:ℕ):ZMod N) ((Information.both L).given ct β H) =
      (Information.both L).given ct β H := by
  let D := Information.both L
  let X := D.given ct β H
  have inv : Band.invariant X := by
    apply Band.projected_invariant L.depth ct (su_cyclic 2 (by decide)) β
      (E:=Split.wall) _ k
    intro i j a b
    simp only [Split.wall,tailMask,decide_eq_true_eq] at a b
    unfold Nat.dist
    omega
  change theta _ X = X
  ext U
  have f := Cylinder.reflected L β op D (fun _ z => z) X inv U
  rw [l,Cylinder.self_given β D X (project_kept _ _ _ _ _)] at f
  exact f

#print axioms position
#print axioms ahead
#print axioms away
#print axioms deep
#print axioms future
#print axioms even
end Arm
end ObliqueWilson.Time.Shear.Ward

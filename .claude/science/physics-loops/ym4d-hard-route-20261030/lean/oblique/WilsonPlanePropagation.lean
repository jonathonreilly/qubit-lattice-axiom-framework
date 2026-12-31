import WilsonPlaneAct

/-! A single bound valid up to and including the near wall. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Split
variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ)
  (r : Fin 4 → G.Carrier) (x : Site N) (f : Obs G N)

theorem untouched (k : ¬(both L).has x) (h : (both L).reads f) (U : Field G N) :
    f (changeLinks r x U) = f U := by
  apply Band.same_kept _ h
  intro y hy
  have d : y ≠ x := by rintro rfl; exact k hy
  exact (Junction.fixed r x U y d).symm

theorem inside (k : ¬(both L).has x) (h : forward L f) :
    (both L).given ct β (sendUp L β r x f) = (both L).given ct β f := by
  rw [send_predict L β r x f h]
  ext U
  have a := untouched L r x (path L.depth β ct true) k (marginal_kept _ _ _) U
  have b := untouched L r x ((both L).given ct β f) k (project_kept _ _ _ _ _) U
  simp only [act,wallRatio,moved,ContinuousMap.mul_apply,ContinuousMap.coe_mk,a,b,
    div_self (path_pos L.depth β ct true U).ne',one_mul]

theorem propagation (h : forward L f) (l : L.a = 5) (op : L.opposed)
    (hi : (x 2).val < L.b) {D M : ℝ} (dp : 0 ≤ D) (a : errorAt ct β r N 2 ≤ D)
    (b : ∀ U, |f U| ≤ M) :
    extra L β (sendUp L β r x f) ≤ 2*extra L β f + 2*(M^2*D) := by
  let g := (Strip.one N 5).given ct β f
  have kg : (Strip.one N 5).reads g := project_kept _ _ _ _ _
  by_cases k : (both L).has x
  · have e : (x 2).val = 5 := ((at_both L x).mp k).resolve_right hi.ne |>.trans l
    have s := su_symm 2 (by decide)
    have cy := su_cyclic 2 (by decide)
    refine (test_le L β l _ _ (step_read ct β L r x kg)).trans ?_
    rw [send_predict L β r x f h]
    have t := add_move ct β L r x l op s cy e ((both L).given ct β f) g
      (project_kept _ _ _ _ _) kg (given_abs ct β _ f b)
    rw [identify ct β r x s cy L l op e] at t
    exact t.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left a (sq_nonneg _)) (by norm_num)))
  refine (test_le L β l _ g kg).trans ?_
  rw [inside L β r x f k h]
  change extra L β f ≤ _
  have z : 0 ≤ extra L β f := (Wave.square (law G N β)).pos _
  linarith only [z,mul_nonneg (sq_nonneg M) dp]

#print axioms untouched
#print axioms inside
#print axioms propagation
end ObliqueWilson.Time.Cylinder

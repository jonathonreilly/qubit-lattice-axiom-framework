import WilsonPlaneCommon

/-! Propagate an insertion through a change of variables. The
predictor uses only the specified patch of the near wall. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ} [NeZero N]

variable (L : Slab N) (l : L.a = 5) (op : L.opposed) (β : ℝ)
  (r : Fin 4 → G.Carrier) (x : Site N) (q : ℕ)

def err (L : Slab N) (β : ℝ) (q : ℕ) (f : Obs G N) :=
  energyOf β (Tangent.residue β L (3*q+3) f)

theorem err_nn (f : Obs G N) : 0 ≤ err L β q f := (Wave.square (law G N β)).pos _

theorem from_trial (f g : Obs G N) (kg : (window N q).reads g) :
    err L β q f ≤ energyOf β ((both L).given ct β f - g) :=
  Time.optimal ct β _ _ _ _ kg

include l op in
theorem send_bound (f : Obs G N) (h : forward L f)
    (hi : (x 2).val < L.b) {D M : ℝ} (dp : 0 ≤ D)
    (a : (x 2).val = 5 → discarded ct β r x L (window N q) ≤ D)
    (b : ∀ U, |f U| ≤ M) :
    err L β q (sendUp L β r x f) ≤ 2*err L β q f + 2*(M^2*D) := by
  let A := window N q
  let u := (both L).given ct β f
  let g := A.given ct β u
  have kg : A.reads g := project_kept _ _ _ _ _
  by_cases k : (both L).has x
  · have e : (x 2).val = 5 := ((at_both L x).mp k).resolve_right hi.ne |>.trans l
    let z := wallRatio ct β r x L
    let v := A.given ct β z * moved r x g
    have kv : A.reads v := Strip.product (project_kept _ _ _ _ _) (keep_move r x _ kg)
    refine (from_trial L β q _ _ kv).trans ?_
    have p : (both L).reads (u-g) := Diagram.sub_reads (project_kept _ _ _ _ _)
      (A.reads_mono _ (contained _ L l) kg)
    have t : (both L).given ct β (sendUp L β r x f) - v =
        Junction.act ct β L r x (u-g) + (z - A.given ct β z)*moved r x g := by
      rw [send_predict L β r x f h]
      ext U
      simp only [v,z,Junction.act,moved,ContinuousMap.mul_apply,ContinuousMap.sub_apply,
        ContinuousMap.add_apply,ContinuousMap.coe_mk,u]
      ring
    rw [t]
    refine (SlabEnergy.triangle ct β _ _).trans ?_
    rw [Junction.isometry ct β L r x k op (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) _ p]
    have bd : ∀ U, |g U| ≤ M := given_abs ct β A _ (given_abs ct β _ _ b)
    change 2*energyOf β (u-g) + 2*energyOf β ((z - A.given ct β z)*moved r x g) ≤
      2*energyOf β (u-g) + 2*(M^2*D)
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_left
      ((Junction.multiply ct β (z - A.given ct β z) (moved r x g) (a:=M) (fun U => bd (changeLinks r x U))).trans
        (mul_le_mul_of_nonneg_left (a e) (sq_nonneg M))) (by norm_num))
  refine (from_trial L β q _ _ kg).trans ?_
  rw [inside L β r x f k h]
  change err L β q f ≤ _
  linarith only [err_nn L β q f,mul_nonneg (sq_nonneg M) dp]

#print axioms from_trial
#print axioms send_bound
end ObliqueWilson.Time.LocalTrial

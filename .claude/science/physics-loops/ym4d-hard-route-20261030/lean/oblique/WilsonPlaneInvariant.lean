import WilsonPlaneCylinder

/-! Projection of a gauge-invariant observable on either boundary
set only reads spatial links. Reflection fixes the prediction. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact
open Curvature
variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ)
variable (op : L.opposed) (B : Region N) (sub : B.sub (both L))
  (f : Obs G N) (fg : Band.invariant f)
include sub fg

theorem remove_temporal {U V : Field G N}
    (h : ∀ x, L.depth.r x = 3 → ∀ j : Fin 4, j ≠ 2 → U x j = V x j) :
    B.given ct β f U = B.given ct β f V := by
  let g := fun y : Site N =>
    let x := y - Pi.single 2 1
    if L.depth.r x = 3 then (V x 2)⁻¹ * U x 2 else 1
  have w (x : Site N) (hx : L.depth.r x = 3) : g x = 1 := by
    simp only [g,L.disjoint x hx,↓reduceIte]
  have e : B.given ct β f (Fold.gauge g U) = B.given ct β f U :=
    Band.project_gauge B.d ct (su_cyclic 2 (by decide)) β B.k g (fg g) U
  rw [← e]
  apply Band.same_kept _ (project_kept _ _ _ _ _)
  intro x a
  have hx := (L.wall x).mpr ((at_both L x).mp (sub x a))
  funext j
  simp only [Fold.gauge,w x hx,one_mul]
  by_cases hj : j = 2
  · subst j
    have k : g (x + Pi.single 2 1) = (V x 2)⁻¹ * U x 2 := by
      simp only [g,add_sub_cancel_right,hx,↓reduceIte]
    rw [k]
    group
  have k : L.depth.r (x + Pi.single j 1) = 3 := by
    apply (L.wall _).mpr
    simpa [Ne.symm hj] using (L.wall x).mp hx
  rw [w _ k,inv_one,mul_one,h x hx j hj]

include op

theorem reflected (U : Field G N) :
    B.given ct β f (Time.reflect (L.a : ZMod N) U) = B.given ct β f U := by
  apply remove_temporal L β B sub f fg
  intro x hx i hi
  simp [Time.reflect,invert,perm,hi,L.mirror_wall op x hx]

theorem mirror_test (g : Obs G N) (eq : ∀ U, f (Time.reflect (L.a : ZMod N) U) = g U) :
    energyOf β (B.given ct β f) = test (law G N β) (B.given ct β f) (B.given ct β g) := by
  let y := B.given ct β f
  have a : B.reads y := project_kept _ _ _ _ _
  change test (law G N β) y (B.given ct β f) = _
  rw [Region.given,project_test _ _ ct β f _ a,project_test _ _ ct β g _ a]
  change (∫ U, f U * y U ∂law G N β) = ∫ U, g U * y U ∂law G N β
  rw [← integral_rev (L.a : ZMod N) ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β
    (fun U => f U * y U)]
  simp only [eq,y,reflected L β op B sub f fg]

#print axioms remove_temporal
#print axioms reflected
#print axioms mirror_test
end ObliqueWilson.Time.Cylinder

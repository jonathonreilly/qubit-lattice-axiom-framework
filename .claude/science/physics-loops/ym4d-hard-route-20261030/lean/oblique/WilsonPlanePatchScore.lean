import WilsonPlaneZeroPatch

/-! Translate and reflect the loss of the finite-window trial.
The full comparison value contains only Wilson correlations. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ} [NeZero N]
open Curvature

variable (L : Slab N) (β : ℝ) (l : L.a = 5) (op : L.opposed) (q : ℕ)

include l op in
theorem reflect_err (x y : Site N) :
    err L β q (contrastAt x y) =
      err L β q (contrastAt (rev (L.a : ZMod N) x) (rev (L.a : ZMod N) y)) := by
  let u := contrastAt x y
  let v := contrastAt (rev (L.a : ZMod N) x) (rev (L.a : ZMod N) y)
  have e (U) : u (Time.reflect (L.a : ZMod N) U) = v U := by
    simp only [u,v,contrastAt,ContinuousMap.coe_mk,mark_rev _ (su_symm 2 (by decide))
      (su_cyclic 2 (by decide))]
  have a (B) (h : Region.sub B (both L)) :=
    equal_norms L β op B h u v (Cylinder.invariant _ _) (Cylinder.invariant _ _) e
  change err L β q u = err L β q v
  simp only [err,Tangent.projected β L l,two_norms β _ _ (contained _ L l),
    a _ (fun _ z => z),a _ (contained _ L l)]

variable {H a b : ℕ} (per : N = 2*H) (u : Ready H a) (v : Ready H b)

include l op per u v in
theorem score_loss (m : L.b = 5+H) :
    corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) -
      evidence β (trialAt β N q a b) a b =
    err L β q (contrastAt (Time.point (5+a)) (Time.point (5+b))) := by
  have := L.right
  have h (z) : (ends N H).has z ↔ (both L).has (Time.point 5 + z) := by
    rw [at_ends,at_both,l,m,offset z H (by omega),offset z 0 (by omega)]
  have k : (zeroPatch N q).sub (ends N H) := fun y e =>
    (at_ends y).mpr (Or.inl ((member _ _).mp e).1)
  let x := -Time.point (N:=N) a
  let y := -Time.point (N:=N) b
  let z := Time.point (N:=N) 5
  have d : difference ct N a b = contrastAt x y := by ext U; rfl
  rw [captured,← ends_norm β per u v,trialAt,← two_norms β _ _ k,d]
  have s : energyOf β ((ends N H).given ct β (contrastAt x y) -
      (zeroPatch N q).given ct β (contrastAt x y)) =
      err L β q (contrastAt (z+x) (z+y)) := by
    rw [err,Tangent.projected β L l]
    change _ = energyOf β (_ - (window N q).given ct β (contrastAt (z+x) (z+y)))
    rw [energyOf,← translate_int z ct β]
    simp only [z,ContinuousMap.sub_apply,shift_given β _ _ h,
      shift_given β _ _ (reposition q (by omega : 5 < N))]
    rfl
  rw [s,reflect_err L β l op q,l]
  simp only [x,y,z,mirror_shift]

#print axioms reflect_err
#print axioms score_loss
end ObliqueWilson.Time.LocalTrial

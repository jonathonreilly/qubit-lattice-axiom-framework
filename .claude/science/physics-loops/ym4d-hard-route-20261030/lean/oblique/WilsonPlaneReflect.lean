import WilsonPlaneInvariant

/-! The prediction losses for a mark difference agree on the two
sides of the near plane, with the full periodic Wilson law. -/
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
variable (l : L.a = 5) (op : L.opposed)

theorem two_norms (A B : Region N) (sub : A.sub B) (f : Obs G N) :
    energyOf β (B.given ct β f - A.given ct β f) =
      energyOf β (B.given ct β f) - energyOf β (A.given ct β f) := by
  have h := Time.loss ct β A.d A.k (B.given ct β f)
  rw [← Region.given,through β A B sub] at h
  exact h

include op in
theorem equal_norms (B : Region N) (sub : B.sub (both L)) (f g : Obs G N)
    (hf : Band.invariant f) (hg : Band.invariant g)
    (e : ∀ U, f (Time.reflect (L.a : ZMod N) U) = g U) :
    energyOf β (B.given ct β f) = energyOf β (B.given ct β g) := by
  have b (U) : g (Time.reflect (L.a : ZMod N) U) = f U := by rw [← e,invol]
  rw [mirror_test L β op B sub f hf g e,mirror_test L β op B sub g hg f b,symmetry]

def contrastAt (x y : Site N) : Obs G N :=
  ⟨fun U => mark G x U - mark G y U,(mark_cont ct x).sub (mark_cont ct y)⟩

omit [NeZero N] in
theorem invariant (x y : Site N) : Band.invariant (contrastAt x y) := by
  intro h U
  simp only [contrastAt,ContinuousMap.coe_mk,mark,sides,atCorner,gauge_face (su_cyclic 2 (by decide))]

include op l in
theorem flip (x y : Site N) :
    extra L β (contrastAt x y) =
      extra L β (contrastAt (rev (L.a : ZMod N) x) (rev (L.a : ZMod N) y)) := by
  let u := contrastAt x y
  let v := contrastAt (rev (L.a : ZMod N) x) (rev (L.a : ZMod N) y)
  have e (U) : u (Time.reflect (L.a : ZMod N) U) = v U := by
    simp only [u,v,contrastAt,ContinuousMap.coe_mk,mark_rev _ (su_symm 2 (by decide))
      (su_cyclic 2 (by decide))]
  have a (B) (h : Region.sub B (both L)) :=
    equal_norms L β op B h u v (invariant _ _) (invariant _ _) e
  change energyOf β ((both L).given ct β u - (Strip.one N 5).given ct β u) =
    energyOf β ((both L).given ct β v - (Strip.one N 5).given ct β v)
  rw [two_norms β _ _ (one_in L l),two_norms β _ _ (one_in L l),
    a _ (fun _ z => z),a _ (one_in L l)]

#print axioms two_norms
#print axioms equal_norms
#print axioms flip
end ObliqueWilson.Time.Cylinder

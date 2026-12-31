import WilsonPlaneAverage

/-! The one-wall projection factors through the two-wall projection.
Use this to handle a time link without comparing two integrals again. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ) (l : L.a = 5)
  {S : Finset (Link N)} {R : Reader ℝ} {f : Obs G N}

def extra (f : Obs G N) := energyOf β (remainder ct β L f)

theorem through (A B : Region N) (h : A.sub B) (f : Obs G N) :
    A.given ct β (B.given ct β f) = A.given ct β f := by
  let w : Obs G N := ⟨weight β,weight_cont ct β⟩
  have a : B.avg (w*B.given ct β f) = B.avg (w*f) := by
    rw [B.extract _ _ (project_kept _ _ _ _ _)]
    ext U
    change B.density ct β U * (B.avg (w*f) U / B.density ct β U) = _
    exact mul_div_cancel₀ _ (B.pos ct β U).ne'
  ext U
  change A.avg (w*B.given ct β f) U / A.density ct β U = A.avg (w*f) U / A.density ct β U
  rw [← A.tower B h,a,A.tower B h]

include l

theorem test_le (f g : Obs G N) (hg : (Strip.one N 5).reads g) :
    extra L β f ≤ energyOf β ((both L).given ct β f - g) := by
  have e := optimal ct β (Strip.one N 5).d (Strip.one N 5).k ((both L).given ct β f) g hg
  rw [← Region.given,through β _ _ (one_in L l)] at e
  exact e

theorem last_time (x : Site N) (hx : 5 < (x 2).val) (fit : (x 2).val+1 < L.b)
    (a : R.uses S f) (last : ∀ y ∈ S, (y.1 2).val ≤ (x 2).val) :
    ∃ g : Obs G N, (R.openAt.post meanLink).uses (S.erase (x,2)) g ∧
      extra L β f = extra L β g := by
  obtain ⟨v,k,e⟩ := expose a (x,2)
  let g : Obs G N := ⟨fun U => meanLink (v U),meanLink.continuous.comp k.cont⟩
  have := L.right
  have b : (both L).given ct β f = (both L).given ct β g := by
    refine average_keep _ β x a last (by omega) ?_ v k.cont e
    intro y hy
    rw [at_both] at hy
    omega
  have eq : (Strip.one N 5).given ct β f = (Strip.one N 5).given ct β g := by
    rw [← through β _ _ (one_in L l) f,b,through β _ _ (one_in L l)]
  refine ⟨g,k.post meanLink,?_⟩
  rw [extra,extra,remainder,LinearMap.sub_apply,LinearMap.sub_apply,b,eq]

#print axioms through
#print axioms test_le
#print axioms last_time
end ObliqueWilson.Time.Cylinder

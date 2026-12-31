import WilsonPlaneReplace

/-! Removing one link costs no additional slots. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} {S : Finset (Link N)} {R : Reader ℝ} {f : Field G N → ℝ}

theorem replace_self (x : Link N) (U : Field G N) : replace x U (fetch x U) = U := by
  funext y j
  unfold replace
  by_cases e : (y,j) = x
  · subst x; simp [fetch]
  simp [e]

theorem expose (h : R.uses S f) (x : Link N) :
    ∃ g : Field G N → C(SU,ℝ), R.openAt.uses (S.erase x) g ∧
      ∀ U y, g U y = f (replace x U y) := by
  obtain ⟨p,u,r,e⟩ := h
  have a (i) : ∃ (b : Bool) (v : Field G N → SU), raw (S.erase x) v ∧
      ∀ U y, u i (replace x U y) = selectAll b y (v U) := by
    rcases r i with ⟨c,d⟩|⟨z,m,d⟩
    · exact ⟨false,u i,Or.inl ⟨c,d⟩,fun U y => (d _).trans (d U).symm⟩
    by_cases q : z=x
    · subst z
      exact ⟨true,fun _ => 1,Or.inl ⟨1,fun _ => rfl⟩,fun U y => by
        rw [d]; simp [fetch,replace,selectAll]⟩
    exact ⟨false,u i,Or.inr ⟨z,mem_erase.mpr ⟨q,m⟩,d⟩,fun U y => by
      rw [d,d]; simp [fetch,replace,selectAll,q]; rfl⟩
  choose b v s l using a
  refine ⟨fun U => R.openAt.expr ((p,b),fun i => v i U),⟨(p,b),v,s,fun _ => rfl⟩,?_⟩
  intro U y
  exact ((e _).trans (congrArg (fun w => R.expr (p,w)) (funext fun i => l i U y))).symm

#print axioms replace_self
#print axioms expose
end ObliqueWilson.Time.Cylinder

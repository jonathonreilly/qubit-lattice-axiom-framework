import WilsonPlaneSolve

/-! Transfer uniform approximation to a single list of coefficient
expressions. All the parameters are fixed before choosing the box. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact


def coefficients (R : Reader C(SU,ℝ)) (c : C(R.P × (R.I → SU),ℝ)) : Reader ℝ where
  I := R.I
  P := R.P
  expr := c

variable (β : ℝ) {ε : ℝ} (R : Reader C(SU,ℝ)) {ι : Type} [Fintype ι]
  (r : ι → SU) (A : ι → Reader ℝ)

def expands (ε : ℝ) := ∀ {N : ℕ} (S : Finset (Link N)) (f : Field G N → C(SU,ℝ)),
  R.uses S f → ∃ g : ι → Obs G N, (∀ j, (A j).uses S (g j)) ∧
    ∀ U y, |f U y - ∑ j, g j U * TraceApprox.shifted β (r j) y| ≤ ε

theorem expansion (bp : 0 < β) (ep : 0 < ε) :
    ∃ (ι : Type) (_ : Fintype ι) (r : ι → SU) (A : ι → Reader ℝ),
      expands β R r A ε := by
  let F : C((R.P × (R.I → SU)) × SU,ℝ) := ⟨fun z => R.expr z.1 z.2,
    continuous_eval.comp ((R.expr.continuous.comp continuous_fst).prodMk continuous_snd)⟩
  obtain ⟨ι,a,u,c,h⟩ := TraceApprox.universal β bp F ep
  refine ⟨ι,a,u,fun j => coefficients R (c j),?_⟩
  rintro N S f ⟨p,v,w,d⟩
  let b := fun (U : Field G N) => (p,fun i => v i U)
  have z : Continuous b := continuous_const.prodMk (continuous_pi (fun i => (w i).cont))
  refine ⟨fun j => ⟨fun U => c j (b U),(c j).continuous.comp z⟩,
    fun j => ⟨p,v,w,fun _ => rfl⟩,fun U y => ?_⟩
  rw [d]
  exact h (b U) y

def combineReader (A : Reader ℝ) :=
  ((A.pair (priceReader β)).post (⟨fun z => z.1*z.2,by fun_prop⟩ : C(ℝ × ℝ,ℝ))).turn

theorem undo_move {N : ℕ} (v : Fin 4 → G.Carrier) (x : Site N) (U : Field G N) :
    changeLinks v⁻¹ x (changeLinks v x U) = U := by
  funext y i
  by_cases h : y=x <;> simp [changeLinks,h]

#print axioms expansion
#print axioms undo_move
end ObliqueWilson.Time.Cylinder

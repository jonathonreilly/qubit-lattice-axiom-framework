import WilsonPlaneControl

/-! Loss of a uniformly approximated finite sum. Each term may
use a different reader, determined before taking the limit. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Filter
variable (β : ℝ) (bp : 0 < β) {t k : ℕ}
variable {ι : Type} [Fintype ι]

theorem error_budget (ι : Type) [Fintype ι] {ε a : ℝ} (ep : 0 < ε)
    (small : 8*a^2 ≤ ε/2) :
    ∃ D : ℝ, 0 < D ∧ 8*a^2 + 2*Junction.bill (fun _ : ι => 1) 1*D ≤ ε := by
  let M := Junction.bill (fun _ : ι => 1) 1
  have z : 0 ≤ M := by unfold M Junction.bill; simp; positivity
  let D := ε / (4*(M+1))
  have p : 0 < D := by unfold D; positivity
  have e : D * (4*(M+1)) = ε := div_mul_cancel₀ _ (by positivity)
  refine ⟨D,p,?_⟩
  change 8*a^2 + 2*M*D ≤ _
  linarith only [e,p,small]

include bp in
theorem sum_step (h : control β t k) (A : ι → Reader ℝ)
    {ε a : ℝ} (ep : 0 < ε) (small : 8*a^2 ≤ ε/2) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
      ∀ L : Slab N, L.a = 5 → L.opposed → t+1 < L.b →
      ∀ S, Level t k S → ∀ w : ι → Obs G N, (∀ j, (A j).uses S (w j)) →
      ∀ x : Site N, (x 2).val < L.b → ∀ r : ι → Fin 4 → G.Carrier,
      ∀ f : Obs G N, (∀ U, |f U - ∑ j, sendUp L β (r j) x (w j) U| ≤ a) →
        extra L β f ≤ ε := by
  obtain ⟨D,p,b⟩ := error_budget ι ep small
  filter_upwards [eventually_all.mpr (fun j => one_more β bp h (A j) p)] with q v
  intro N _ per L l op fit S s w d x e r f g
  refine (combination ct β L (fun _ : ι => 1) (fun j => sendUp L β (r j) x (w j)) f
    (ε:=a) (M:=1) (D:=D) ?_ ?_).trans b
  · intro j
    rw [one_pow,one_mul]
    exact v j per L l op fit S s (w j) (d j) x e (r j)
  intro U
  simpa only [one_smul,ContinuousMap.sum_apply] using g U

#print axioms error_budget
#print axioms sum_step
end ObliqueWilson.Time.Cylinder

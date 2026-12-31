import WilsonSliceSusTensor

/-!
Group the centered source by its face directions. Each resulting
field is a translate of a single centered energy at the origin.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

abbrev Dir := {ij : Fin 4 × Fin 4 // ij.1 < ij.2}
def bind (a : Dir) (x : Site N) : Face N := ⟨(x,a.val),a.property⟩

def axes : List (Fin 4) := [2,0,1,3]
def seed (N : ℕ) [NeZero N] (a : Dir) := Curvature.centered (N:=N) β (bind a 0)
def src (b : Face N → ℝ) := ∑ p, b p • Curvature.centered β p
def arm (b : Face N → ℝ) (a : Dir) (x : Site N) := b (bind a x)
def cost (β : ℝ) (N : ℕ) [NeZero N] (B : ℕ) :=
  (Fintype.card Dir : ℝ) * ∑ a, budget β B axes (seed β N a)

theorem translate_seed (a : Dir) (x : Site N) :
    tr x (seed β N a) = Curvature.centered β (bind a x) := by
  have l : tr x (Response.face (bind a 0)) = Response.face (bind a x) := by
    rw [tr_face]
    simp [addSite,bind]
  have e : (∫ U, Response.face (bind a x) U ∂law G N β) =
      ∫ U, Response.face (bind a 0) U ∂law G N β := by
    rw [← l]
    simp_rw [apply_tr]
    exact translate_int x ct β (fun U => Response.face (bind a 0) U)
  rw [seed,Curvature.centered,map_sub,l,Curvature.centered,e]
  rfl

theorem directions {M : Type*} [AddCommMonoid M] (u : Face N → M) :
    (∑ p, u p) = ∑ a : Dir, ∑ x, u (bind a x) := by
  let e : Dir × Site N ≃ Face N :=
    ⟨fun t => bind t.1 t.2,fun p => (⟨p.val.2,p.property⟩,p.val.1),fun _ => rfl,fun _ => rfl⟩
  rw [← Equiv.sum_comp e u,Fintype.sum_prod_type]
  rfl

theorem break_up (b : Face N → ℝ) : src β b = ∑ a, expand (arm b a) (seed β N a) := by
  rw [src,directions]
  simp only [expand,arm,translate_seed]

theorem single_bound {B : ℕ} (per : N = 2*B) (a : Dir) (c : Site N → ℝ) :
    Q β (expand c (seed β N a)) ≤ budget β B axes (seed β N a) * norm2 c := by
  apply tensor β per (by decide)
  · exact fun j _ => ⟨_,fits_plaquette β (bind a 0) j rfl⟩
  intro x _ j hj
  exfalso
  apply hj
  fin_cases j <;> decide

theorem budget_nn (js : List (Fin 4)) (f : Obs G N) (B : ℕ) : 0 ≤ budget β B js f := by
  induction js generalizing f with
  | nil => exact nonneg β f
  | cons j js ih =>
    rw [budget]
    have := ih f
    have := ih (pile B j f)
    positivity

theorem cost_nn (N : ℕ) [NeZero N] (B : ℕ) : 0 ≤ cost β N B :=
  mul_nonneg (Nat.cast_nonneg _) (sum_nonneg fun _ _ => budget_nn β _ _ _)

#print axioms translate_seed
#print axioms break_up
#print axioms single_bound
#print axioms cost_nn

end ObliqueWilson.Time.Columns

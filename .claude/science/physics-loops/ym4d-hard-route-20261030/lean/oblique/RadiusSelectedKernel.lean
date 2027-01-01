import RadiusMomentPrice

/-! Remove an arbitrary set of coordinates from the fixed seam. The residual kernel retains both halves and all other crossings. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

abbrev Slots (N : ℕ) := Finset (Face N × Fin 4)
variable {B : ℕ}

def selected (B : ℕ) (s : Slots N) (i : Face N × Fin 4) : Fn N :=
  if i ∈ s then X B i else fun _ => 0

def twoSides (β : ℝ) (B : ℕ) : Fn N := fun U =>
  Real.exp (-β * half B U) * Real.exp (-β * half B (J U))

def reduced (β : ℝ) (B : ℕ) (s : Slots N) :=
  Seam.extend β (selected B sᶜ) (twoSides β B)

theorem coupling_add (B : ℕ) (s : Slots N) (U : Field G N) :
    coupling (selected B s) U + coupling (selected B sᶜ) U = coupling (X B) U := by
  unfold coupling
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  by_cases h : i ∈ s <;> simp [selected,h]

theorem selected_upper (per : N = 2*B) (s : Slots N) (i) :
    Upper B (selected B s i) := by
  unfold selected
  split
  · exact ⟨X_cont B i,X_reads per i⟩
  exact ⟨continuous_const,fun _ _ _ => rfl⟩

theorem sides_rp (per : N = 2*B) : RP B (twoSides (N:=N) β B) := by
  let H : Fn N := fun U => Real.exp (-β * half B U)
  have c : Continuous H := Real.continuous_exp.comp (continuous_const.mul (part_cont B))
  have h : reads B H := by intro U V e; simp only [H,part_reads B U V e]
  refine ⟨c.mul (c.comp J_cont),?_,?_⟩
  · intro U
    simp only [twoSides,twice]
    exact mul_comm _ _
  intro F a
  let A := fun U => H U * F U
  have w (U) : twoSides β B U * (F U * F (J U)) = A U * A (J U) := by
    unfold twoSides A H
    ring
  unfold energy
  simp_rw [w]
  rw [squared per (prod_reads h a.h) (c.mul a.c)]
  exact sq_nonneg _

theorem reduced_rp (per : N = 2*B) (bp : 0 ≤ β) (s : Slots N) :
    RP B (reduced β B s) :=
  extend_rp β _ (selected_upper per sᶜ) (sides_rp β per) bp

theorem restore (per : N = 2*B) (s : Slots N) :
    Seam.extend β (selected B s) (reduced β B s) =
      fun U => weight β (fixLinks B U) := by
  funext U
  rw [factor_weight β per,← coupling_add B s,mul_add,Real.exp_add]
  unfold reduced Seam.extend twoSides
  ring

#print axioms coupling_add
#print axioms selected_upper
#print axioms sides_rp
#print axioms reduced_rp
#print axioms restore
end Seam
end ObliqueWilson.Time.Staple.Radius

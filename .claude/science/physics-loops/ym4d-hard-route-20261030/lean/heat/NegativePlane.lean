import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-!
# A four-step displacement estimate for a negative two-plane

The input to each Hessian term is a path of four changes between two
unit vectors. For a Wilson square these vectors are matrices in the
real Hilbert space with normalized Hilbert–Schmidt norm. The construction
of the path from the links, and the incidence count, are on paper.
-/

noncomputable section
namespace NegativePlane

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

omit [InnerProductSpace ℝ H] in
theorem four_steps (x a b c y : H) :
    dist x y ^ 2 ≤ 4 * (dist x a ^ 2 + dist a b ^ 2 +
                         dist b c ^ 2 + dist c y ^ 2) := by
  have h : dist x y ≤ dist x a + dist a b + dist b c + dist c y := by
    linarith only [dist_triangle x a b, dist_triangle x b c, dist_triangle x c y]
  have h2 := (sq_le_sq₀ dist_nonneg (by positivity)).mpr h
  linarith only [h2, sq_nonneg (dist x a - dist a b), sq_nonneg (dist b c - dist c y),
    sq_nonneg (dist x a + dist a b - (dist b c + dist c y))]

structure Path (H : Type*) [NormedAddCommGroup H] (D : ℝ) where
  x : H
  a : H
  b : H
  c : H
  y : H
  first : ‖x‖ = 1
  last : ‖y‖ = 1
  steps : dist x a ^ 2 + dist a b ^ 2 + dist b c ^ 2 + dist c y ^ 2 ≤ 2 * D

variable {D : ℝ}

theorem term (w : Path H D) : -inner ℝ w.x w.y ≤ -1 + 4 * D := by
  have h := four_steps w.x w.a w.b w.c w.y
  rw [dist_eq_norm_sub w.x w.y, norm_sub_sq_real, w.first, w.last] at h
  linarith only [h, w.steps]

/-- Four diagonal terms and twelve ordered cross terms on the parallel copy. -/
def displaced (w : Fin 16 → Path H D) : ℝ :=
  ∑ i, -inner ℝ (w i).x (w i).y

theorem displaced_le (w : Fin 16 → Path H D) :
    displaced w ≤ 16 * (-1 + 4 * D) := by
  calc
    _ ≤ ∑ _i : Fin 16, (-1 + 4 * D) := Finset.sum_le_sum fun i _ => term (w i)
    _ = _ := by
      simp
      ring

/-- Side faces, the displaced square, and sixteen single incidences. -/
def copy (w : Fin 16 → Path H D) : ℝ :=
  (1 - 1/9 : ℝ)^2 * (4-D) + (1/9 : ℝ)^2 * (displaced w + 16)

theorem copy_le (w : Fin 16 → Path H D) : copy w ≤ 4 - 68/81 := by
  unfold copy
  linarith only [displaced_le w]

def speedSq : ℝ := 4 + 16 * (1/9 : ℝ)^2 + 4 * (1/6 : ℝ)^2

/-- Total upper bound in units of 2/n. Each outer edge has five
unshared single incidences and one shared with the original square. -/
def patch {d : Fin 4 → ℝ} (w : (j : Fin 4) → Fin 16 → Path H (d j)) : ℝ :=
  -16 + 4 * ((1 - 1/6 : ℝ)^2 + 5 * (1/6 : ℝ)^2) + ∑ j, copy (w j)

theorem patch_le {d : Fin 4 → ℝ} (w : (j : Fin 4) → Fin 16 → Path H (d j)) :
    patch w ≤ -(2/349 : ℝ) * speedSq := by
  have h : (∑ j, copy (w j)) ≤ ∑ _j : Fin 4, (4 - 68/81 : ℝ) :=
    Finset.sum_le_sum fun j _ => copy_le (w j)
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h
  unfold patch speedSq
  norm_num at h ⊢
  linarith only [h]

#print axioms four_steps
#print axioms term
#print axioms copy_le
#print axioms patch_le

end NegativePlane

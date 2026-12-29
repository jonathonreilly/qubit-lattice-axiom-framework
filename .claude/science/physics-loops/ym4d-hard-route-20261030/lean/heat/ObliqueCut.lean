import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

/-!
A comparison for a signed observable in a half of a periodic system.
The variance input involves a reflected copy in the other half.
-/
noncomputable section
open scoped RealInnerProductSpace
namespace Oblique

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

/-- b is the empty half divided by the square root of the untwisted
partition. q is its translate. R is untwisted over twisted. -/
structure Cut (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] where
  b : H
  q : H
  R : ℝ
  pos : 0 < R
  base : ⟪b,b⟫ = 1
  shifted : ⟪q,q⟫ = 1
  glue : R * ⟪b,q⟫ = 1

namespace Cut
variable (p : Cut H)

def straight (a : H) := p.R * ⟪a,p.q⟫
def rotated (a : H) := ⟪a,p.b⟫
def tail (a : H) := ⟪a,a⟫ - (p.rotated a)^2

theorem tail_sq (a : H) :
    ⟪a - (p.rotated a) • p.b, a - (p.rotated a) • p.b⟫ = p.tail a := by
  simp only [tail, rotated, inner_sub_left, inner_sub_right,real_inner_smul_left,
    real_inner_smul_right,p.base, real_inner_comm a p.b]
  ring

theorem price_sq :
    ⟪p.R • p.q - p.b, p.R • p.q - p.b⟫ = p.R^2-1 := by
  simp only [inner_sub_left,inner_sub_right,real_inner_smul_left,real_inner_smul_right,
    p.base,p.shifted,real_inner_comm p.b p.q]
  linarith only [p.glue]

theorem compare (a : H) :
    (p.straight a - p.rotated a)^2 ≤ (p.R^2-1) * p.tail a := by
  have g : ⟪a - p.rotated a • p.b, p.R • p.q - p.b⟫ =
      p.straight a - p.rotated a := by
    rw [inner_sub_left,real_inner_smul_left,inner_sub_right,inner_sub_right,
      real_inner_smul_right,real_inner_smul_right,p.glue,p.base]
    simp [straight,rotated]
  have h := real_inner_mul_inner_self_le (a - p.rotated a • p.b) (p.R • p.q - p.b)
  rw [g, p.price_sq, p.tail_sq, mul_comm (p.tail a),← sq] at h
  exact h

/-- Transfer any linear combination with one variance bill. -/
theorem combination {I : Type*} (s : Finset I) (a : I → H) (w : I → ℝ) :
    (∑ i ∈ s, w i * (p.straight (a i) - p.rotated (a i))) ^ 2 ≤
    (p.R^2-1) * ∑ i ∈ s, ∑ j ∈ s,
      w i * w j * (⟪a i,a j⟫ - p.rotated (a i)*p.rotated (a j)) := by
  have h := p.compare (∑ i ∈ s, w i • a i)
  simp only [straight,rotated,tail,sum_inner,inner_sum,
    real_inner_smul_left, real_inner_smul_right, sq,Finset.mul_sum,
    Finset.sum_mul, ← Finset.sum_sub_distrib] at h ⊢
  convert h using 1
  all_goals
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
  · ring
  · rw [real_inner_comm (a i) (a j)]
    ring

#print axioms compare
#print axioms combination
end Cut
end Oblique

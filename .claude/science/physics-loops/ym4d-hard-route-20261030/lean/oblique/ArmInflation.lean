import ArmLayer
import ArmCost

/-! Applying the Haar telescoping construction directly to f
has a volume loss. The best residual under the very same
centering constraints is the exact wall prediction. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Raw
open ObliqueWilson.Local
variable (D : Region N)

def factor (N : ℕ) := 1 + (N:ℝ)^3 * β^2 / 76800

theorem average (f : Obs G N) :
    Q β f = ∫ U, D.given ct β (f*f) U ∂law G N β := by
  have h := pair_project ct β D 1 (by intro _ _; rfl) (f*f)
  change (∫ U, (f*f) U * (1 : Obs G N) U ∂law G N β) =
    ∫ U, D.given ct β (f*f) U * (1 : Obs G N) U ∂law G N β at h
  simp only [ContinuousMap.mul_apply,ContinuousMap.one_apply,mul_one] at h
  exact h

theorem inflate (A : Slab N) (l : A.a = 5) (f : Obs G N) :
    factor β N * Q β ((Information.both A).given ct β f) ≤
      Q β (stage β (Information.both A) univ f) := by
  let E := Information.both A
  let g := E.given ct β f
  let h := stage β E univ f
  have n : 2 ≤ N := by have := A.span; have := A.right; omega
  have b (U : Field G N) :
      factor β N * (g U * g U) ≤ E.given ct β (h*h) U := by
    have p := product β E U n (free_layer A l)
    rw [count_layer,Nat.cast_pow] at p
    rw [show E.given ct β (h*h) U =
      E.density ct β U * E.density ct (-β) U * (g U)^2 from cost_identity β E f U,← sq]
    exact mul_le_mul_of_nonneg_right p (sq_nonneg _)
  rw [average β E h]
  change factor β N * (∫ U, g U * g U ∂law G N β) ≤ _
  rw [← integral_const_mul]
  exact integral_mono ((mul_int _ g g).const_mul _) ((E.given ct β (h*h)).continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)) b

#print axioms average
#print axioms inflate
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward

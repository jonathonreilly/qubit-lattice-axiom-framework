import ArmFailure

/-! Subtract any continuous wall observable before telescoping.
The cost in excess of the optimum controls the squared error
of this wall observable with a volume multiplier. -/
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

def corrected (f a : Obs G N) := a + stage β D univ (f-a)

theorem admissible (f a : Obs G N) :
    ∃ v, Centered β D v ∧ f - ∑ x, v x = corrected β D f a := by
  obtain ⟨v,c,e⟩ := peel β D (f-a) univ
  refine ⟨v,c,?_⟩
  rw [← e,corrected]
  abel

theorem accuracy (A : Slab N) (l : A.a = 5) (f a : Obs G N)
    (r : (Information.both A).reads a) :
    let g := (Information.both A).given ct β f
    Q β g + ((N:ℝ)^3 * β^2 / 76800) * Q β (g-a) ≤ Q β (corrected β (Information.both A) f a) := by
  let E := Information.both A
  let g := E.given ct β f
  let h := corrected β E f a
  obtain ⟨v,c,e⟩ := admissible β E f a
  have b : bil β a h = bil β a g := by
    change bil β a (corrected β E f a) = _
    rw [← e,map_sub,annihilate β E c r,sub_zero]
    exact pair_project ct β E a r _
  have k := inflate β A l (f-a)
  have z : E.given ct β (f-a) = g-a := by
    rw [map_sub,Cylinder.self_given β E a r]
  have y : h-a = stage β E univ (f-a) := add_sub_cancel_left _ _
  change factor β N * Q β (E.given ct β (f-a)) ≤ Q β (stage β E univ (f-a)) at k
  rw [z,← y,dual_difference β h a,b,factor] at k
  change Q β g + _ * Q β (g-a) ≤ Q β h
  linarith only [k,dual_difference β g a]

#print axioms admissible
#print axioms accuracy
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward

import WilsonPlaneTwoMoves
import WilsonPlaneFace

/-! One spatial link hits any given plaquette at most once.
Rotate the trace to that position. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]

variable (x : Site N) (i : Fin 4) (p : Face N) (U : Field G N)

def energyAfter (r : SU) :=
  YangMills.Wilson.energy G (changeLinks (Temporal.leg i r) x U) p

omit [NeZero N] in
theorem neutral : energyAfter x i p U 1 = YangMills.Wilson.energy G U p := by
  have e : changeLinks (Temporal.leg i 1) x U = U := by
    funext y j
    by_cases h : j=i <;> simp [changeLinks,Temporal.leg,h]
    exact fun _ => one_mul _
  rw [energyAfter,e]

omit [NeZero N] in
theorem at_leg (hn : 2 ≤ N) (a : Temporal.hit x i p) :
    ∃ t : SU, ∀ r : SU, energyAfter x i p U r = 1 - τ (r*t) := by
  obtain ⟨⟨y,j,k⟩,jk⟩ := p
  change j < k at jk
  simp only [Temporal.hit] at a
  let A : SU := U y j
  let B : SU := U (y+Pi.single j 1) k
  let C : SU := U (y+Pi.single k 1) j
  let D : SU := U y k
  have inv (s t v w : SU) : τ (s*t*v⁻¹*w⁻¹) = τ (w*v*t⁻¹*s⁻¹) := by
    refine (show τ ((s*t*v⁻¹*w⁻¹)⁻¹) = τ (s*t*v⁻¹*w⁻¹) from su_symm 2 (by decide) _).symm.trans ?_
    congr 1
    group
  have un (z : Site N) (b : Fin 4) (r : SU) :
      changeLinks (Temporal.leg i r) x U z b =
        if z=x ∧ b=i then (show G.Carrier from r) * U z b else U z b := by
    by_cases h : z=x <;> by_cases w : b=i <;> simp [changeLinks,Temporal.leg,h,w]
  have n1 := next_ne hn y j
  have n2 := next_ne hn y k
  have n3 := two_ne hn y jk
  have q := jk.ne
  rcases a with ⟨e,h|h⟩|⟨e,h⟩|⟨e,h⟩
  · refine ⟨A*B*C⁻¹*D⁻¹,fun r => ?_⟩
    subst x i
    simp only [energyAfter,YangMills.Wilson.energy,un,eq_self,and_self,q.symm,n1,n2,
      false_and,and_false,↓reduceIte]
    change 1 - τ (r*A*B*C⁻¹*D⁻¹) = _
    simp only [mul_assoc]
  · refine ⟨D*C*B⁻¹*A⁻¹,fun r => ?_⟩
    subst x i
    simp only [energyAfter,YangMills.Wilson.energy,un,eq_self,and_self,q,n1,n2,
      false_and,and_false,↓reduceIte]
    change 1 - τ (A*B*C⁻¹*(r*D)⁻¹) = _
    rw [inv]
    simp only [mul_assoc]
  · refine ⟨B*C⁻¹*D⁻¹*A,fun r => ?_⟩
    subst x i
    simp only [energyAfter,YangMills.Wilson.energy,un,eq_self,and_self,q,n1.symm,n3.symm,
      false_and,↓reduceIte]
    change 1 - τ (A*(r*B)*C⁻¹*D⁻¹) = _
    rw [mul_assoc,mul_assoc,Response.cyc A]
    simp only [mul_assoc]
  refine ⟨C*B⁻¹*A⁻¹*D,fun r => ?_⟩
  subst x i
  simp only [energyAfter,YangMills.Wilson.energy,un,eq_self,and_self,q.symm,n2.symm,n3,
    false_and,↓reduceIte]
  change 1 - τ (A*B*(r*C)⁻¹*D⁻¹) = _
  rw [inv,mul_assoc,mul_assoc,Response.cyc D]
  simp only [mul_assoc]

#print axioms neutral
#print axioms at_leg
end ObliqueWilson.Time.Tangent

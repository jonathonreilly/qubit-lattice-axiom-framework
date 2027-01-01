import ArmOrthogonal

/-! A simultaneous decomposition and norm estimate. The count
of sites has not yet entered the estimate. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

theorem weighted_peel (f : Obs G N) (S : Finset (Site N)) :
    ∃ v, Centered β D v ∧ f - stage β D S f = ∑ x ∈ S, v x ∧
      ∑ x ∈ S, auxiliary β (v x) = auxiliary β f - auxiliary β (stage β D S f) := by
  classical
  induction S using Finset.induction_on with
  | empty =>
    refine ⟨fun _ => 0,fun _ => map_zero _,?_⟩
    simp [starting]
  | @insert x S h ih =>
    obtain ⟨v,c,e,d⟩ := ih
    let u := stage β D S f - stage β D (insert x S) f
    let w := fun y => if y = x then u else v y
    refine ⟨w,?_,?_⟩
    · intro y
      by_cases a : y = x
      · subst y
        exact (congrArg ((keep D {x}).given ct β) (if_pos rfl : w x = u)).trans
          (wilson_step β D f S x)
      rw [show w y = v y from if_neg a]
      exact c y
    have t : ∑ y ∈ S, w y = ∑ y ∈ S, v y := by
      refine sum_congr rfl fun y hy => if_neg ?_
      exact fun a => h (a ▸ hy)
    have a : ∑ y ∈ S, auxiliary β (w y) = ∑ y ∈ S, auxiliary β (v y) := by
      apply sum_congr rfl
      intro y hy
      rw [show w y = v y from if_neg (fun eq : y = x => h (eq ▸ hy))]
    rw [sum_insert h,sum_insert h,t,a,← e,d,show w x = u from if_pos rfl]
    unfold u
    rw [chain]
    constructor <;> abel

theorem bounded_decomposition (f : Obs G N) (z : D.given ct β f = 0) :
    ∃ v, Centered β D v ∧ f = ∑ x, v x ∧ ∑ x, Q β (v x) ≤ ratio β N * Q β f := by
  obtain ⟨v,c,e,a⟩ := weighted_peel β D f univ
  rw [ending β D f z,sub_zero] at e
  refine ⟨v,c,e,?_⟩
  have t := sum_le_sum (s:=univ) (fun x _ => (compare β (v x)).1)
  rw [← mul_sum,a] at t
  exact t.trans ((mul_le_mul_of_nonneg_left (sub_le_self _ (auxiliary_nn β _))
    (norm_nonneg _)).trans (compare β f).2)

#print axioms weighted_peel
#print axioms bounded_decomposition
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward

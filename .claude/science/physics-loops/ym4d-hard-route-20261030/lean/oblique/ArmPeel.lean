import ArmReweight

/-! Every continuous observable with zero conditional mean on D
is exactly a sum of terms centered one site pair at a time. No
density or closure assertion in an infinite dimensional space is
needed. The terms may depend on all links. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (D : Region N)

def Centered (v : Site N → Obs G N) : Prop :=
  ∀ x, (keep D {x}).given ct β (v x) = 0

theorem peel (f : Obs G N) (S : Finset (Site N)) :
    ∃ v, Centered β D v ∧ f - stage β D S f = ∑ x ∈ S, v x := by
  classical
  induction S using Finset.induction_on with
  | empty =>
    refine ⟨fun _ => 0,fun _ => map_zero _,?_⟩
    rw [starting,sub_self,sum_empty]
  | @insert x S h ih =>
    obtain ⟨v,c,e⟩ := ih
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
    rw [sum_insert h,t,← e,show w x = u from if_pos rfl]
    unfold u
    abel

theorem decompose (f : Obs G N) :
    ∃ v, Centered β D v ∧ f - (∑ x, v x) = D.given ct β f := by
  let h := f - D.given ct β f
  have r : D.reads (D.given ct β f) := project_kept _ _ _ _ _
  have z : D.given ct β h = 0 := by
    rw [show h = f-D.given ct β f from rfl,map_sub,Cylinder.self_given β D _ r,sub_self]
  obtain ⟨v,c,e⟩ := peel β D h univ
  rw [ending β D h z,sub_zero] at e
  refine ⟨v,c,?_⟩
  rw [← e]
  unfold h
  abel

theorem annihilate {v : Site N → Obs G N} (c : Centered β D v)
    {g : Obs G N} (r : D.reads g) : bil β g (∑ x, v x) = 0 := by
  rw [map_sum]
  apply sum_eq_zero
  intro x _
  have a : bil β g (v x) = bil β g ((keep D {x}).given ct β (v x)) :=
    pair_project ct β _ _ (D.reads_mono _ (retains D _) r) _
  rw [a,c x,map_zero]

#print axioms peel
#print axioms decompose
#print axioms annihilate
end Arm
end ObliqueWilson.Time.Shear.Ward

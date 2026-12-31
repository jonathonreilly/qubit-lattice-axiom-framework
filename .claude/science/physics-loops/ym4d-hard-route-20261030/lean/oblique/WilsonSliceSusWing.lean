import WilsonSliceSusAxes

/-!
Characterize the two reflection laws by the shift of the origin.
Closure under finite superpositions permits arbitrary signed rows.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

def wing (a : ZMod N) : Submodule ℝ (Obs G N) where
  carrier := {f | near f ∧ near (slide 2 (-a) f) ∧ ∀ u,
    theta u f = slide 2 (-a+2*u) f ∧
    theta u (slide 2 (-a) f) = slide 2 (2*u) f}
  zero_mem' := by
    simp only [Set.mem_ofPred_eq,map_zero]
    refine ⟨fun _ _ _ => rfl,fun _ _ _ => rfl,fun _ => ⟨?_,?_⟩⟩ <;> rfl
  add_mem' := by
    rintro f g ⟨p,q,r⟩ ⟨s,t,v⟩
    simp only [Set.mem_ofPred_eq,map_add]
    refine ⟨?_,?_,fun u => ⟨?_,?_⟩⟩
    · intro U V e
      simp only [ContinuousMap.add_apply,p U V e,s U V e]
    · intro U V e
      simp only [ContinuousMap.add_apply,q U V e,t U V e]
    · rw [← (r u).1,← (v u).1]; rfl
    · rw [← (r u).2,← (v u).2]; rfl
  smul_mem' := by
    rintro c f ⟨p,q,r⟩
    simp only [Set.mem_ofPred_eq,map_smul]
    refine ⟨?_,?_,fun u => ⟨?_,?_⟩⟩
    · intro U V e
      simp only [ContinuousMap.smul_apply,p U V e]
    · intro U V e
      simp only [ContinuousMap.smul_apply,q U V e]
    · rw [← (r u).1]; rfl
    · rw [← (r u).2]; rfl

variable {B : ℕ} (per : N = 2*B) {j : Fin 4} {a : ZMod N}
include per

theorem face_pair {f g : Obs G N} (p : rotate j f ∈ wing a) (q : rotate j g ∈ wing a)
    {d : ℕ} (lo : 4 ≤ d) (hi : d+4 ≤ B) :
    2 * cross β j f g (2*d) ≤
      cross β j f f (-a+2*d) + cross β j g g (a+2*d) := by
  have x := Columns.mirror β per lo hi p.1 q.2.1
  rw [(q.2.2 d).2,(p.2.2 d).1] at x
  have t := shift_pair β 2 (-a) (a+2*d) (rotate j g) (rotate j g)
  rw [neg_add_cancel_left] at t
  rw [rotate_cross β j f g,rotate_cross β j f f,rotate_cross β j g g]
  rw [t] at x
  exact x

theorem sum_rows (f : ZMod N → Obs G N) (h : ∀ t, rotate j (f t) ∈ wing a) :
    Q β (combine j f) ≤ ∑ t, (32 * Q β (f t) + 2 * chi β B j (f t)) := by
  apply line β per j (a:=a)
  intro d lo hi t r
  exact face_pair β per (h t) (h r) lo hi

#print axioms face_pair
#print axioms sum_rows

end ObliqueWilson.Time.Columns

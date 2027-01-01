import ArmReveal

/-! The full corrected score is invisible to a distant test.
Its predicted part on the patch can therefore be tested using
only the additional prediction from the distant slices. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (L : Slab N) (d s : ℕ) (miss : ¬remote L d (Time.point 5))
  (bp : 0 ≤ β) (hn : 2 ≤ N)

def atPatch (j : Fin 3) (i : Fin 4) (N : ℕ) [NeZero N] :=
  tr (Time.point 5) (corrected β j i N)

include miss bp hn

theorem invisible (j : Fin 3) (i : Fin 4) (e : i ≠ 0)
    {f : Obs G N} (r : sees L d f) :
    bil β f (atPatch β j i N) = 0 := by
  rw [← Columns.invariant β (-(Time.point 5)) f,atPatch,← tr_add,neg_add_cancel,tr_zero]
  apply orthogonal β j i hn bp e
  intro u w U
  apply r (Fold.move (-(Time.point 5)) _) (Fold.move (-(Time.point 5)) _)
  intro x hx
  have a : -(Time.point 5) + x ≠ 0 := by
    rw [ne_eq,neg_add_eq_zero]
    intro g
    exact miss (g.symm ▸ hx)
  funext k
  simp [Fold.move,act,changeLinks,a]

theorem innovation (j : Fin 3) (i : Fin 4) (e : i ≠ 0)
    {f : Obs G N} (r : sees L d f) :
    (bil β f ((Patch.patch N s).given ct β (atPatch β j i N)))^2 ≤
      Q β f * gain β L d s (atPatch β j i N) := by
  let J := joint L d s
  let C := Patch.patch N s
  let Z := atPatch β j i N
  have a : J.reads f := by
    intro U V
    apply r (J.join U V) U
    intro x hx
    exact if_pos ((joint_at L d s x).mpr (Or.inr hx))
  have k : bil β f (J.given ct β Z) = 0 :=
    (pair_project ct β J f a Z).symm.trans (invisible β L d miss bp hn j i e r)
  let u := J.given ct β Z - C.given ct β Z
  have c : bil β f u ^ 2 ≤ Q β f * Q β u := Orbit.cs β f u
  unfold u at c
  rw [map_sub,k,zero_sub,neg_sq] at c
  rw [gain_eq]
  exact c

theorem against_score {h : Obs G N} (r : sees L d (tr (Time.point 5) h))
    {K : ℝ} (bound : ∀ (j : Fin 3) (i : Fin 4), i = 1 ∨ i = 3 →
      gain β L d s (atPatch β j i N) ≤ K) :
    bil β h (wallScore β s N) ^ 2 ≤ 9 * (Q β h * K) := by
  have a (j i) (b : i = 1 ∨ i = 3) {f : Obs G N} (hf : sees L d (tr (Time.point 5) f)) :
      bil β f (localScore β s j i N) ^ 2 ≤ Q β f * K := by
    have m : i ≠ 0 := by rcases b with rfl|rfl <;> decide
    have t := innovation β L d s miss bp hn j i m hf
    have v : Q β (tr (Time.point 5) f) = Q β f := Columns.invariant _ _ _ _
    rw [v] at t
    rw [← Columns.invariant β (Time.point 5),localScore,undo]
    exact t.trans (mul_le_mul_of_nonneg_left (bound _ _ b) (nonneg β f))
  apply combine_bound
  intro j i b
  have v : i ≠ 2 := by rcases b with rfl|rfl <;> decide
  refine ⟨a j i b r,?_⟩
  have g : sees L d (tr (Time.point 5) (turnBack i h)) := by
    change sees L d (slide 2 ((5:ℕ):ZMod N) (turnBack i h))
    rw [← mirror_slide i v]
    exact turned L d r _ v
  have z : Q β (turnBack i h) = Q β h := mirror_int β i (fun U => h U * h U)
  rw [switched,← z]
  exact a j i b g

#print axioms invisible
#print axioms innovation
#print axioms against_score
end Arm
end ObliqueWilson.Time.Shear.Ward

import RadiusProjection

/-! Exact screening on the torus. Both readings and the common
pin can be evaluated on the same bounded projection. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {a b j B t : ℕ} {H : Finset ℕ} {K δ : ℝ}

theorem inside (left : 3 ≤ a) (span : a+2 ≤ b) (right : b+3 ≤ N)
    (h : f ∈ oddSlab) (r : ∀ i ∈ H, a ≤ i ∧ i ≤ b) :
    seen β H ((planes N {a,b}).given ct β f) = seen β H f := by
  let L : Slab N := ⟨a,b,left,span,right⟩
  have v : (planes N H).sub (fill L ∅) := by
    intro x m
    rw [Strip.mem]
    exact Or.inr (r _ ((Strip.has x _).mp m))
  change Q β ((planes N H).given ct β ((edges L ∅).given ct β f)) = _
  rw [Strip.inside β L ∅ _ (Strip.past L h) v]
  rfl

theorem shadow (per : N = 2*B) (lo : 4 ≤ t) (hi : t+4 ≤ B)
    (h : f ∈ oddSlab) (r : ∀ i ∈ H, t ≤ i ∧ i ≤ B+t) :
    seen β H f ≤ V β f (2*t) := by
  rw [← Radius.inside β (by omega) (by omega) (by omega) h r,← Triple.opposite β per lo hi h]
  exact Strip.ceiling β _ _

theorem fewer (j h : ℕ) (f : Obs G N) : seen β {j} f ≤ seen β {j,h} f := by
  have a : (planes N {j}).sub (planes N {j,h}) := by
    intro x
    simp only [Strip.has,mem_insert,mem_singleton]
    exact Or.inl
  have w := Strip.ceiling β (planes N {j}) ((planes N {j,h}).given ct β f)
  rwa [Region.given_tower _ _ ct β a] at w

theorem transmit (left : 3 ≤ a) (span : a+2 ≤ b) (right : b+3 ≤ N)
    (l : a ≤ j) (r : j ≤ b) (pins : ∀ i ∈ H, i = a ∨ i = b)
    (h : f ∈ oddSlab) (bd : ∀ U, |f U| ≤ 2) (p : 1 ≤ K)
    (w : Cuts β (planes N {a,b}) (planes N (insert j H)) (planes N H) K δ) :
    seen β (insert j H) f - seen β H f - 128*δ ≤
      Binary.factor K * (seen β {a,b} f - seen β H f - 128*δ) := by
  have u : (planes N H).sub (planes N {a,b}) := by
    intro i m
    rw [Strip.has,mem_insert,mem_singleton]
    exact pins _ ((Strip.has _ _).mp m)
  have v : (planes N H).sub (planes N (insert j H)) := by
    intro i m
    exact (Strip.has _ _).mpr (mem_insert_of_mem ((Strip.has _ _).mp m))
  have g (i) (m : i ∈ H) : a ≤ i ∧ i ≤ b := by have := pins i m; omega
  have d (i) (m : i ∈ insert j H) : a ≤ i ∧ i ≤ b := by
    rcases mem_insert.mp m with rfl|m
    · exact ⟨l,r⟩
    exact g i m
  have z := projection β w p u v (project_kept _ _ ct β f)
    (Information.Junction.given_abs ct β _ f bd)
  unfold seen
  have e := Radius.inside β left span right h g
  have c := Radius.inside β left span right h d
  unfold seen at e c
  rwa [e,c] at z

#print axioms inside
#print axioms shadow
#print axioms fewer
#print axioms transmit
end ObliqueWilson.Time.Staple.Radius

import StapleCriterion

/-! Use two endpoints and one observation. The left endpoint
itself can serve as a pin on the return route. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

def test (a b j : ℕ) (H : Finset ℕ) (q : ℝ) : Prop :=
  ∀ g : Obs G N, (planes N {a,b}).reads g →
    seen β (insert j H) g - seen β H g ≤ q * (Q β g - seen β H g)

variable {a b j B t s : ℕ} {H : Finset ℕ} {q : ℝ}

theorem transmit (left : 3 ≤ a) (span : a+2 ≤ b) (right : b+3 ≤ N)
    (l : a ≤ j) (r : j ≤ b) (pins : ∀ i ∈ H, i = a ∨ i = b)
    (h : f ∈ oddSlab) (w : test (N:=N) β a b j H q) :
    seen β (insert j H) f - seen β H f ≤ q * (seen β {a,b} f - seen β H f) := by
  let L : Slab N := ⟨a,b,left,span,right⟩
  have e : L.a = a := rfl
  have d : L.b = b := rfl
  have z (R : Finset ℕ) (k : ∀ i ∈ R, a ≤ i ∧ i ≤ b) :
      seen β R ((planes N {a,b}).given ct β f) = seen β R f := by
    have u : (planes N R).sub (fill L ∅) := by
      intro x m
      rw [Strip.mem,e,d]
      exact Or.inr (k _ ((has x _).mp m))
    change Q β ((planes N R).given ct β ((edges L ∅).given ct β f)) = _
    rw [Strip.inside β L ∅ _ (past L h) u]
    rfl
  have g (i) (m : i ∈ H) : a ≤ i ∧ i ≤ b := by have := pins i m; omega
  have m := w _ (project_kept _ _ ct β f)
  rw [z H g,z (insert j H) (fun i u => by
    rcases mem_insert.mp u with rfl|v
    · exact ⟨l,r⟩
    exact g i v)] at m
  exact m

theorem opposite (per : N = 2*B) (lo : 4 ≤ t) (hi : t+4 ≤ B) (h : f ∈ oddSlab) :
    seen β {t,B+t} f = V β f (2*t) := by
  rw [← walls β per lo hi h,seen]
  apply congrArg (fun g => Q β g)
  apply Strip.same
  intro x
  rw [Strip.has,mem_insert,mem_singleton,at_both]
  rfl

theorem forward (per : N = 2*B) (lo : 4 ≤ t) (hi : 2*(t+s) ≤ B)
    (h : f ∈ oddSlab) (w : test (N:=N) β t (B+t) (t+s) ∅ q) :
    seen β {t+s} f ≤ q * V β f (2*t) := by
  have v := transmit β (by omega) (by omega) (by omega) (by omega) (by omega)
    (by simp) h w
  have z := Shear.Ward.Arm.Mixing.centered β h 0
  rw [slide_zero] at z
  rw [opposite β per lo (by omega) h,Strip.empty β z,sub_zero,sub_zero] at v
  exact v

#print axioms transmit
#print axioms opposite
#print axioms forward

end Triple
end ObliqueWilson.Time.Staple

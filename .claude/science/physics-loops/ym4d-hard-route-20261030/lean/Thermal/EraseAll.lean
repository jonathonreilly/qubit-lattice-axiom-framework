import Thermal.Erase

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}

def hideAll : List (Edge R) → PairFn (Slice R) → PairFn (Slice R)
  | [],k => k
  | e :: s,k => hideAll s (hidden e k)

theorem hide_keeps (s : List (Edge R)) (f : Edge R)
    {k : PairFn (Slice R)} (hf : FixedAt f k) : FixedAt f (hideAll s k) := by
  induction s generalizing k with
  | nil => exact hf
  | cons e s ih => exact ih (hidden_keeps e f hf)

theorem hide_fixed {s : List (Edge R)} {f : Edge R} (hf : f ∈ s)
    (k : PairFn (Slice R)) : FixedAt f (hideAll s k) := by
  induction s generalizing k with
  | nil => simp at hf
  | cons e s ih =>
    rcases List.mem_cons.mp hf with rfl|h
    · exact hide_keeps s _ (hidden_fixed _ _)
    · exact ih h _

theorem hide_positive (s : List (Edge R)) {k : PairFn (Slice R)} (hk : StrictAmp k) :
    StrictAmp (hideAll s k) := by
  induction s generalizing k with
  | nil => exact hk
  | cons e s ih => exact ih (hidden_pos e hk)

theorem hide_row {s : List (Edge R)} (hs : ∀ e, e ∈ s)
    (k : PairFn (Slice R)) (x y : Slice R) :
    hideAll s k (x,y) = hideAll s k (x,1) := by
  suffices h : ∀ A : Finset (Edge R), ∀ z : Slice R, (∀ e, e ∉ A → z e = 1) →
      hideAll s k (x,z) = hideAll s k (x,1) from h Finset.univ y (by simp)
  intro A
  induction A using Finset.induction_on with
  | empty =>
    intro z hz
    rw [show z = 1 by funext i; exact hz i (by simp)]
  | @insert e A he ih =>
    intro z hz
    have hu := hide_fixed (hs e) k (z e) (x,z)
    refine hu.symm.trans (ih ((rotateLink e (z e))⁻¹*z) ?_)
    intro i hi
    by_cases h : i = e
    · subst i
      simp [rotateLink]
    · simp [rotateLink,h,hz i (by simp [h,hi])]

def finalOnly (q : PairFn (Slice R)) := ∀ x y, q (x,y) = q (1,y)

theorem hide_final (s : List (Edge R)) {q : PairFn (Slice R)} (hq : finalOnly q) :
    finalOnly (hideAll s q) := by
  induction s generalizing q with
  | nil => exact hq
  | cons e s ih =>
    apply ih (q := hidden e q)
    intro x y
    have he (g) : q (put e g (x,y)) = q (put e g (1,y)) := hq _ _
    change √(∫ g, q (put e g (x,y)) ^ 2 ∂linkHaar) =
      √(∫ g, q (put e g (1,y)) ^ 2 ∂linkHaar)
    simp_rw [he]

#print axioms hide_keeps
#print axioms hide_fixed
#print axioms hide_positive
#print axioms hide_row
#print axioms hide_final
end
end GapChain.Thermal

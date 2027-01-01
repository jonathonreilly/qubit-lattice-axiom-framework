import Thermal.Eliminate
import Thermal.Erase

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

abbrev StripIndex (R : Box) := Edge R ⊕ Edge R ⊕ Unit
abbrev StripState (R : Box) := Slice R × Slice R × Slice R

def turn (i : Edge R) (g x : Slice R) := (rotateLink i (g i))⁻¹ * x

theorem turn_other (i : Edge R) (g x : Slice R) {j : Edge R} (h : j ≠ i) :
    turn i g x j = x j := by simp [turn,rotateLink,h]

theorem turn_pair (i j : Edge R) (h : i ≠ j) (g l x : Slice R) :
    turn i g (turn j l x) = turn j l (turn i g x) := by
  funext e
  by_cases he : e = i
  · subst e
    simp [turn,rotateLink,h]
  · simp [turn,rotateLink,he]

/-- Move one middle link, one output link or the whole input. -/
def slabMove : StripIndex R → Slice R → StripState R → StripState R
  | .inl i,g,(x,w,y) => (x,turn i g w,y)
  | .inr (.inl i),g,(x,w,y) => (x,w,turn i g y)
  | .inr (.inr _),g,(x,w,y) => (g⁻¹*x,w,y)

def slabChanges (R : Box) : Changes (StripIndex R) (Slice R) (StripState R) where
  act := slabMove
  cont := by
    rintro (i|i|_)
    · have := rotate_continuous i
      simp only [slabMove,turn]
      fun_prop
    · have := rotate_continuous i
      simp only [slabMove,turn]
      fun_prop
    · simp only [slabMove]
      fun_prop
  seq := by
    rintro (i|i|_) g h ⟨x,w,y⟩ <;>
      simp [slabMove,turn,rotate_mul,mul_assoc]
  swap := by
    rintro (i|i|_) (j|j|_) h g l ⟨x,w,y⟩ <;>
      simp only [slabMove] <;> try rfl
    · rw [turn_pair i j (by simpa using h)]
    · rw [turn_pair i j (by simpa using h)]
    · exact False.elim (h (by simp))

theorem collapse_keeps {I G X : Type*} [Group G] [TopologicalSpace G] [TopologicalSpace X]
    [MeasurableSpace G] [OpensMeasurableSpace G] [CompactSpace G] [CompactSpace X]
    [FirstCountableTopology X] (μ : Measure G) [IsProbabilityMeasure μ]
    [μ.IsOpenPosMeasure] [μ.IsMulLeftInvariant] [MeasurableMul G]
    (A : Changes I G X) (s : List I) (k : I) (f : C(X,ℝ))
    (h : k ∈ s ∨ ∀ g x, f (A.act k g x) = f x) (g : G) (x : X) :
    collapse μ A s f (A.act k g x) = collapse μ A s f x := by
  induction s generalizing f with
  | nil => exact (h.resolve_left (by simp)) g x
  | cons i s ih =>
    apply ih
    by_cases hk : i = k
    · subst i
      exact Or.inr (average_invariant μ A k f)
    rcases h with h|h
    · left
      simpa [Ne.symm hk] using h
    right
    intro l y
    apply Real.exp_injective
    rw [average_exp,average_exp]
    simp_rw [A.swap i k hk,h]

#print axioms turn_other
#print axioms turn_pair
#print axioms collapse_keeps
end
end GapChain.Thermal

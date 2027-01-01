import Thermal.Mutual

/-! Integrate out one link at either end of a squared cylinder. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k q : PairFn (Slice R)}

def reverseEnds (k : PairFn (Slice R)) : PairFn (Slice R) :=
  ⟨fun z => k z.swap,by fun_prop⟩

def front (f : Edge R) (k : PairFn (Slice R)) :=
  reverseEnds (hidden f (reverseEnds k))

def FirstFixed (f : Edge R) (k : PairFn (Slice R)) := FixedAt f (reverseEnds k)

theorem reverse_twice (k : PairFn (Slice R)) : reverseEnds (reverseEnds k) = k := rfl

theorem reverse_pos (hk : StrictAmp k) : StrictAmp (reverseEnds k) := fun z => hk z.swap

theorem front_fixed (f : Edge R) (k : PairFn (Slice R)) : FirstFixed f (front f k) :=
  hidden_fixed f (reverseEnds k)

theorem front_pos (f : Edge R) (hk : StrictAmp k) : StrictAmp (front f k) :=
  reverse_pos (hidden_pos f (reverse_pos hk))

theorem weighted_flip (k w : PairFn (Slice R)) :
    weighted (reverseEnds k) (reverseEnds w) = weighted k w :=
  integral_prod_swap (fun z => k z ^ 2 * w z)

theorem weighted_front (f : Edge R) (k : PairFn (Slice R)) {w : PairFn (Slice R)}
    (hw : FirstFixed f w) : weighted (front f k) w = weighted k w := by
  rw [← weighted_flip (front f k),front,reverse_twice,weighted_erase _ _ hw,weighted_flip]

theorem front_end (f : Edge R) (k : PairFn (Slice R)) : SameEnd k (front f k) := by
  intro w hw
  exact (weighted_front f k (show FirstFixed f w by
    intro g z
    exact (hw ((put f g z).2) z.1).trans (hw z.2 z.1).symm)).symm

theorem front_square (f : Edge R) (k : PairFn (Slice R)) (z) :
    front f k z ^ 2 = ∫ g, k ((rotateLink f g)⁻¹*z.1,z.2)^2 ∂linkHaar :=
  hidden_square f (reverseEnds k) z.swap

theorem front_hidden (f e : Edge R) (hk : StrictAmp k) :
    front f (hidden e k) = hidden e (front f k) := by
  ext z
  apply (sq_eq_sq₀ (front_pos f (hidden_pos e hk) z).le (hidden_pos e (front_pos f hk) z).le).mp
  rw [front_square,hidden_square]
  simp only [hidden_square,front_square]
  let J (g h : SU2) := k ((rotateLink f g)⁻¹*z.1,(rotateLink e h)⁻¹*z.2)^2
  have hf := rotate_continuous f
  have he := rotate_continuous e
  exact integral_integral_swap (f := J) (Continuous.integrable_of_hasCompactSupport
    (by unfold Function.uncurry J; fun_prop) (HasCompactSupport.of_compactSpace _))

theorem first_stays (f e : Edge R) (h : FirstFixed f k) :
    FirstFixed f (hidden e k) := by
  intro g z
  have he (v) : k (put e v ((put f g z).swap)) = k (put e v z.swap) :=
    h g ((put e v z.swap).swap)
  change √(∫ v, k (put e v ((put f g z).swap)) ^ 2 ∂linkHaar) =
    √(∫ v, k (put e v z.swap)^2 ∂linkHaar)
  simp_rw [he]

#print axioms reverse_twice
#print axioms reverse_pos
#print axioms front_fixed
#print axioms front_pos
#print axioms weighted_flip
#print axioms weighted_front
#print axioms front_end
#print axioms front_square
#print axioms front_hidden
#print axioms first_stays
end
end GapChain.Thermal

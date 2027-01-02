import Std

namespace Prepared

-- A list of (degree, weight) on nonempty components.
abbrev Weights := List (Rat × Rat)
def mass : Weights → Rat
  | [] => 0
  | (_, w) :: xs => w + mass xs
def hits : Weights → Rat
  | [] => 0
  | (k, w) :: xs => k*w + hits xs
def pairs : Weights → Rat
  | [] => 0
  | (k, w) :: xs => (k*(k-1))*w + pairs xs

theorem square (a : Rat) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Rat.mul_nonneg h h
  · have ha : 0 ≤ -a := by grind
    have hc := Rat.mul_nonneg ha ha
    grind
#print axioms square

-- The nonnegative sum of w*(k-z)^2. Degrees need not be distinct.
theorem tilted (xs : Weights) (hw : ∀ t ∈ xs, 0 ≤ t.2) (z : Rat) :
    0 ≤ z*z*mass xs - 2*z*hits xs + hits xs + pairs xs := by
  induction xs with
  | nil => simp only [mass, hits, pairs]; grind
  | cons t xs ih =>
    rcases t with ⟨k,w⟩
    have h₁ : 0 ≤ w := hw (k,w) (by simp)
    have h₂ := ih (fun t ht => hw t (by simp [ht]))
    have h₃ := Rat.mul_nonneg h₁ (square (k-z))
    simp only [mass, hits, pairs]
    grind
#print axioms tilted

-- Direct second-moment test without division by the first moment.
theorem charged (xs : Weights) (hw : ∀ t ∈ xs, 0 ≤ t.2)
    (M : Rat) (hm : 0 ≤ M) (bound : pairs xs ≤ M*hits xs) :
    hits xs ≤ (1+M)*mass xs := by
  have h := tilted xs hw (1+M)
  have h' : (1+M)*hits xs ≤ (1+M)*((1+M)*mass xs) := by grind
  exact Rat.le_of_mul_le_mul_left h' (by grind)
#print axioms charged

-- Clear the physical window denominator in (2). Width is n*a.
theorem window (xs : Weights) (hw : ∀ t ∈ xs, 0 ≤ t.2)
    (M d width rate integrated first last : Rat)
    (hm : 0 ≤ M) (hr : 0 ≤ rate)
    (bound : pairs xs ≤ M*hits xs)
    (response : rate*integrated ≤ hits xs)
    (area : width*last ≤ integrated)
    (available : mass xs ≤ d*(first-last)) :
    (d*(1+M)+width*rate)*last ≤ d*(1+M)*first := by
  have charge := charged xs hw M hm bound
  have ha := Rat.mul_nonneg hr (show 0 ≤ integrated-width*last by grind)
  have hb := Rat.mul_nonneg (show 0 ≤ 1+M by grind)
    (show 0 ≤ d*(first-last)-mass xs by grind)
  grind
#print axioms window

-- Four-dimensional incidence for the staple count, and number of
-- spatial colors for the specified direction and three parity bits.
theorem geometry : 2 * (4 - 1) = (6 : Nat) ∧ 3 * 2^3 = (24 : Nat) := by
  decide +kernel
#print axioms geometry

end Prepared

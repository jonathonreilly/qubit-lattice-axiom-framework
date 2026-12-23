import Std

namespace R2585Filter

-- The two polynomials in (V2), with two additional time layers.
theorem room (D : Nat) (h : 32 ≤ D) :
    D/16 + 2*(D/32-1) ≤ 2*(D/16-1) ∧
    D/8+2*(D/16 + 2*(D/32-1))+2 ≤ D/2 := by omega
#print axioms room

-- Pair of adjacent dyadic bands: the finite geometric factor 4/3 on each side.
def dyadMass (x : Nat → Nat) : Nat → Nat
  | 0 => 0
  | j+1 => dyadMass x j + x j

theorem mass (x : Nat → Nat) (h : ∀ k, 4*x (k+1) ≤ x k) (j : Nat) :
    3 * dyadMass x j + 4*x j ≤ 4*x 0 := by
  induction j with
  | zero => simp [dyadMass]
  | succ k ih =>
    rw [dyadMass]
    have hh := h k
    omega
#print axioms mass

-- Factors after multiplying by 3: two sides, threshold squared 4/n^4,
-- denominator from a_j/2 and from the retention of the update powers.
theorem factors :
    4*16=64 ∧ 2*4*4=32 ∧ 64*32=2048 ∧ 4*18=72 ∧ 2*12=24 ∧
    4*6=24 ∧ 8*6=48 ∧ 48-24=24 := by
  decide +kernel
#print axioms factors

-- Four edge contributions per face.
theorem curl (a b c d : Int) :
    4*(a^2+b^2+c^2+d^2)-(a+b+c+d)^2 =
      (a-b)^2+(a-c)^2+(a-d)^2+(b-c)^2+(b-d)^2+(c-d)^2 := by
  grind
#print axioms curl

-- D^4 for the ultraviolet count, D^8 for the square, and the tail exponent.
theorem tail (D : Nat) : D^8*D^16=D^24 ∧ (D^2)^4=D^8 := by
  rw [← Nat.pow_add, ← Nat.pow_mul]
  exact ⟨rfl,rfl⟩
#print axioms tail

end R2585Filter

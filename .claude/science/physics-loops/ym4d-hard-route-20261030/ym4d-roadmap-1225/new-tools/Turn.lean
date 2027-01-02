import Std
/- Exact scalar certificate for the four lengths in attack.md.
   All table entries use denominator M. Written with no rational rounding
   in the kernel. B is m times the bound on the trivial character.
   G/m is the sum of all reflection weights. -/
namespace Turn

def M : Nat := 100000

abbrev Step (m G a q d h y : Nat) : Prop :=
  let B := h+(m-1)*d
  q < M ∧ d ≤ h ∧ m ≤ G ∧
  (M+a)^2 ≤ (M+h)*(M-q) ∧
  2*M*q*(M-q)+M*q^2 ≤ 2*d*(M-q)^2 ∧
  3*h ≤ 2*(M+h) ∧ 3*y < 2*M ∧
  3*(m*y+B) < m*M ∧
  m*B^2 + (G-m)*(h-d)^2 + 2*m^2*y*(B+m*y) < 2*m^3*y*M

theorem entry :
    7*M^2 ≤ 6*(M+8020)^2 ∧
    (M+8020)^2 < 2*M^2 ∧ 2*701 < M ∧
    (8020*(2*M+8020))^2 < 4*701*(M-701)*M^2 := by decide
#print axioms entry

theorem first : Step 2 3 8020 701 709 17507 656 := by decide
#print axioms first
theorem second : Step 4 9 17507 1312 1339 39915 1352 := by decide
#print axioms second
theorem third : Step 8 27 39915 2704 2818 101203 3616 := by decide
#print axioms third

theorem exitBudget :
    40*M*7232 ≤ 39*8020*(M-7232) ∧
    2*(8*701+4*1312+2*2704+7232) ≤ M-7232 ∧
    10*39^127 ≤ 40^127 ∧ 2^7 - 1 = 127 ∧ 2*2^7 = 256 := by decide
#print axioms exitBudget

-- Concave-quadratic inference. All quantities on a common denominator.
-- Given y ≥ t and y+t+b ≤ scale, the quadratic at y is at least that at t.
theorem smallRoot (y t b scale : Nat)
    (h : y+t+b ≤ scale)
    (cost : Nat)
    (hc : cost+2*t*(t+b) < 2*t*scale)
    (hy : 2*y*scale ≤ cost+2*y*(y+b)) : y < t := by
  apply Decidable.byContradiction
  intro hbad
  obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_lt hbad)
  have he := Nat.mul_le_mul_left (2*d) h
  have hi : 2*y*(y+b)+2*t*scale ≤ 2*t*(t+b)+2*y*scale := by
    have h₁ : 2*y*(y+b) = 2*t*(t+b)+2*d*(y+t+b) := by grind
    have h₂ : 2*y*scale = 2*t*scale + 2*d*scale := by grind
    omega
  omega
#print axioms smallRoot

-- Numerator of the weighted character sum. Each bit of the input is
-- the xor of two half-shift bits. One axis contributes 2 + (-1)^bit.
def walsh : List Bool → Int
  | [] => 1
  | v :: vs => 2*walsh vs + (if v then -walsh vs else walsh vs)

theorem walshPos (bits : List Bool) : 0 < walsh bits := by
  induction bits with
  | nil => decide
  | cons v vs ih => cases v <;> simp only [walsh, Bool.false_eq_true, ↓reduceIte] <;> omega
#print axioms walshPos
theorem walshZero (n : Nat) : walsh (List.replicate n false) = 3^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.replicate_succ, walsh, ih, Int.pow_succ]
    simp
    <;> omega
#print axioms walshZero

-- No odd momentum is its own negative modulo a multiple of four.
theorem twoSigns (d i : Nat) (hi : i < 2*d) : 2*i+1 ≠ 4*d-(2*i+1) := by omega
#print axioms twoSigns
end Turn

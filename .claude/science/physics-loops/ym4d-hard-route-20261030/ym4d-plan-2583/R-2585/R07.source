import Std

namespace R2585Local

-- Components of the three first-order imaginary maps. The real term is
-- separate, the derivative in each diagonal position only sees that term.
def bracket (a b c d e f : Int) : Int × Int × Int :=
  (b*f-c*e, c*d-a*f, a*e-b*d)

theorem zeroTrace (a b c : Int) :
    (bracket a b c 1 0 0).1 +
    (bracket a b c 0 1 0).2.1 +
    (bracket a b c 0 0 1).2.2 = 0 := by
  simp [bracket]
#print axioms zeroTrace

theorem alternate (a b c d e f : Int) :
    a*(b*f-c*e)+b*(c*d-a*f)+c*(a*e-b*d)=0 ∧
    d*(b*f-c*e)+e*(c*d-a*f)+f*(a*e-b*d)=0 := by
  constructor <;> grind
#print axioms alternate

-- The two sequences of three face interchanges.
def first : Nat × Nat × Nat → Nat × Nat × Nat
  | (a,b,c) => (b,a,c)
def last : Nat × Nat × Nat → Nat × Nat × Nat
  | (a,b,c) => (a,c,b)
theorem interchanges (a b c : Nat) :
    first (last (first (a,b,c))) = (c,b,a) ∧
    last (first (last (a,b,c))) = (c,b,a) := by
  exact ⟨rfl,rfl⟩
#print axioms interchanges

-- Ratios of two telescoping products, in component notation with
-- the inverse product cancellations already taken.
theorem sixfaces (x y z a b c : Int) :
    (x+b+z)-(c+y+a) = -((a-x)-(b-y)+(c-z)) := by
  grind
#print axioms sixfaces

theorem squares (x y : Int) : (x-y)*(x+y) = x^2-y^2 := by
  grind
#print axioms squares

-- Reflection and permutation give equal axis sums in the walk multiplier.
theorem half (a : Int) :
    2*(a+a)=a+a+a+a ∧ 2*3*6=4*9 := by
  constructor <;> grind
#print axioms half

-- Squared fourth norm, scaled meshing constants and the losses per
-- three-field term. Entries are exponents of t, beta = t^32.
theorem scales :
    4*8=32 ∧ 16-1=15 ∧ 15-9=6 ∧ 2*6=12 ∧
    16-2=14 ∧ 16+6=22 ∧ 2*15=30 ∧
    4-3=1 ∧ 15-4-2 ≥ 1 ∧ 22-4-2 ≥ 1 ∧
    6-4-1=1 ∧ 14-4-9=1 ∧
    16+1=17 ∧ 30-1 ≥ 17 ∧ 22-1 ≥ 17 ∧ 30-9 ≥ 17 ∧
    4*22-9 ≥ 4*17 ∧ 2*9-1=17 ∧ 4*9 ≥ 17 ∧
    32+17=49 ∧ 2*32=64 ∧ 32*3-49=47 ∧
    16*4-100 ≤ 0 ∧ 3*4=12 := by
  decide +kernel
#print axioms scales

-- Conversion at beta of order D^(4/3), after denominator clearing.
theorem rate :
    4*(3*32)-4*49=4*47 ∧ 3*32=4*24 ∧ 4*9 < 3*32 := by
  decide +kernel
#print axioms rate

end R2585Local

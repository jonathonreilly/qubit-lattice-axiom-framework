import Std

namespace R2585Soft

-- Polynomial identities after taking the conditional second moments.
theorem pair (x y r a : Int) :
    (r^2*y^2+a+y^2)+(r^2*x^2+a+x^2) =
    (1+r^2)*(x^2+y^2)+2*a := by
  grind
#print axioms pair

-- Compare both gradient charges for G, with the common sigma^2 divided out.
theorem dissipation (r : Int) :
    12*(1-r^2)*8=2*(6*8-6*8*r^2) := by
  grind
#print axioms dissipation

-- Conditional score overlap with the centered quadratic.
theorem overlap (r : Int) :
    3*(4*(1+r^2)-2*r*(4*r))=2*(6*(1-r^2)) := by
  grind
#print axioms overlap

theorem factors : 2*6=12 ∧ 4*4=16 ∧ 2*16=32 ∧ 6^2*4*16=2304 := by
  decide +kernel
#print axioms factors

-- D^4 z^4 at z of order 1/D^2.
theorem exponents (D : Nat) : (D^2)^4=D^4*D^4 := by
  rw [← Nat.pow_mul, ← Nat.pow_add]
#print axioms exponents

end R2585Soft

namespace Packing2512

-- Denominators cleared in the grid argument of section 8.
theorem stripBudget (k : Nat) :
    2*k^2*(2*k^3)*(8*k^4)=32*k^9 := by grind
#print axioms stripBudget

theorem diameterBudget (k : Nat) : (2*k^3)^2 = k^2*(2*k^2)^2 := by grind
#print axioms diameterBudget

theorem retained (x : Int) (h : 0 ≤ x) : 6*x-x ≥ 4*x := by omega
#print axioms retained

theorem groups (r : Int) (h : 1 ≤ r) :
    4*r-2*r ≥ 1 ∧ (4*r-2*r=2*r) := by omega
#print axioms groups

theorem massDenominator (r k : Nat) (h : r ≤ k^2) :
    8*r*k^4 ≤ 8*k^6 := by
  calc
    _ ≤ 8*k^2*k^4 := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ h)
    _ = 8*k^6 := by grind
#print axioms massDenominator

theorem separation (x y g : Int) (h : 2*g ≤ x) (e : x ≤ y+g) : g ≤ y := by omega
#print axioms separation

theorem logarithmicTail (n : Nat) : n^3*n^5 = (n^4)^2 := by grind
#print axioms logarithmicTail

theorem varianceCost (k : Nat) :
    (8*k^6)^2 * (32*k^9)^2 = 65536*k^30 := by grind
#print axioms varianceCost

end Packing2512

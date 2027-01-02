import Std

/- Arithmetic checks for the conditional mathematical argument in plan-2524-I.md.
   No Yang-Mills assumption is imported. -/
namespace Soft2526

theorem nullExpansion (a c d : Int) :
    (a + 2*c + d) - (a - 2*c + d) = 4*c := by
  omega
#print axioms nullExpansion

theorem boostBudget (n : Int) :
    2*n*3 - 2 = 2*(3*n - 1) ∧
    5*(2*n-1) + (3*n-1) - 15*n = -(2*n+6) ∧
    5*(n-1) + (3*n-1) - 10*n = -(2*n+6) ∧
    (4*n+4)-(2*n+6) = 2*n-2 := by
  omega
#print axioms boostBudget

theorem weightedSum (n : Nat) (hn : 4 ≤ n) :
    4*n < 6*(n-1) ∧ (4 : Nat) < 2*3 ∧ 2*4 < (2*5 : Nat) := by
  omega
#print axioms weightedSum

theorem normalization :
    2+3 = (5 : Nat) ∧ 5+3 = (8 : Nat) ∧ 5+5 = (10 : Nat) ∧
    3*5 = (15 : Nat) ∧ 15-5 = (2*5 : Nat) ∧ 3*6 = (18 : Nat) := by
  decide +kernel
#print axioms normalization

theorem excessWindow (s n : Nat) (hs : 1 ≤ s) :
    s+1+(n+2) = s+(n+3) ∧ s+(n+3) < s+(n+4) ∧
    n+2 < s+(n+4) ∧ n+4 ≤ 4*(n+1) ∧
    (3*(s+(n+4)) ≤ 4*s ↔ 3*(n+4) ≤ s) := by
  omega
#print axioms excessWindow

theorem jumpDistance :
    (3/4 : Rat)/(1/2) = 3/2 ∧
    (3/4 : Rat)*(1+1/3) = 1 ∧ (1/2 : Rat) / 8 = 1/16 ∧
    (2 : Nat)^5 = 32 := by
  decide +kernel
#print axioms jumpDistance

theorem jointPlateau (x y t d : Int) (hd : 0 < d)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hxt : x ≤ t-2*d) (hyt : y ≤ t-2*d) :
    -(t-d) < x-y ∧ x-y < t-d := by
  omega
#print axioms jointPlateau

theorem timeMargins :
    (0 : Rat) < 1 ∧ (1 : Rat) < 2 ∧ (2 : Rat) < 5/2 ∧ (5/2 : Rat) < 3 ∧
    (3 : Rat) < 4 ∧ (1/2 : Rat) + 1/4 < 1 := by
  decide +kernel
#print axioms timeMargins

theorem productBudget :
    (2 : Rat) - 2*(1/2) = 1 ∧ (2 : Rat) + 1/2 = 5/2 ∧
    (1 : Rat) - 2*(1/4) = 1/2 ∧ (1 : Rat) - 1/4 = 3/4 := by
  decide +kernel
#print axioms productBudget

theorem replicaDifference (a b x y : Int) :
    (a-b)*(x-y) = a*x + b*y - a*y - b*x := by
  simp only [Int.sub_mul, Int.mul_sub]
  omega
#print axioms replicaDifference

theorem obstructionPowers (n : Int) :
    2*n-(n-1) = n+1 ∧ (n+1)+(n-1) = 2*n ∧ 2*n+6 > 2*n := by
  omega
#print axioms obstructionPowers

theorem stapleGeometry :
    2*((4 : Nat)-1) = 6 ∧ 6*3 = (18 : Nat) ∧ (6 : Nat)-1 = 5 ∧
    5^2 + 1^2 = (26 : Nat) ∧ (5 : Nat)^2 < 26 ∧ (2 : Nat) * 2 > 3 := by
  decide +kernel
#print axioms stapleGeometry

theorem reserveInQuarters (s n : Nat) (hs : 1 ≤ s) :
    4*(s+1) + 4*(n+2) = 4*(s+n+3) ∧
    4*(s+n+3) + 3 + 1 = 4*(s+n+4) ∧
    4*(s+1) + 1 ≤ 4*(s+n+4) ∧
    4*(n+2) + 1 ≤ 4*(s+n+4) := by
  omega
#print axioms reserveInQuarters

theorem boostFourthMoment :
    3*4-1 = (11 : Nat) ∧
    (5 : Rat)*(1-1/4)+11/4 = 13/2 ∧
    (5 : Rat)+13/2-15 = -7/2 ∧ (2 : Rat)-1/4 = 7/4 := by
  decide +kernel
#print axioms boostFourthMoment

theorem radiativePowers (d : Int) :
    2*(d+1) - 10 = 2*(d-4) ∧ 3*(d+1)-15 = 3*(d-4) ∧
    6-5 = (1 : Int) ∧ 3*6-15 = (3 : Int) ∧ (2 : Int) < 3 := by
  omega
#print axioms radiativePowers

theorem thresholdMargins (m : Nat) :
    2*(5+m) = 10 + 2*m ∧ 5+m < 2*(5+m) ∧
    5+5 = (10 : Nat) ∧ 2*(5+5) = (20 : Nat) ∧
    (2 : Nat) < 3 ∧ 3 < (4 : Nat) := by
  omega
#print axioms thresholdMargins

end Soft2526

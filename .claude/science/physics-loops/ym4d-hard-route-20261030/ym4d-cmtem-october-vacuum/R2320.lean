import Std

-- Lean 4.36.0, finite multiplicity and character checks for FINISH row 2320.
namespace R2320

theorem deckOrder : (2 : Nat)^4 = 16 := by decide
#print axioms deckOrder

theorem siteScale (d : Nat) : (2*d)^4 = 16*d^4 := Nat.mul_pow 2 d 4
#print axioms siteScale

theorem torusSurplus : (2 : Nat)^4 - 1 = 15 := by decide
#print axioms torusSurplus

def orderedFaces := (List.range 4).flatMap fun i =>
  ((List.range 4).filter (fun j => decide (i < j))).map fun j => (i, j)

theorem axisPairs : orderedFaces.length = 6 := by decide
#print axioms axisPairs

theorem localCounts :
    (4 : Nat)*3*2*1 = 24 ∧ 1+4*4 = 17 ∧
    2*orderedFaces.length = 12 ∧ 2*4 = 8 ∧ 4*4 = 16 := by decide
#print axioms localCounts

theorem curlCountingBound : (4 : Nat) * (2 * (4-1)) = 24 := by decide
#print axioms curlCountingBound

theorem pathLengthAllowance : (8 : Nat) + 1 + 24 + 1 < 40 := by decide
#print axioms pathLengthAllowance

-- The 4 coordinate directions and the 3 real colors have separate roles.
theorem su2NormalCountExample :
    3 * (4 * (3 * 2)^4 - ((3 * 2)^4 - 2^4)) =
    2^4 * (3 * (3 * 3^4 + 1)) := by decide
#print axioms su2NormalCountExample

end R2320

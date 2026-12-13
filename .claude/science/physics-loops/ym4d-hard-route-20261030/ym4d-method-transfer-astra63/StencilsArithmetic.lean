/- Numerical margins only for XXXVI–XXXVIII. -/
namespace R2456
theorem scalarStep :
    (2:Nat) * 4 = 8 ∧ 8 * 2 * 2 = 32 ∧ 32 ≤ 40 ∧
    4 * (1 + 2 + 2) < 3 * 16 ∧ 4 * 2 < 3 * 4 ∧
    15*256 ≥ 16*32 ∧ 2^8 < 2^12 ∧ 6*4 = 24 := by decide
#print axioms scalarStep
theorem stencilPowers :
    (80:Nat)*100 < 90*100 ∧ 80*9 = 90*8 ∧
    19*9 > 20*8 ∧ 19 < 20 ∧ 40*2 = 80 ∧
    40-7 > 4+1+12 ∧ 40-2=38 ∧ 2*19=38 ∧
    40-3=37 ∧ 19>1+4+12 ∧ 37>2+4+12 ∧
    19>3+12 ∧ 40>2+2*3+12 ∧ 12>8 := by decide
#print axioms stencilPowers
theorem scalarMaxwell :
    (8:Nat)-2=6 ∧ 6-2=4 ∧ 2+2=4 ∧
    4*3/2=6 ∧ 6*3=18 ∧ 18/2=9 ∧
    4+4=8 ∧ 4+5=9 := by decide
#print axioms scalarMaxwell
end R2456

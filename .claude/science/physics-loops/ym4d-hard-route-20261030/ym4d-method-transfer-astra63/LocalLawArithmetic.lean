/- Powers and dimensional margins for XXXIV–XXXV. -/
namespace R2456
theorem localLawPowers :
    (2:Nat)*16=32 ∧ 2*8=16 ∧ 6+2=8 ∧ 2+2*2+6≤16 ∧
    7+1=8 ∧ 7>4 ∧ 6>2 ∧ 3+2*2+9=16 ∧
    3+2+11=16 ∧ 11>4 ∧ 9>2 := by decide
#print axioms localLawPowers
theorem informationPowers :
    (4:Nat)+4=8 ∧ 8/2=4 ∧ 5+4=9 ∧
    3*4=12 ∧ 12>9 ∧ 8<9 ∧ 2^3=8 := by decide
#print axioms informationPowers
end R2456

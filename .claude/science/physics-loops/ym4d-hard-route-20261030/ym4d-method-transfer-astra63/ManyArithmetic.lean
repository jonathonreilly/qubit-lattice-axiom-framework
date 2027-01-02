/- Numerical margins and count in XXXIX–XL only. -/
namespace R2456
theorem blankCost :
    (4:Nat)^4 + 4^3 + 4^2 + 4 + 1 = 341 ∧ 2*2 = 4 := by decide
#print axioms blankCost
theorem manyPowers :
    (19:Nat)*25 < 20*24 ∧ 19*9 > 20*8 ∧ 80*9 = 90*8 ∧
    4+1<9 ∧ 9<10 ∧ 10<12 ∧ 12<20 ∧ 2*12>20 ∧
    80=40*2 ∧ 2*2+1<3*2 ∧ 1<2 ∧ 2*3+1<40 ∧
    40>4+9+26 ∧ 40>4+3+26 ∧ 80>4+6+26 ∧
    40>9+30 ∧ 26>4*4 ∧ 15>2 ∧ 80>40+6 := by decide
#print axioms manyPowers
theorem boxMargins :
    (1:Nat)*5<2*3 ∧ 5<10 ∧ 4<5 ∧ 3<4 ∧ 2*3*1<10 ∧
    4+4 = 8 ∧ 8-4=4 ∧ 2+6-4=4 ∧ 2*2=4 := by decide
#print axioms boxMargins
end R2456

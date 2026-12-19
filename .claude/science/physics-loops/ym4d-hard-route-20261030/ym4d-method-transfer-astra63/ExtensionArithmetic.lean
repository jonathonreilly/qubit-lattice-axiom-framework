/- Row 2456. Only fixed counting and error-budget arithmetic. -/
namespace R2456
theorem circleEntropies :
    (2:Nat) * 2 = 4 ∧ 2 * 100 = 200 ∧
    4 + 2 = 6 ∧ 4 - 2 = 2 ∧ 2 * 4 = 8 := by decide
#print axioms circleEntropies
theorem doubledCube :
    (2:Nat)^4 = 16 ∧ 2*(2^3+2^2+2+1)=30 ∧
    100*30=3000 ∧ 200*30=6000 := by decide
#print axioms doubledCube
theorem extensionCounts :
    (10:Nat)>2*4 ∧ 20+4=24 ∧ 2^4*24=384 ∧
    3+4<10 ∧ 2*4<10 ∧ 2*2≤4 := by decide
#print axioms extensionCounts
theorem extensionErrors :
    (4:Nat)+6=10 ∧ 30-4=26 ∧ 10<26 ∧ 4+4+1<30 ∧
    4+4+1<80 ∧ 4<6 ∧ 4*2<30 := by decide
#print axioms extensionErrors
end R2456

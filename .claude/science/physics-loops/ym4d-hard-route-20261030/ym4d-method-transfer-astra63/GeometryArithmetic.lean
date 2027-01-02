/- Row 2456. Small deterministic counts and margins in XXVI. -/
namespace R2456
theorem guardRadii :
    (12:Nat)>2 ∧ 24-12>2 ∧ 24+1≤30 ∧ 30+1<100 ∧
    100>4+1+2 ∧ 100>4*3 ∧ 3*2=6 ∧ 2*4=8 := by decide
#print axioms guardRadii
theorem placementRoom :
    (5:Nat)>4 ∧ 10>4 ∧ 2*10<100 ∧ 10*(1+1)<100 ∧
    2*4<10 ∧ 2*4*3<100 ∧ 3*100>2*100+4*3 := by decide
#print axioms placementRoom
theorem localConditions :
    (2:Nat)^4=16 ∧ 2*4<10 ∧ 20+4=24 ∧
    1000>4*20+4*12 ∧ 3*1000>4*20+4*12 ∧
    4^4=256 ∧ 8+4+2+1=15 := by decide
#print axioms localConditions
end R2456

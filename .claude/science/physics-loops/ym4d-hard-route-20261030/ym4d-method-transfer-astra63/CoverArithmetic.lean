/- Fixed numerical slack in the rectangular-cover and symmetry arguments. -/
namespace R2456
theorem coverMargins : (2:Nat)*4<100 ∧ 100<150 ∧
    3*100+400<400*1000/100 ∧
    (1*1000+1*400)*2*100 < 400*1000 ∧ 2*3<10 ∧
    3*(64+4)<4*64 ∧ 4<64 ∧ 2<3 ∧
    4*100<1000 ∧ 3*100<1000 ∧ 4<1000 := by decide
#print axioms coverMargins
theorem deckParity : ((0:Nat)+1)%2=1 ∧ (1+1)%2=0 ∧
    (0+1+1)%2=0 ∧ (1+1+1)%2=1 ∧ 2*2=4 ∧ 2^3=8 ∧ 2^4=16 ∧
    2+1=3 := by decide
#print axioms deckParity
theorem coverVacancy : (2:Nat)*1000 < 5*(1000-2) ∧
    2*10 < 5*10 ∧ 3*(10-1) > 2*10 ∧
    (1000-2)*10>3*1000 ∧ 2^11>4 ∧ 4<8 ∧ 1<2 := by decide
#print axioms coverVacancy
end R2456

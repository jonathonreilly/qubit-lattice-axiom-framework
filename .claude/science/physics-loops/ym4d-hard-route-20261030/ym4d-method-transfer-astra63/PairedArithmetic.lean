/- Fixed margins in XXXI only. -/
namespace R2456
theorem pairedSpectralExponents :
    (2:Nat) + 1 = 3 ∧ 2*1+1*4=3*2 ∧
    8=2*4 ∧ 4*2=8 ∧ 4*100>1 ∧ (4:Nat)>3 := by decide
#print axioms pairedSpectralExponents
theorem pairedLocations :
    (10000:Nat)/2-2>2*10000/5 ∧ 5*2=10 ∧
    1000>12*3 ∧ 3*(10-2)>2*10 ∧
    2*10<100 ∧ 10000>1000 := by decide
#print axioms pairedLocations
theorem pairedVacancyConstants :
    (2:Nat)*2=4 ∧ 4+4=8 ∧ 2*2*2*2=16 ∧
    4*100<500 ∧ 500<1000 ∧ 2<500 := by decide
#print axioms pairedVacancyConstants
end R2456

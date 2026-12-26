/- Fixed constants only for 520-539. -/
namespace R2456
theorem spectrumMargins :
    (3:Nat) < 2*2 ∧ 2*2 < 5 ∧ 2^3=8 ∧ 2*4=8 ∧ 2*8=16 ∧
    2*100<8*100 ∧ 4*32<2*100 ∧ 4<2^11 ∧ 2*2<8 := by decide
#print axioms spectrumMargins
theorem collarFractions :
    (1:Nat)*100 < 2*100 ∧ 32 < 100 ∧ 8 < 32 ∧ 2*32 < 100 ∧
    4*2=8 ∧ 8*2=16 ∧ 2*2*2=8 ∧ (8-4-1 : Nat)>0 := by decide
#print axioms collarFractions
theorem entropySplit :
    (1:Nat)+2+2*2=7 ∧ 2^3=8 ∧ 2^2=4 ∧ 3+1=4 ∧
    1+2=3 ∧ 2*2=4 ∧ 2*3=6 ∧ 4*2=8 := by decide
#print axioms entropySplit
theorem centralCount :
    (1:Nat)+3+3+1=8 ∧ 2-2*1=0 ∧ 2+3>0 ∧ (2:Nat)^3=8 ∧
    1*2<4 ∧ 1*4<5 ∧ 2*4=8 := by decide
#print axioms centralCount
end R2456

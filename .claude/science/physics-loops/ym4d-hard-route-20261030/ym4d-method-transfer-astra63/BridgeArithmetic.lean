/- Fixed constants of XLIX through LI. -/
namespace R2456
theorem compareClassical : (6:Nat) < 2^6*(1+1) ∧ 1<8 ∧ 3>2 ∧
    1 < 16 ∧ 2^3<16 ∧ 4^2=16 ∧ 2^4=16 := by decide
#print axioms compareClassical
theorem periodMargins : (2:Nat)^15+2*(2^12+2)+1 < 11*2^12 ∧
    8*2<8*8 ∧ 2*1+2=4 ∧ 4*2=8 ∧ 3*4=12 ∧
    3+3=6 ∧ 4*3=2*6 ∧ 2+4=6 ∧
    2*2=4 ∧ 2*3=6 ∧ 2<3 ∧ 3<4 := by decide
#print axioms periodMargins
theorem bridgeStrict : (40:Nat)*(40*100) < 41*(40*100-11*8) ∧
    41*8*12<40*100 ∧ 70*100<100^2 ∧
    66*41^2 < 70*40^2 ∧ (11:Nat)*(8+4*4+2*4^2+4^3)=66*20 ∧
    7*100=70*10 ∧ 7<10 ∧ 16-1=15 := by decide
#print axioms bridgeStrict
end R2456

/- Small scalar thresholds and powers for (152)-(171). -/
namespace R2456
theorem travelScales : (2:Nat)*10<32 ∧ 2*8<32 ∧ 2*6<32 ∧ 2*5<32 ∧
    2*4<32 ∧ 4≤10 ∧ 2*3+4=10 ∧ 2+2*3=8 ∧ 3*3=9 := by decide
#print axioms travelScales

theorem travelMass : (4:Nat)^2=16 ∧ 4*4=16 ∧ 4*2=8 ∧
    64/16-1-1=64/32 ∧ 3+3-4=2 ∧ 3-1=2 ∧
    2*4=8 ∧ 2*3>4 ∧ 2*1<4 ∧ 8*3<7*4 ∧ 3*2>4 ∧ 2+1=3 := by decide
#print axioms travelMass

theorem travelCuts : (16:Nat)/8=2 ∧ 16/4=4 ∧
    8/2+2=6 ∧ 3*8=24 ∧ 2*4=8 ∧ 4*2=8 ∧ 3*2=6 ∧
    2*1<3 ∧ 4-2=2 ∧ 4*3=12 ∧ 3*2*2=12 := by decide
#print axioms travelCuts

theorem travelDims : (3:Nat)^2=9 ∧ 2+2=4 ∧ 2-1=1 ∧
    4-1=3 ∧ 4*4=16 ∧ 2^(3:Nat)=8 ∧ 2+1+1=4 ∧ 4*2=8 := by decide
#print axioms travelDims
end R2456

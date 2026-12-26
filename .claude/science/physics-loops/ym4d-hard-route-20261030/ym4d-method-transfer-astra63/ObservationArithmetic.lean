/- Small integer checks in the four-measurement and twisted trace arguments. -/
namespace R2456
theorem bandCuts : (2:Nat)*4=8 ∧ 2*2=4 ∧
    2^3=8 ∧ 2^4=16 ∧ 4*3=12 := by decide
#print axioms bandCuts

theorem fitMargins : (2:Nat)+2=4 ∧ 2+2*3=8 ∧ 2*8<32+1 ∧
    3+1=4 ∧ 3-2=1 := by decide
#print axioms fitMargins

theorem tubeFactors : (3:Nat)*3=9 ∧ 9-3=6 ∧
    6+3=9 ∧ 9-6=3 ∧ 12/2=6 ∧ 2*3=6 := by decide
#print axioms tubeFactors

theorem fourProducts : (4:Nat)*2=8 ∧ 2*2*2=8 ∧ 4*2=2*4 ∧
    2*4*4=32 ∧ 3*4=12 := by decide
#print axioms fourProducts

theorem interpolationOrder : (2:Nat)*200>3*100 ∧ 4*(200-1)+1=797 ∧
    797>200 ∧ 4*2=8 := by decide
#print axioms interpolationOrder
end R2456

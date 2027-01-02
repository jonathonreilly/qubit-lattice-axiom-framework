/- Coefficients of inequalities in XLIII only. -/
namespace R2456
theorem arcs :
    (4:Nat)+2=6 ∧ 4*6=24 ∧ 4+6=10 ∧ 1<24 ∧
    8<24 ∧ 4*2=8 ∧ 2+1+1+1=5 ∧ 1+1=2 ∧
    1+6/2>1 ∧ 2*2 = 4 ∧ 3*3 = 9 ∧ 16*6=96 := by decide
#print axioms arcs
theorem arcGapBounds :
    (1:Nat)*2 < 4 ∧ 2*10=20 ∧ 2*4<4*6 ∧
    2*1≤6 ∧ 4<5 ∧ 4<6 ∧ 4+5<10 := by decide
#print axioms arcGapBounds
end R2456

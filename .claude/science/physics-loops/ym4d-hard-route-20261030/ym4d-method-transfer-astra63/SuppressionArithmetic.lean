/- Fixed inequalities of XLVII and XLVIII. -/
namespace R2456
theorem recordPowers : (2:Nat)+2=4 ∧ 1+1=2 ∧
    2*25+2<100 ∧ 16*4+4<100 ∧
    4*2=8 ∧ 2*2=4 ∧ 1+2=3 := by decide
#print axioms recordPowers
theorem defectFactor : (2:Nat)^4=16 ∧ (1:Nat)*16=16 ∧
    2*2<100 ∧ 4+1<100 ∧ 2+2=4 := by decide
#print axioms defectFactor
end R2456

/- Exponents and normalization, XLI–XLII only. -/
namespace R2456
theorem traceConstants :
    (2:Nat)*2*2 = 8 ∧ 8*3=24 ∧ 11*8*3=11*24 ∧ 3*3=9 ∧
    (2:Nat)+2=4 ∧ 3*2>4 ∧ 4+4=8 ∧ 2*2=4 := by decide
#print axioms traceConstants
theorem offsetScales :
    (250:Nat)*80=20000 ∧ 2*10000=20000 ∧
    (250-1)*25 > 24*250 ∧ (250-1)*500 < (500-1)*250 ∧
    (10000-80)*25>24*10000 ∧ 3+1=4 ∧ 3<4 ∧ 2≤3 := by decide
#print axioms offsetScales
end R2456

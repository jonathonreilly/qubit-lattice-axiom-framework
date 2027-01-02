/- Scale comparisons in XVII. -/
namespace R2456
theorem symbolMargins : (2:Nat)^14 - 2*2^12 = 2^13 ∧
    2*2^12 = 2^13 ∧ 4*1024 < 2^13 ∧
    4-1 ≥ 2 ∧ 4+1 < 8 ∧ 4 ≤ 64 ∧ 4*2=8 ∧
    12>2+2 ∧ 2*2<100 ∧ 3<4 ∧ 2*4=8 := by decide
#print axioms symbolMargins
theorem symbolDoubling : (2:Nat)^4=16 ∧ 2*16=32 ∧
    16*1-1=15 ∧ 4<9 ∧ 4*4=16 ∧ 2^3=8 := by decide
#print axioms symbolDoubling
end R2456

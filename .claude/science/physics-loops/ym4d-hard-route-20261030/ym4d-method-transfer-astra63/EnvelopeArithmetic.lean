/- Only fixed constants of XLVI -/
namespace R2456
theorem envelopeRates : (2:Nat)^12=4096 ∧
    2^10=1024 ∧ 2^8=256 ∧
    16*32=512 ∧ 15*320>512 ∧ 256<320 ∧
    320<4096 ∧ 16<32 ∧ 8<32 ∧ 40-3=37 ∧
    37*1024 > 2*40*320 := by decide
#print axioms envelopeRates
theorem envelopeWeights : (16:Nat)^2*4 > 17^2*3 ∧
    4 < 3*16 ∧ 2*16=32 ∧ 2+1=3 ∧ 16+1=17 ∧
    8<9 ∧ 7+1=8 ∧ 16-1=15 := by decide
#print axioms envelopeWeights
end R2456

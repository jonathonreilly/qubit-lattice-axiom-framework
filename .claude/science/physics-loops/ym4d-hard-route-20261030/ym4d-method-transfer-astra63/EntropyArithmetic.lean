/- Constants for (197)–(201). -/
namespace R2456
theorem entropyWeights : (2:Nat)^4=16 ∧ 16-1=15 ∧ 4*16=64 ∧ 2*8=16 ∧ 2^3=8 ∧
  2^3<2^4 ∧ 128=64*2 ∧ 2^22=8*2^19 ∧ 39=1+2*19 ∧ 128*2<2^22 ∧
  78=39*2 ∧ 78*3200<2^19 ∧ 5^3<2*4^3 ∧ 1600=100*16 ∧ 3200=2*1600 := by decide
#print axioms entropyWeights
theorem entropyBands : (16:Nat)/2=8 ∧ 8/2 - 2=8/4 ∧ 2^23=2*2^22 ∧
  2*2=4 ∧ 1+2=3 ∧ 2*15<32 ∧ 19>2 ∧ 4-3=1 := by decide
#print axioms entropyBands
end R2456

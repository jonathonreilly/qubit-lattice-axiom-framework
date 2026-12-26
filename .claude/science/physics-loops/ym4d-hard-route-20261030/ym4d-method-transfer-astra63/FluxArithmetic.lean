/- Fixed exponents and counts in XXVIII--XXX only. -/
namespace R2456
theorem rectangularPrices :
    (2:Nat)^3=8 ∧ 2^4=16 ∧ 4*36=144 ∧
    36*32=288*(36-32) ∧ 288=4*72 ∧ 36<72 ∧
    36<288 ∧ 288*2=576 ∧ 36<100 ∧ 32<36 ∧
    4*36*8>32 ∧ 2*16*8=256 := by decide
#print axioms rectangularPrices
theorem gaussianPowers :
    (4:Nat)*3-3=9 ∧ 4*4=16 ∧
    4+2+7=13 ∧ 2*13<32 ∧ 2*(7+2)<32 ∧
    4*8=32 ∧ 4+1+7=12 ∧ 2*12<32 ∧
    4*576+2*32<32*576 := by decide
#print axioms gaussianPowers
theorem sectorSizes :
    (2:Nat)*4=8 ∧ 4/2=2 ∧ 1+2=3 ∧
    4*2=2^3 ∧ 2^2=4 ∧ 3*3=9 ∧
    2^3-1=7 ∧ 3*2=6 := by decide
#print axioms sectorSizes
theorem gapTestScalars :
    (2:Nat)*2-1=3 ∧ 2*8=16 ∧
    4^2=16 ∧ 2*4=8 ∧ 2*2=4 ∧
    40<1000 ∧ 2*6<40 ∧ 6<10 ∧ 2*3<10 ∧
    2*10<100 ∧ 2*1<3 := by decide
#print axioms gapTestScalars
end R2456

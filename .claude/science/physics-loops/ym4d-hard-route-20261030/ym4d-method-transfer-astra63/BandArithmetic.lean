/- Fixed collar, cutoff and determinant comparisons in X. -/
namespace R2456
theorem widthExponents : (80:Nat)<100 ∧ 32*5=2*80 ∧
    2*2<5 ∧ 32*2<80 ∧ 4<12 ∧ 12-4>1+2 ∧ 20>12+1+1 ∧
    3*8>12 ∧ 4*5<3*8 ∧ 1*3<1*5 ∧ 3+1<6 ∧ 2*10<30 := by decide
#print axioms widthExponents

theorem gaugePower : (2:Nat)*(2+3*3)<32 ∧ 2*(2+2*3)<32 ∧
    2*(4+1+3)<32 ∧ 3+4*2<32 ∧ 4*3-3=9 ∧ 12-3=9 ∧
    4-2=2 ∧ 2+2=4 ∧ 3-1=2 ∧ 2+2*1=4 := by decide
#print axioms gaugePower

theorem wavePower : (5:Nat)+2-1=6 ∧ 8>3 ∧ 2*4=8 ∧
    4+8=2*6 ∧ 4-2+8=2*(6-1) ∧ 4-2*2+8=2*(6-2) ∧
    1+1=2 ∧ 2*2=4 ∧ 2+2*3=8 := by decide
#print axioms wavePower

theorem seamWindows : (2:Nat)*2<16 ∧ 2*2<8 ∧ 1*8<16 ∧
    3*10>4*5 ∧ 2*3=6 ∧ 3*2=6 ∧ 2*4>5 ∧ 5*2=10 := by decide
#print axioms seamWindows
end R2456

/- Fixed inequalities for the mirror, separated tests, trace, and walls. -/
namespace R2456
theorem mirrorRadii : (2:Nat)^11 = 2048 ∧ 2^16 / 2^11 * 4 ≥ 64 ∧
    5 < 8 ∧ 5*64 < 64*8 ∧ 4+2+1 < 16 ∧ 2^14 > 2*(600+10+2) := by decide
#print axioms mirrorRadii
theorem separatedTests : (4:Nat)<100 ∧ 2^4=16 ∧
    1000/4>2*16+2 ∧ 1000/2-2*16-2>1000/4 ∧
    100<200-10 ∧ 3*200=600 ∧ 4/2=2 ∧ 2+1 < 4 ∧ 3-1=2 := by decide
#print axioms separatedTests
theorem collarExtension : (4:Nat)>3 ∧ 2*2=4 ∧ 2^4=16 ∧
    4+2+1+1 ≤ 10 ∧ 8+1<10 ∧ 10+2<20 ∧ 20 < 100 ∧
    8*(32+100) < 32*100 ∧ 5>2*2 ∧ 2*2*2=8 ∧ 8-4=4 ∧ 4/2=2 := by decide
#print axioms collarExtension
end R2456

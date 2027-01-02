/- Fixed inequalities through (196). -/
namespace R2456
theorem recordSizes : (5:Nat)>4 ∧ 2*5<12 ∧ 2*10+2<2^14 ∧ 200+1=201 ∧
    4+2<10 ∧ 4*2=8 ∧ 2*2=4 := by decide
#print axioms recordSizes
theorem squaredLossPowers : (12:Nat)*2=24 ∧ 24*2=48 ∧ 48*4=192 ∧ 192*2=384 ∧ 5>4 ∧
    2*3>4 ∧ 8*2=16 ∧ 4/2=2 ∧ 2^4=16 := by decide
#print axioms squaredLossPowers
theorem recordThreshold : (4:Nat)^3=64 ∧ 2000-64=1936 ∧
    100*(16+8*4^2+4*16^2+2*64^2)<1936^2 ∧ 2*2000>64 ∧
    70<100 ∧ 2*(2*2)=8 ∧ 2*8=16 := by decide
#print axioms recordThreshold
end R2456

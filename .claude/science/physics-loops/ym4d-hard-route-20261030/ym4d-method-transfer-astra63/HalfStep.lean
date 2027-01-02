namespace R2456.HalfStep

theorem square : 2*(2:Nat)=4 ∧ 2*4=8 ∧
    (4:Nat)=2*1+2 ∧ 2^2=4 ∧ 4^2=16 ∧ 2*2 ≤8 ∧ 4*2=8 ∧
    8*2=16 ∧ 3*2^3=24 := by decide +kernel
#print axioms square

theorem gauges : 4 ≤ (2:Nat)*2 ∧ 4*2=8 ∧ 2*4=8 ∧
    16*(2*2)=64 ∧ (4:Nat)≤8 ∧ 8*2=16 ∧ 4*64=256 := by decide +kernel
#print axioms gauges

end R2456.HalfStep

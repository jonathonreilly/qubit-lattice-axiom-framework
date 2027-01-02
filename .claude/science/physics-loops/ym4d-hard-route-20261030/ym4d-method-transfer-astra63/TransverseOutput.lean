namespace R2456.TransverseOutput

theorem frame (x y : Int) : - (x+y) + (x-y) = -2*y := by omega
#print axioms frame
theorem trans : 4*4-4=12 ∧ 12/4=3 ∧ (4*2)/4=2 ∧ 2*3=2*3 ∧ 3-2=1 := by decide +kernel
#print axioms trans
theorem angular : 2*2+2*2=8 ∧ 8/2=4 ∧ 4*2=8 ∧ 4*6=24 ∧ 6*2=3*4 := by decide +kernel
#print axioms angular
theorem gaussian : 4^3*2*2=4*64 ∧ 3*64=2*96 ∧ 96=6*16 ∧ 3*16=48 ∧ 6-3=3 := by decide +kernel
#print axioms gaussian
theorem tensor : 3*24-24=48 ∧ 2*8=16 ∧ 6*2*2=3*8 ∧ 3*2*2=12 := by decide +kernel
#print axioms tensor
theorem bounds : (2:Nat)+2=4 ∧ 6-2=4 ∧ 4-2=2 ∧ 1+2=3 := by decide +kernel
#print axioms bounds

end R2456.TransverseOutput

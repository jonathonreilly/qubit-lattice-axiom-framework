namespace R2456.RayGrid

theorem geometry :
    (200:Nat)^2-10^2>190^2 ∧ 190-1>2*90 ∧
    210+1<2*110 ∧ (800:Nat)^2-10^2>790^2 ∧ 790-4>2*390 ∧
    840+4<2*430 ∧ 390-110>4 ∧ 430-90<400 ∧
    16*80-440>40 ∧ 90-1>80 ∧
    430+4<440 ∧ 390-4>80 := by decide +kernel
#print axioms geometry

theorem grid :
    (80:Nat)>40 ∧ 2*80-80>40 ∧
    2*2*(2*50+2*2)<(40-2)^2 ∧ 4<40 ∧ 1+4<10 := by decide +kernel
#print axioms grid

theorem exponent :
    (2:Nat)*3=4+2 ∧ 1+2=3 ∧ 2*2=4 ∧
    3*3+2*2=13 ∧ 2*3>4 ∧ 2+2=4 := by decide +kernel
#print axioms exponent

end R2456.RayGrid

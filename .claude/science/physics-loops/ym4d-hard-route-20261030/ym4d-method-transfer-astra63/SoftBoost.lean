namespace R2456.SoftBoost

theorem exps : (2:Nat)^2=4 ∧ 2*2=4 ∧ 4+1=5 ∧
    2+3=5 ∧ 3+1=4 ∧ 2+2=4 ∧ 3-1=2 ∧ 2+1=3 ∧
    1+1=2 ∧ 1+2=3 ∧ 2-1=1 ∧ 2*3=6 ∧ 2*2+1=5 := by decide +kernel
#print axioms exps

-- a=y²F, b=y³F', c=y⁴F'', d=y⁴∫|p|²exp(-yE)
theorem radial (a b c d : Int) :
   2*(2*a+b)+(3*b+c)-2*(2*a+b)-(3*b+d) = c-d := by omega
#print axioms radial

theorem endpoints (r l : Int) :
   2*(r+l) - 2*(r-l) = 4*l ∧
   2*(r+l) + 2*(r-l) = 4*r := by omega
#print axioms endpoints

theorem coeff (k : Nat) : (2*k+1)+1=2*k+2 ∧
    2*(k+1)=2*k+2 ∧ 2*k+2-1=2*k+1 := by omega
#print axioms coeff

theorem constants : (4:Nat)*2=8 ∧ 4*4=16 ∧ 2*16=32 ∧
    2*32=64 ∧ 8*8=64 ∧ 2*4=8 ∧ (2*2)*2=8 ∧
    2*2+2=6 ∧ 2*(2+1)=6 ∧ 1+2+3=6 := by decide +kernel
#print axioms constants

end R2456.SoftBoost

namespace R2456.RadialExchange

theorem derivatives : 2+4=6 ∧ 2*4=8 ∧ 4*6=24 ∧ 4*2*3=24 ∧ 4+2=6 ∧ 2*2=4 := by decide +kernel
#print axioms derivatives
theorem volterra (a b c : Int) : a+6*b+8*c=a+2*b+4*b+2*4*c := by omega
#print axioms volterra
theorem steps : 6-4=2 ∧ 4-2=2 ∧ 6>4 ∧ 2*4=8 ∧ 2*3=6 ∧ 4-1=3 := by decide +kernel
#print axioms steps
theorem composition : (2:Nat)*4=8 ∧ 8*2=16 ∧ 1+1+1=3 ∧ 2-1=1 ∧ 1+2=3 ∧ 2*2*2=8 := by decide +kernel
#print axioms composition
theorem high (j : Nat) : 2*(j+1)+2=2*j+4 ∧ 2*(j+2)=2*j+4 := by omega
#print axioms high
theorem hankel : (2:Int)-4= -2 ∧ 1-2= -1 ∧ -4+2 = -2 ∧ 4*2=8 := by decide +kernel
#print axioms hankel

end R2456.RadialExchange

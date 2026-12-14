namespace R2456.TraceRow

theorem mixed : (-(1:Int))*(-1)=1 ∧ (-2)*2*(-1)=4 ∧ 8/2=4 ∧ -4*(-1)=4 ∧ 2*6=4*3 := by decide +kernel
#print axioms mixed
theorem laplace : (2:Nat)+2=4 ∧ 4*6=24 ∧ 4*2=8 ∧ 3*2*2=3*4 ∧ 4*4=16 := by decide +kernel
#print axioms laplace
theorem cost : (2:Int)-1-1=0 ∧ 2-1-2= -1 ∧ 4-2-2=0 ∧ 4-2-1=1 ∧ 2-1=1 := by decide +kernel
#print axioms cost
theorem normalize : (3:Nat)*4=2*2*3 ∧ 24*3=36*2 ∧ 2*2=4 ∧ 1+1=2 := by decide +kernel
#print axioms normalize
theorem hess : -(4:Int)+2*2=0 ∧ (-2)*(-2)=4 ∧ 2*1=2 ∧ 4-2=2 ∧ (-2)*2= -4 := by decide +kernel
#print axioms hess
theorem sign (a b : Int) : 4*a+2*(b-a)=2*a+2*b := by omega
#print axioms sign

end R2456.TraceRow

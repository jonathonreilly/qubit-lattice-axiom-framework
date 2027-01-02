namespace R2456.DualRow

theorem normal (a b : Int) : a-2*a= -a ∧ -(a+b)= -a-b ∧ a-2*0=a := by omega
#print axioms normal
theorem reflection (x y : Int) :
   (-x)+y= -(x-y) ∧ -((-x)-y)=x+y ∧ -(x-2*x)=x := by omega
#print axioms reflection
theorem schur (a b c : Int) :
   16*(a-b)-c = 2*(8*a-8*b)-c := by omega
#print axioms schur
theorem phase : (-(1:Int))*(-1)=1 ∧ 2*2=4 ∧ 8=2*2*2 ∧ 2*4=8 ∧ 6-2=4 ∧ 2*8=16 ∧ 2^2=4 := by decide +kernel
#print axioms phase
theorem limits : (2:Int)-2+1=1 ∧ 2-2+3=3 ∧ 1+1-2=0 ∧ 8/2=4 ∧ 4*2=8 ∧ 1+2-2=1 := by decide +kernel
#print axioms limits

end R2456.DualRow

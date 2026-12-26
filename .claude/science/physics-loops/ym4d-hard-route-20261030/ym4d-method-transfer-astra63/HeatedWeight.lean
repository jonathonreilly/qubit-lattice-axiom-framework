namespace R2456.HeatedWeight

theorem orders : 2*1=2 ∧ 4*(2*1)=8 ∧ 2*2=4 ∧ 2+2=4 ∧
    (2:Nat)*2≤4 ∧ 2*2*1=4 ∧ 2*4=8 ∧ 4*2=8 ∧ 1*2=2 ∧
    2*2*2=8 ∧ 2 * 1+1=3 := by decide +kernel
#print axioms orders

theorem adjoint : (-1:Int)+4/2=1 ∧ 2*2-4=0 ∧ (-2)*2= -4 ∧
    (-2)*(-2)*(-1)= -4 ∧ 2+2=4 ∧ 2/2=1 ∧ -2+2=0 ∧
    (-1)*(-1)=1 ∧ 2-2=0 ∧ 2*2*2=8 ∧ 8/2=4 ∧ 4/2=2 ∧
    -2*2= -4 ∧ 2*(-2)*2-2*(-2)= -4 ∧ -2+1+1=0 := by decide +kernel
#print axioms adjoint

theorem reflection (b e : Int) :
  2*e-(2*e-b)=b ∧ b-2*e-(2*b-2*e)+b=0 ∧
  2*e-(2*b-2*e)=2*(2*e-b) ∧ 2*(2*e-b)-2*(2*e-b)=0 := by omega
#print axioms reflection

theorem shift (x m a : Int) :
  -4*a-2*m+2*(2*a+m)=0 ∧ 4*x-4*x=0 ∧ -2*a+2*a=0 := by omega
#print axioms shift

theorem clip (k d a : Int) :
  2*k*(d+a) - (d+a) - 2*k*d = (2*k-1)*a - d := by
   rw [Int.mul_add, Int.sub_mul, Int.one_mul]
   omega
#print axioms clip

end R2456.HeatedWeight

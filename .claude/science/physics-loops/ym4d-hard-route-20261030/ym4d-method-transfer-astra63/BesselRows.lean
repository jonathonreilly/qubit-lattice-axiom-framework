namespace R2456.BesselRows

theorem orders : 2+2=4 ∧ 4-2=2 ∧ 4+2=6 ∧ (2:Nat)*2*2=8 ∧ 2*8=16 ∧ 2*2=4 := by decide +kernel
#print axioms orders
theorem swap (a b x y : Int) : (a-b)*(x-y)=(b-a)*(y-x) := by
  have h : a-b= -(b-a) := by omega
  have k : x-y= -(y-x) := by omega
  rw [h,k,Int.neg_mul_neg]
#print axioms swap
theorem roots (a b x : Int) :
  (1+x*b)*(1+x*b)-4*x*b*(1-b) = 1+2*x*b*(2*b-1)+x*x*b*b ∧
  (2*b-1)^2+4*b*(1-b)=1 ∧
  (1+x*b*(2*b-1))^2+4*x*x*b*b*b*(1-b)=1+2*x*b*(2*b-1)+x*x*b*b := by
  constructor
  · grind
  constructor <;> grind
#print axioms roots
theorem cancel (u x : Int) :
  -(2*u)+2*(x+u)=2*x ∧ 2*(x+u)-2*u=2*x := by omega
#print axioms cancel
theorem small : 16>1 ∧ 2*2=4 ∧ 2+2=4 ∧ 4-2=2 ∧ 3+1=4 ∧ 2-2=0 := by decide +kernel
#print axioms small
theorem power (i j : Int) (h : i-j ≤ 2) :
  (2-i)+(2+j) ≥ 2 ∧ (2-i)+(2+j)-2 ≥ 0 := by omega
#print axioms power
theorem hilbert : 2*2-2=2 ∧ 2+1=3 ∧ (4:Int)-2=2 ∧ 2-4= -2 ∧ 4-6= -2 := by decide +kernel
#print axioms hilbert

end R2456.BesselRows

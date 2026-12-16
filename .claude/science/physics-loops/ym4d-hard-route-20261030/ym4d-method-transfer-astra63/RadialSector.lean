namespace R2456.RadialSector

theorem margins : (3:Nat)>2 ∧ 2*2=4 ∧ 2+1=3 ∧ 4>2 ∧
  2*4=8 ∧ 2*2=4 ∧ 4-1=3 ∧ 1+1=2 ∧ 2+2=4 ∧ 2-1=1 ∧ 2*1=2 := by decide +kernel
#print axioms margins

theorem brackets : (-2:Int)+2=0 ∧ -1+(-1)= -2 ∧ (-1)*(-1)=1 ∧
   (-1)*2= -2 ∧ -1+2=1 ∧ 2*2=4 ∧ 1+1=2 ∧ (-2)*(-2)=4 ∧
   (-2)*(-1)=2 ∧ 2+2=4 ∧ (-1)*(-2)=2 ∧ 4/2=2 := by decide +kernel
#print axioms brackets

theorem rho (x : Int) :
  (1+x)*(1+x)-(1-x)*(1-x)=4*x := by
  rw [Int.add_mul,Int.sub_mul,Int.one_mul,Int.one_mul,Int.mul_add,Int.mul_sub]
  omega
#print axioms rho

theorem flow (t a : Int) :
  (1+a*t)*(1+a*t)-(t+a)*(t+a)=(1-a*a)*(1-t*t) := by
  rw [Int.add_mul,Int.add_mul t,Int.one_mul,Int.mul_add (a*t),
    Int.mul_add t,Int.mul_add a t,Int.mul_one,Int.sub_mul,Int.one_mul]
  rw [Int.mul_sub,Int.mul_one,Int.mul_comm t a]
  rw [Int.mul_assoc a t (a*t),← Int.mul_assoc t a t,Int.mul_comm t a,
    Int.mul_assoc a t t,← Int.mul_assoc a a (t*t)]
  omega
#print axioms flow

theorem powers (m k : Nat) (h : 2*(k+1)<m) : k+1<m ∧ 2*k+2<m := by omega
#print axioms powers

theorem triangular (k d : Nat) : k+(d-k)≥d ∧ d+(k-d)≥k := by omega
#print axioms triangular

theorem raising (x y : Int) :
    2*(x+y)-2*(x-y)=4*y ∧ 2*(x+y)+2*(x-y)=4*x ∧
    -(-2*x-2*x)=4*x ∧ x-y+(x+y)=2*x := by omega
#print axioms raising

end R2456.RadialSector

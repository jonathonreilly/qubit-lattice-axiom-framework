namespace R2456.BoxCount

theorem extent : (2:Nat)+1≤4 ∧ 4≥1+1+1 ∧ 3*1=3 ∧ 5+1-4=2 ∧
   3-1=2 ∧ 2+1=3 ∧ 3-1=2 ∧ 2*2=4 ∧ 4-1=3 ∧ 1+1=2 ∧
   1*4< 5 ∧ 2*3 < 5*2 ∧ 1*3<5 ∧ 2*3<5*2 ∧ 5+1=6 := by decide +kernel
#print axioms extent

theorem order : (2:Nat) - 2*0 = 2 ∧ 2*1=2 ∧ 2-1=1 ∧ 2*2=4 ∧
    4-2=2 ∧ 4-1=3 ∧ 2*(2+1)=6 ∧ 2*1≤4 := by decide +kernel
#print axioms order

theorem comparison : (5:Nat)-4=1 ∧ 5+4=9 ∧ 4+4+1=9 ∧
  4+1=5 ∧ 5*9=9*5 ∧ 5*5=25 ∧ 9*9=81 ∧ 2*4=8 ∧ 8<9 ∧
  3*5<2*9 ∧ 4*5>2*9 ∧ 5*9=45 ∧ 5*2=10 ∧ 25*9=5*5*9 := by decide +kernel
#print axioms comparison

theorem circle : ((1:Int)+1=2 ∧ 1-1=0 ∧ 1+(-1)=0 ∧
   ((0*1-1*(-1))=1) ∧ ((0*1+1*(-1))=(-1)) ∧
   2+(-1)-1=0 ∧ (1+1)*2=4 ∧ (-1)*(-1)=1) := by decide +kernel
#print axioms circle

theorem gram (n k : Nat) (h : n≤2*k) : 2*n≤4*k := by omega
#print axioms gram

theorem derivative (n k : Nat) (h : 2*k≤n) :
  k≤n ∧ 4*(k*2+(n-k))≤3*n*2 ∧ 4*(n-k)≥2*n := by omega
#print axioms derivative

theorem column (p m : Nat) (h : m>16*p) :
  2*p<m ∧ 8*p<m ∧ m/16≥p ∧ 2*8=16 ∧ 2*4=8 := by omega
#print axioms column

theorem clipping : (2:Nat)*2=4 ∧ 4<8 ∧ 2*8=16 ∧ 1+1=2 ∧
   2*1=2 ∧ 2*2≤8 ∧ 2+1=3 ∧ 1+2*2≤8 ∧ 4*2=8 ∧ 2*5=10 ∧
   3+2=5 ∧ 1+5=6 ∧ 2*4=8 := by decide +kernel
#print axioms clipping

end R2456.BoxCount

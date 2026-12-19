namespace R2456.SquareResolvent

theorem absorb (p j : Nat) (h : 1 ≤ j) :
   2*p < 2*(p+1)*j ∧ 2*p + 2 ≤ 2*(p+1)*j := by
  have e := Nat.mul_le_mul_left (2*(p+1)) h
  omega
#print axioms absorb

theorem bands (p j : Nat) (h : 1 ≤ j) :
    p+1>p ∧ p+1+j>p+1 ∧ (p+1)*2-p=p+2 := by omega
#print axioms bands

theorem shell (m : Nat) :
    m+2>m ∧ (2*m+1)*2>2*m ∧ 2*(m+1)-2*m=2 := by omega
#print axioms shell

theorem support :
    (1:Nat)+2+1=4 ∧ 2*2=4 ∧ 4*4=16 ∧ 1+2<4 := by decide +kernel
#print axioms support

theorem pair (p : Nat) (h : 7 ≤ p) :
    2+2+2+2=8 ∧ 8+4=2*6 ∧ 4+2=6 ∧ 6+2=8 ∧
    2*p>12 ∧ 4+2*1=6 ∧ 8-4=4 ∧ 12-8=4 := by omega
#print axioms pair

end R2456.SquareResolvent

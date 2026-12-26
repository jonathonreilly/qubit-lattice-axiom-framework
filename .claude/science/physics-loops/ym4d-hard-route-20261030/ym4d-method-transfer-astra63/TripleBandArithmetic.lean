namespace R2456

theorem bandSizes :
   2*64=128 ∧ 4*(128*4*4)=8192 ∧
   4*2=8 ∧ 4<8 ∧ 2*4=8 ∧ 4*(2+1)=8+4 ∧
   (3+1=4) ∧ (2+1 ≤ 2*2) := by decide
#print axioms bandSizes

theorem bandIndex (n j i : Nat) (hji : j<i) (hin : i≤n) :
   1 ≤ n+1-i ∧ (n+1-i) ≤ (n-j) ∧
   (n+1)-(j+1)=n-j ∧ 1≤n-j := by omega
#print axioms bandIndex

theorem bandExponents (n i m : Nat) (h : i≤n) (hm : 1≤m) :
    4*m*(n-i)+2*i = 2*n+(4*m-2)*(n-i) := by
  rw [Nat.sub_mul, Nat.mul_sub 2]
  have h2 : 2*(n-i) ≤ 4*m*(n-i) := Nat.mul_le_mul_right (n-i) (by omega)
  rw [Nat.mul_sub 2] at h2
  omega
#print axioms bandExponents

end R2456

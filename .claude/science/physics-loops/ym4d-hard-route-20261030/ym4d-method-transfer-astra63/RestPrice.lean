namespace R2456.RestPrice

theorem unit : (4:Nat)*4^3=256 ∧ 4*2^3=32 ∧ 4*3=12 ∧ 4*3+4=16 ∧
   2*4<3*4 ∧ 3+1=4 ∧ 3-2=1 ∧ 2*1=2 ∧ 3<4 ∧ 3*256≤4*(256-2) := by decide +kernel
#print axioms unit
theorem half : (4:Nat)*2=8 ∧ 1+2+4=7 ∧ 2^3=8 ∧ 2+2=4 ∧
  3*4=4*3 ∧ 2*2^3=16 ∧ 4<8 ∧ 3*3<4*4 := by decide +kernel
#print axioms half
theorem labels (m s : Nat) (h : 2*m<s) : m<s ∧ s-m>m := by omega
#print axioms labels
theorem cut (m : Nat) : 2*(2*m+1)≤4*(m+1) ∧
    4*(2*m+1)≤8*(m+1) ∧ 2*m+1>m ∧ 2*m+1-m=m+1 := by omega
#print axioms cut
theorem ratio (p q : Nat) : 4*(p+q)=p*4+4*q ∧ 4*p+8*q=4*(p+2*q) := by omega
#print axioms ratio
theorem cube (p : Nat) : (2*p)^3=8*p^3 ∧ (2*p)^4=16*p^4 := by
  constructor <;> rw [Nat.mul_pow]
#print axioms cube

end R2456.RestPrice

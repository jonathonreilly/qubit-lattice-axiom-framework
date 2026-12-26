namespace R2456.OppositeFits

theorem high (m : Nat) :
    2*m+1+1=2*(m+1) ∧ m+1≤2*m+1 ∧ 2*(m+1)≤4*(m+1) := by omega
#print axioms high

theorem recurrence (B l e f k : Nat) :
    (l^k*e)^2=(l^2)^k*e^2 ∧
    (B*f)^k=B^k*f^k := by
  exact ⟨by rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm k 2], Nat.mul_pow B f k⟩
#print axioms recurrence

theorem inversion (d e a : Int) :
   (d-e)*(d-e) + 4*d*e = (d+e)^2 ∧
   (a+d)*e-a*(e-d)=d*(a+e) := by grind
#print axioms inversion

theorem fit (x y p q h : Int) (he : p*y=p*q) (hf : x*q=p*q) :
    (x-p)*(y-q)=x*y-p*q := by grind
#print axioms fit

theorem length (a b : Int) (ha : 0≤a) (hab : 2*a≤b) :
    a ≤ b-a ∧ b≤2*(b-a) := by omega
#print axioms length

end R2456.OppositeFits

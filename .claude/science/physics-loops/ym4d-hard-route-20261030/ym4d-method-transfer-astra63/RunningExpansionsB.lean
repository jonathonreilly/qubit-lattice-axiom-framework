namespace R2456.RunningExpansions

theorem returnSum (j k m : Int) :
    (j+1-m)-(j-m)=1 ∧
    (m+1-k)-(m+k)=1-2*k ∧ (m+1)-(m+1-1)=1 := by omega
#print axioms returnSum

theorem high (P m d H B : Nat) (_hp : 1 ≤ P) (h : (m+d+2)*P≤H)
    (hb : m+2≤B) :
    (m+1)*P+d*P+P ≤ H+1 ∧ B≥m+1 := by
  simp only [Nat.add_mul, Nat.one_mul] at h ⊢
  omega
#print axioms high

theorem chain (n : Nat) (r t u v : Int) :
    (r*t)*u=r*(t*u) ∧
    r*(t-u)+r*(u-v)=r*(t-v) ∧
    (n+1) - n = 1 := by grind
#print axioms chain

theorem mixed (P d m j : Int) :
    P*(j+1-d)-(m+1) = P*j+P-P*d-m-1 ∧
    (P+d)*(m+1)-d*(m+1)=P*(m+1) := by grind
#print axioms mixed

theorem budgets (d p j : Nat) (h : 2 ≤ p) (hd : j≤d) :
    j+1 ≤ (d+1)*p ∧ (d+1)*p ≤ (d+2)*p := by
  have ht := Nat.mul_le_mul_left (d+1) h
  have ht' := Nat.mul_le_mul_right p (show d+1≤d+2 by omega)
  omega
#print axioms budgets

end R2456.RunningExpansions

namespace R2456

theorem treeBudget (m j b D : Nat) (h : m*j+b = D) (m' : Nat) :
  m'*m*j + m'*b = m'*D := by
    rw [Nat.mul_assoc, ←Nat.mul_add, h]
#print axioms treeBudget

theorem treeLengths (C : Nat) (h : 1 ≤ C) :
  8*C < 64*C-1 ∧ (4*C)*2*8 = 64*C ∧ 64*C ≥ 64 := by omega
#print axioms treeLengths

theorem treeRoots (m p n : Nat) :
  m * (p*n) = p*(m*n) := by
    rw [←Nat.mul_assoc, ←Nat.mul_assoc, Nat.mul_comm m p]
#print axioms treeRoots

theorem treeArea : (4:Nat)^2 = 16 ∧ 2^4=16 ∧ 2*4=8 := by decide
#print axioms treeArea

theorem treeTotal (k : Nat) :
    2*(2^k-1)+1=2^(k+1)-1 ∧
    2*(2^k-(k+1))+k=2^(k+1)-(k+2) := by
  have hk : k+1 ≤ 2^k := by
    induction k with
    | zero => decide
    | succ i ih => rw [Nat.pow_succ]; omega
  rw [Nat.pow_succ]
  omega
#print axioms treeTotal

end R2456

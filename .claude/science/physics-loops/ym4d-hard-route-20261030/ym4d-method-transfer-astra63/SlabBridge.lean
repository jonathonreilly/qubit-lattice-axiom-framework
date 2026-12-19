namespace R2456.SlabBridge

theorem exponents : (2:Nat)^4=16 ∧ 2^3=8 ∧ 8*2=16 ∧ 4-1=3 ∧ 3<4 ∧
    2*2+2*2=8 ∧ 2+2=4 ∧ 16*2=32 ∧ 32*2=64 ∧ 64*4=256 := by decide +kernel
#print axioms exponents
theorem room : (8:Nat)-2=6 ∧ 6*4>2*4+7 ∧ 32-7>7 ∧
    64-14>1 ∧ 256-56>4 ∧ 256-56>2*4 ∧ 4>2 ∧ 4+7<16 ∧
    2*8=16 ∧ 3*2=6 ∧ 4*16<256 ∧ 2*128=256 := by decide +kernel
#print axioms room
theorem grid (n k : Nat) (h : n=2*k) : n^4=16*k^4 ∧ n^3=8*k^3 := by
  subst n
  simp only [Nat.mul_pow]
  exact ⟨rfl, rfl⟩
#print axioms grid
theorem orders (n : Nat) (h : n≥2) :
    n-n/2≥1 ∧ (2*n)^2=4*n^2 := by
  refine ⟨by omega, ?_⟩
  rw [Nat.mul_pow]
#print axioms orders
theorem half (x w y : Nat) (hx : w<x) (hy : w<y) :
  2*(x-w)+2*w=2*x ∧ 2*(y-w)+2*w=2*y ∧ 2*(x-w)>0 ∧ 2*(y-w)>0 := by omega
#print axioms half

end R2456.SlabBridge

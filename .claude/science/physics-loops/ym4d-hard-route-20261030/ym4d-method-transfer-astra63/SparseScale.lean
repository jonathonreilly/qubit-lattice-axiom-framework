namespace R2456.SparseScale

theorem windows (m : Nat) (h : 6 ≤ m) :
    2*m-10≥2 ∧ 2*m-12+2=2*m-10 ∧
    2*m-8≥4 ∧ 10-2=8 ∧ 8+2=10 ∧ 8≥2 := by omega
#print axioms windows

theorem constants :
    (3:Nat)*2=6 ∧ (2:Nat)*8+3=19 ∧
    2*5=10 ∧ 2*6=12 ∧ 10-8=2 ∧ 4+4=8 ∧
    6+2=8 ∧ 2*2=4 ∧ 1+3=4 ∧ 2+3=5 := by decide +kernel
#print axioms constants

theorem choice (m : Nat) (h : 6 ≤ m) :
    (2*m-10)*12 ≥ 4*m ∧ (2*m-10)*12/m ≥ 4 := by
  have t : (2*m-10)*12 ≥ 4*m := by omega
  exact ⟨t, (Nat.le_div_iff_mul_le (show 0 < m by omega)).mpr t⟩
#print axioms choice

end R2456.SparseScale

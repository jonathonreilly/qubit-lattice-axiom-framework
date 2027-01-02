namespace R2456.ThermalTilt

theorem factor : (2:Nat)*2=4 ∧ 4*2=8 ∧ 4+4=8 ∧ 2+2=4 ∧ 1+1=2 := by decide +kernel
#print axioms factor
theorem lattice : (8:Nat)*2=16 ∧ 16^3=4096 ∧ 8^3=512 ∧ 2^3=8 := by decide +kernel
#print axioms lattice
theorem powers (u : Int) : (1+u)*(1+u)=1+2*u+u*u := by
  rw [Int.add_mul,Int.one_mul,Int.mul_add,Int.mul_one]
  omega
#print axioms powers
theorem support (m s t : Int) (h : 2*m+4*s≤t) : 4*m+8*s≤2*t := by omega
#print axioms support

end R2456.ThermalTilt

namespace R2456.ThermalRecords

theorem counts : 2*1=2 ∧ 2+1=3 ∧ (1:Nat)+1=2 ∧ 3*2=6 ∧ 4≥2 ∧ 4*2=8 := by decide +kernel
#print axioms counts
theorem margins (w e : Nat) (h : 16*w ≤ e) :
    2*w≤e ∧ 4*w≤e ∧ 8*w≤e ∧ w≤e ∧ e+2*w ≤ 2*e := by omega
#print axioms margins
theorem leaks : (2:Nat)*8=16 ∧ 16-4>2 ∧ 4-2=2 ∧ (1:Int)-1-3= -3 ∧ 3+1=4 := by decide +kernel
#print axioms leaks
theorem rate (m : Int) : -(m+3)=-m-3 ∧ 2*(-m)-(-m)=-m ∧ -m-4=-m-1-3 := by omega
#print axioms rate
theorem sum (r k l : Nat) : r+(k+l)+l=r+k+2*l := by omega
#print axioms sum
theorem filter (j : Int) (h : j ≤ -1) : 16*j+4 ≤ -12 ∧ 2*j ≤ -2 := by omega
#print axioms filter

end R2456.ThermalRecords

namespace R2456.CenterWaves

theorem translation :
   (-1:Int)*(-1)=1 ∧ 2*(-1:Int)*(-1) = 2 ∧
   (2:Int)*(2: Int)=4 ∧ 2*2*2=8 ∧
   (2:Int)+2=4 ∧ (2:Nat)*2 / 2 = 2 := by decide
#print axioms translation

theorem chargeMargins :
    (4:Int) * 4 = 16 ∧ (4:Int)*4*2 = 32 ∧
    (3:Int)* (4*4) - 4*4 = 32 ∧
    (3:Int)^2 * 4 ≥ 2 * (4: Int)^2 ∧
    4+1=5 ∧ (2:Nat)*4=8 ∧ (2:Nat)*4*5=40 := by decide
#print axioms chargeMargins

theorem energyMargins (d n : Nat) (hd : d ≥ 1) :
    2*(d+n+1) ≤ 4*(d+n) ∧ 1+n ≤ d+n ∧
    2*d - 4*(d+n+1) ≤ 0 ∧
    (2:Int)*d-4*((d:Int)+n+1) ≤ -2*((d:Int)+n+1) := by
  omega
#print axioms energyMargins

theorem logMargin (a b p r : Nat) (h : a*p+b*p < r*b) :
     (a+b)*p < r*b := by rw [Nat.add_mul]; exact h
#print axioms logMargin

end R2456.CenterWaves

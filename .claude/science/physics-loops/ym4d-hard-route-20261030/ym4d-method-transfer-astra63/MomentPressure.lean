namespace R2456.MomentPressure

theorem boostedWeights :
    (1:Int)-2 = -1 ∧ (-2:Int)+1= -1 ∧
    (-4:Int)+1+3=0 ∧ 1+1=2 ∧ (4:Nat)=2*2 := by decide
#print axioms boostedWeights

theorem thinMargins (g d e : Int) (h : 2*e < g) (k : e < d) :
    -g+2*e < 0 ∧ d-e > 0 := by omega
#print axioms thinMargins

theorem shellExponents (d p m l : Int) (h : m>p+1) (k : l>3) :
    m-p > 1 ∧ l-1-1 > 1 ∧ 2*d-d=d ∧ d-2*d = -d := by omega
#print axioms shellExponents

theorem highExponent (j p : Int) :
    j+p+p-j=2*p ∧ (j+1)*(j+2)-j*(j+1) = 2*(j+1) := by grind
#print axioms highExponent

theorem mixedAngular (k s a : Int) :
    (-k*s)*(-k*s) = k^2*s^2 ∧
    2*(2*k) = 4*k ∧ (k*s)*(k*a) = k^2*s*a := by grind
#print axioms mixedAngular

theorem massPrices :
   (3:Nat) > 2 ∧ (4:Nat) < 8 ∧ (2:Int)-4= -2 ∧
   (2:Int)+2=4 ∧ 4*2=8 ∧ (2:Int)-1=1 ∧ (4:Int)-2=2 := by decide
#print axioms massPrices

end R2456.MomentPressure

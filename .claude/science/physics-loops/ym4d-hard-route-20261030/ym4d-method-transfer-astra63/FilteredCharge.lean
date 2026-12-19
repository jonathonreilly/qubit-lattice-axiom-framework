namespace R2456.FilteredCharge

theorem projections (x : Int) (h : x ≥ 2) :
    3*(x-1) ≥ 1+x ∧ 3*(x-1) ≥ x+1 ∧ 3*(x-1) ≥ 3 := by omega
#print axioms projections
theorem factors (x a : Int) :
   ((1-a)*x-a)= x-(1+x)*a ∧
   2*((1-a)*x-a)-(x-1)=(1+x)*(1-2*a) ∧
   6*((1-a)*x-a)-(1+x)=(2*x-4)+3*(1+x)*(1-2*a) := by
  constructor
  · grind
  constructor <;> grind
#print axioms factors
theorem scales (k n : Int) (hk : k ≥ 0) (hn : n ≥ 6+2*k) :
    n ≥ 5 ∧ n-5 ≥ 1 ∧ 4+6=2*5 ∧ 4+1+2*k ≤ n := by omega
#print axioms scales
theorem radius : (4:Int)+4=8 ∧ 1+3=4 ∧ 5-1=4 ∧ (8:Nat)-7=1 ∧ 3*2=6 := by decide +kernel
#print axioms radius
theorem boost (c d a b r f : Int) :
   c*d*a+(c*c+d*d)*r+c*d*b=c*d*(a+b)+(c*c+d*d)*r ∧
   (c*a+d*r)*d+(c*r+d*b)*c=c*d*(a+b)+(c*c+d*d)*r ∧
   (c*a+d*f)*0+d*f=d*f := by
  constructor
  · grind
  constructor <;> grind
#print axioms boost
theorem radiusPower (k g : Int) :
   2+g+2*k-(2*k+2)=g ∧ 2*(3+(2+g+2*k))=6+2*(2+g+2*k) := by omega
#print axioms radiusPower

end R2456.FilteredCharge

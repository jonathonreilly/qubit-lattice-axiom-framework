namespace R2456.LatticeRateTail
def e (x : Rat) := 1+x+x^2/2+x^3/6+x^4/24+x^5/120+x^6/(720*(1-x/7))
def z : Rat := 3/10^9
def alpha : Rat := 21/10
def u : Rat := 2/100
theorem route : e (1/6) < 11814/10000 ∧ 6*5*4*3*2=720 ∧
   (813/10^5:Rat)=813000000000/10^14 ∧
   114*4≥90*5 ∧ (5/4:Rat)>1 ∧ alpha>1 ∧ alpha^3<10 ∧
   alpha^3*z<u^4 ∧ u^4<1 ∧ alpha*(1-u^4/2-u)>2 ∧
   100*z<1 ∧ 4^3/10=(32/5:Rat) := by decide +kernel
#print axioms route
end R2456.LatticeRateTail

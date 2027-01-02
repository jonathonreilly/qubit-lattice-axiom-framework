namespace R2456.UniformBandC
set_option maxHeartbeats 0
set_option maxRecDepth 30000
def b : Rat := 17/20
def u : Rat := 2064/10000
def a : Rat := 20637/100000
def d (n : Nat) := u^n/(1-(b/6)^n)
def p : Rat := 395/1000
def w : Rat := 4/5
def l : Rat := 81*a^4*p^2
def B : Rat := (3317+219+312+892+3629)/10^6
def j : Rat := 228/10000
def z : Rat := 69/10^5
theorem small : b*u<2/3 ∧ b/6<1 ∧ b^2/20<1 ∧
    (2*a-2*d 8)/(1+d 9)-176/10000 > p ∧
    (2*a*w-2*d 8)/(1+d 9)-176/10000> p*(72/100) ∧
    w^3<(72/100:Rat)^2 ∧ j<l ∧ l<23/1000 := by decide +kernel
#print axioms small
theorem uniform : B<(915/10000:Rat)^2 ∧ 8*l^2<B ∧ 7*j<1 ∧
   B+l^2<(95/1000:Rat)^2 ∧ ((95/1000:Rat)+z)^2*w^6<813/10^5 ∧
   (915/10000+z)^2<(813/10^5:Rat)*(1+j)^2 := by decide +kernel
#print axioms uniform
end R2456.UniformBandC

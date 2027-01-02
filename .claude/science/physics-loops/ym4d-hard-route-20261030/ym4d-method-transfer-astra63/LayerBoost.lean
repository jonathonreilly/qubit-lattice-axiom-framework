namespace R2456.LayerBoost
set_option maxHeartbeats 0
def u : Rat := 38158/100000
def w : Rat := 10218/100000
def j : Rat := 21/1000
def k : Rat := 35/10000
def m : Rat := 1/40
def V (d : Nat) := 1+4*u^d+9*w^d+16*j^d/(1-(5/4)^2*(17/100)^d)
def L (d : Nat) := u^d+w^d+j^d/(1-(17/100)^d)
def o (d : Nat) := u^d+j^d/(1-m^d)
def e (d : Nat) := w^d+k^d/(1-m^d)
def J (d : Nat) := j^d/(1-m^d)
def d4 := 9*(u^4*(131/100)+(51/10)*J 4)
def m4 := 9*(u^4*(765/1000)^2+(51/10)*(1001/1000)*J 4)
def W1 := (1001/1000:Rat)*(3*o 3+18*o 5)
def W0 := 18*(u^6*(104/100)+(51/10)*J 6)+6*(127/100)*(o 3)^2+
    6*(1001/1000)*e 3
def W2 := (1001/1000:Rat)*(42*o 6+
    9*(o 3)*(2*u^3+4*j^3/(1-(3/2)*m^3)))
def a : Rat := 1001/1000
def p : Rat := 13/100
def t : Rat := 59/100
def g : Rat := 30/100
def m6 := 18*(u^6*g^2+(51/10)*a*J 6) + 6*(u^6*p^2+
    (o 3^2-u^6)*(127/100)*a)+6*a^2*e 3
def M := m4+m6+112*u^8
def d : Rat := 136/1000
def c : Rat := 100/1000
def R := d+W0+352/1000
def P := c+a*(3*J 3+18*o 5)+462/1000
def U := W2+318/1000
theorem means : w < u^2 ∧ 2*u^2+2*L 7<g ∧
     u^3+4*(V 6-1)*V 3<p ∧ (2*u)^2+4*L 7<t ∧
     9*(51/10)*J 4<d ∧
     u^8*(9*(131/100)^2+72*t^2)<(d-9*(51/10)*J 4)^2 ∧
     u^6*(3*a^2+6*p^2)<c^2 ∧ u<1 := by decide +kernel
#print axioms means
theorem finish : M<176/1000 ∧ R<58/100 ∧ P<714/1000 ∧ U<51/100 ∧
     a^3+3*a*M+3*R*M+R^3+2*P^3+U^3 <29/10 := by decide +kernel
#print axioms finish
end R2456.LayerBoost

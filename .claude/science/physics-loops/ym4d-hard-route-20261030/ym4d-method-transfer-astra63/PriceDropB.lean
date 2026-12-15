namespace R2456.PriceDropB
set_option maxHeartbeats 0
def b : Rat := 140747/100000
def h : Rat := 109307/100000
def a (i : Nat) := (b^i-1)/(b^i+1)
def p (i : Nat) := (b^i+1)/(2*h^(2*i))
def D (i : Nat) := if i=1 then (4023/100000:Rat) else 821/10000
def d (i : Nat) := D i*((1+a i)/2)^3
def C (i : Nat) := (1008/1000:Rat)^i*p i^81*(1+d i)^27
def z (i : Nat) := if i=1 then (234/1000:Rat) else 388/1000
def e (i : Nat) := (188/1000:Rat)*(z i/(415/1000))^6
def r (i m : Nat) := (a i^m+d i)/(1+d i)
theorem roots : (1+D 1)^2<1+D 2 ∧ (1+D 1)^27>29/10 ∧ (1+D 2)^27>(29/10:Rat)^2 ∧
    r 1 3 < z 1^3 ∧ r 2 3 < z 2^3 ∧
    r 1 1 < 176/1000 ∧ r 1 2 < 37/1000 ∧
    234<388 ∧ 388<415 := by decide +kernel
#print axioms roots
def t : Rat := 21/100
def g := (6/z 1+75*z 1)/81
def g2 : Rat := (1+2*(37/1000)+78*(176/1000)^2)/81
def res := C 1*(t^2*(1+e 1)+2*t*(176/1000+e 1*g)+
                     g2+e 1*(g^2+1/81))/(4*t)
theorem short : C 1*(1+e 1)<231/100 ∧ (7/6:Rat)^2*z 1<415/1000 ∧
    res<45/100 ∧ 1+2+78=81 ∧ 6+75=81 := by decide +kernel
#print axioms short
theorem tail : C 2*(1+e 2)<717/10 ∧ C 1>228/100 ∧
    C 1*r 1 1>40/100 ∧ (717/10:Rat)<(847/100)^2 ∧
    (717/10:Rat)-(228/100)^2-81*(40/100)^2 < (732/100)^2 ∧
    (847/100+732/100:Rat)/2<79/10 := by decide +kernel
#print axioms tail
end R2456.PriceDropB

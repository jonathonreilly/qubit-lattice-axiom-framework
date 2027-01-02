namespace R2456.AmplifyPrice
set_option maxRecDepth 10000
set_option maxHeartbeats 0
def ft (i : Nat) : Nat := (List.range i).foldl (fun v x => v*(x+1)) 1
def term (x : Rat) (n i : Nat) := (x/2)^(2*i+n)/(ft i*ft (i+n+1):Rat)
def lower (x : Rat) (n : Nat) := ((List.range 10).map (term x n)).sum
def upper (x : Rat) (n : Nat) := lower x n + term x n 10/(1-(x/22)^2)
def b : Rat := 17/10
def r (x : Rat) (n : Nat) := upper x n/lower x 0
def u : Rat := 38158/100000
def w : Rat := 10218/100000
def j : Rat := 21/1000
def k : Rat := 35/10000
def B : Rat := 140747/100000
def h : Rat := 109307/100000
theorem ratios : 2*b<22 ∧ lower (b/2) 0>h ∧
    lower b 0>140746/100000 ∧ upper b 0<B ∧
    upper (2*b) 0<3336/1000 ∧
    r b 1<u ∧ r b 2<w ∧ r b 3<j ∧ r b 4<k ∧
    r (2*b) 1<61/100 ∧ r (2*b) 2<29/100 := by decide +kernel
#print axioms ratios
def m : Rat := 1/40
theorem weights : b/2/5=17/100 ∧
    (b/2)^2/(5*6)<m ∧ (3/2:Rat)^2>2 ∧
    2*u^2+4*j^2*(3/2)/(1-(3/2)^2*m^2) <147/500 ∧
    3*w^2+5*k^2*(5/3)/(1-(3/2)^2*m^2) <16/500 ∧
    (2*b/2)/4<43/100 ∧
    (3336/1000/(140746/100000)^2:Rat)^9*
     (1+(61/100)^9+(29/100)^9/(1-(43/100)^9)) <112 := by decide +kernel
#print axioms weights
def V (d : Nat) := 1+4*u^d+9*w^d+16*j^d/(1-(5/4)^2*(17/100)^d)
def L (d : Nat) := u^d+w^d+j^d/(1-(17/100)^d)
def o (d : Nat) := u^d+j^d/(1-m^d)
def e (d : Nat) := w^d+k^d/(1-m^d)
def J (d : Nat) := j^d/(1-m^d)
theorem short : V 9 <1001/1000 ∧ V 3 * V 6 < 127/100 ∧ V 1<5 ∧
    L 7<2/1000 ∧ L 8<1/2000 ∧ 2*u+2*L 8<765/1000 ∧
    (1+L 8)*(1+3*w)<131/100 ∧
    (1+L 7)*(1+3*w^2)<104/100 ∧ (1+L 7)*V 1<51/10 := by decide +kernel
#print axioms short
theorem counting : 2*3*3=18 ∧ 6*5*4/(3*2)=20 ∧ (20-6)*2*9/6=42 ∧
    2*3=6 ∧ 3*3=9 ∧ 1071+59=1130 ∧ 1130-1000=130 := by decide +kernel
#print axioms counting
def d4 := 9*(u^4*(131/100)+(51/10)*J 4)
def m4 := 9*(u^4*(765/1000)^2+(51/10)*(1001/1000)*J 4)
def W1 := (1001/1000:Rat)*(3*o 3+18*o 5)
def W0 := 18*(u^6*(104/100)+(51/10)*J 6)+6*(127/100)*(o 3)^2+
    6*(1001/1000)*e 3
def W2 := (1001/1000:Rat)*(42*o 6+
    9*(o 3)*(2*u^3+4*j^3/(1-(3/2)*m^3)))
theorem pieces : (1001/1000:Rat)^2+2*m4+d4^2 < (114/100)^2 ∧
    (112:Rat)*(11/10000)<(352/1000)^2 ∧
    (112:Rat)*(19/10000)<(462/1000)^2 ∧
    (112:Rat)*(9/10000)<(318/1000)^2 ∧
    (114/100:Rat)+W0+352/1000 < 159/100 ∧
    W1+462/1000<78/100 ∧ W2+318/1000<51/100 ∧
    (159/100:Rat)^3+2*(78/100)^3+(51/100)^3 < 52/10 ∧
    1+u^3*13/100<1008/1000 := by decide +kernel
#print axioms pieces
end R2456.AmplifyPrice

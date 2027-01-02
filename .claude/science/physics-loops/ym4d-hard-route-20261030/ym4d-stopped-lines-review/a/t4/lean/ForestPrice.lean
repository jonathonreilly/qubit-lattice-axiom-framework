namespace R2456.ForestPrice
set_option maxHeartbeats 0
def u : Rat := 2064/10000
def q : Rat := 4261/100000
def w : Rat := 2881/100000
def j : Rat := 304/100000
def k : Rat := 257/1000000
def m : Rat := 1/100
def R : Rat := 401/100
def z : Rat := 9/100
def t : Rat := 76/10000
def O := 4*j/(1-(3/2)*m)
def E := 5*k/(1-(3/2)*m)
theorem link : (17/40:Rat)^2/(5*6)<m ∧ u^2<q ∧
    4*u^2+16*j^2/(1-(3/2)^2*m^2)<R*u^2 ∧ (2*u+O)^2/3<R*u^2 ∧
    (2*u*3*w+O*(3*w+E))/2<z*u ∧ (2*u+O)*(3*w+E)/4<z*u ∧
    9*w^2+25*k^2/(1-(3/2)^2*m^2)<t ∧ (3*w+E)^2/3<t ∧
    w/z < 1/3 ∧ w^2/t < 1/3 ∧ (1/3:Rat)^2<(49/100:Rat)^3 := by decide +kernel
#print axioms link
def T (s : Nat) := (1+z)^s*(1+t)^(6-s)
def f (s : Nat) := 1+(49/100:Rat)^2*(T s-1-z*s-t*(6-s:Nat))
def g (s : Nat) := T s/f s
def f0 : Rat := 100011/100000
def f2 : Rat := 100171/100000
def extra : Rat := 1008/1000
def casesOK (s : Nat) (F J A : Rat) : Bool :=
    decide (1≤f s ∧ f s<F^2 ∧ g s<J^2 ∧ J<A ∧
       g s*(134/100)^2 < A^4 ∧ 1<A)
theorem nodes :
    casesOK 0 f0 (1106/1000) (1217/1000)=true ∧
    casesOK 2 f2 (1106/1000) (1217/1000)=true ∧
    casesOK 4 (f2*extra) (1190/1000) (1263/1000)=true ∧
    casesOK 6 (f2*extra^2) (1275/1000) (1307/1000)=true ∧
    R/3 <134/100 ∧ R^2/15 <134/100 ∧
    1217<1263 ∧ 1263<1307 ∧ 1106<1190 ∧ 1190<1275 ∧
    5*(1307/1000:Rat)*q<1 := by decide +kernel
#print axioms nodes
theorem walks : (2295/2:Rat)≤1148 ∧ (52731/2:Rat)≤26366 ∧
    27*6=2*81 ∧ 4*4=2*8 ∧
    9*8*7*6*5*4*3*2=362880 ∧ 8*7*6*5*4*3*2=40320 ∧
    7*6*5*4*3*2=5040 ∧ 6*5*4*3*2=720 ∧
    5*4*3*2=120 ∧ 4*3*2=24 ∧ 3*2=6 := by decide +kernel
#print axioms walks
end R2456.ForestPrice

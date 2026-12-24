namespace R2456.SmallCylinderB
def b : Rat := 17/20
def v : Rat := b*b/4
def h : Rat := 1093/1000
def p : Rat := 161/1000
def z : Rat := 415/1000
def c : Rat := 17/4000
def L : Rat := 10011/10000
theorem tangent : b^2/14 < 1 ∧
    19/20/24-2/45/(1-b^2/14)<0 ∧
    1/20-c/2>0 ∧
    (1/20-c/2)^2 < 4*c*(19/20/2+c/24-1/3+
      (19/20/24-2/45/(1-b^2/14))*b^2) ∧
    (c+19/20*v)/h ≤ p := by decide +kernel
#print axioms tangent
theorem germs : 1+v/2+v^2/12>h ∧
    1+(4*v)/2+(4*v)^2/12+(4*v)^3/144+(4*v)^4/2880/(1-(4*v)/30) ≤ 176/125 ∧
    ((1+176/125)/(2*h^2))^9 *
       (1+((4*v)/6)^9/(1-((4*v)/20)^9)) ≤ 108/100 ∧
    (v/6)^9/(1-(v/20)^9) ≤ 1/10^10 := by decide +kernel
#print axioms germs
theorem capA : v/20 < 1 ∧
    (5/3*v/20)^2<1 ∧
    (9/3)*(v/6)^2/(1-(5/3*v/20)^2)<3/1000 ∧
    (1:Rat)+1/3^9 < 10001/10000 ∧
    (2:Rat)^9*(1+1/2^9+1/10^9) < 514 := by decide +kernel
#print axioms capA
def rc : Rat := (3*3/1000)^3*(141/1000)
theorem ranks : (3:Rat)/3=1 ∧
    (1:Rat)+3/3^9<101/100 ∧
    (1:Rat)+1/3^8<101/100 ∧
    2*3*3*2=36 ∧ 3*2=6 ∧ 3*3=9 ∧
    (34:Rat)/1000*514<(419/100)^2 ∧
    (10001:Rat)/10000 + (6/27+36/243)*(101/100)+
       9/81*2*(101/100)+419/100≤ 601/100 := by decide +kernel
#print axioms ranks
theorem price : (108:Rat)/100*rc<(34/100000)^2 ∧
    514*rc<(8/1000)^2 ∧
    (108:Rat)/100*(141/1000)<(40/100)^2 ∧
    (1+1/10^10+34/100000:Rat)^3 < L ∧
    p<z^2 ∧
    (10001/10000+8/1000:Rat)^3 < (z^2/p)^27 ∧
    (10001/10000+40/100:Rat)^3 < (z^2/p)^54 ∧
    (601/100:Rat)^3 < (z^2/p)^81 := by decide +kernel
#print axioms price
end R2456.SmallCylinderB

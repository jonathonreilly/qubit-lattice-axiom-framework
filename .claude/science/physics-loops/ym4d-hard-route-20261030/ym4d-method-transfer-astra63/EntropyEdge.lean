namespace R2456.EntropyEdge
set_option maxRecDepth 12000
set_option maxHeartbeats 1000000
def z : Rat := 680469/100000
def y : Rat := z*(5678/10000)
def a : Rat := 11085638/10000000000
def l : Rat := 20990129/1000000000
def u : Rat := 20990130/1000000000
def b : Rat := 33295101/1000000000
def ser (x : Rat) : Rat :=
    ((List.range 31).map fun j => x^j/(List.range (j+1)).tail.prod).sum
def top (x : Rat) : Rat := ser x + x^31/(List.range 32).tail.prod/(1-x/32)
theorem bracket :
   0 < z ∧ z/32 < 1 ∧ 0 < y ∧ y < z ∧
   a*ser z > 1 ∧ l*top y < 1 ∧ u*ser y > 1 ∧ b*top (z/2) < 1 ∧
   0 < l ∧ l < u ∧ u < 1 ∧ 0 < b ∧ b < 1 ∧ 0 < a ∧ a < 1 :=
   by decide +kernel
#print axioms bracket
def lo (x : Rat) : Rat := x-x^2/2+x^3/3-x^4/4
def hi (x : Rat) : Rat := lo x+x^5/5
theorem interior :
   3/(z/2)+4*b > 1 ∧
   3*hi u*(1+l)/(l*y)+4*a*(1+l)/(l*(1+a)) < 1 ∧
   2*lo b-hi a > 643976/10000000 ∧
   (1/2:Rat)<5678/10000 ∧ (5678/10000:Rat)<1 := by decide +kernel
#print axioms interior
end R2456.EntropyEdge

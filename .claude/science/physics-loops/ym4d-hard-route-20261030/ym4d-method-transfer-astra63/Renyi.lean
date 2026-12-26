namespace R2456.Renyi
def a : Rat := 331/10000
def x : Rat := 204/10000
def c : Rat := 389/100
theorem start :
   a-a^2>32/1000 ∧ a^8<x^7 ∧
   (2*4/7:Rat)=8/7 ∧ (64:Rat)/1000>1/16 ∧
   ((1+63:Rat)/1000=64/1000) ∧ ((6+58:Rat)/1000=64/1000)
   := by decide +kernel
#print axioms start
theorem negative :
   x^3 < (54/1000:Rat)^4 ∧
   3*(1+x/2)/c+4*(1+x)*(54/1000)<1 ∧
   (7/4-1:Rat)=3/4 := by decide +kernel
#print axioms negative
theorem expo :
    (1+c+c^2/2+c^3/6+c^4/24+c^5/120+c^6/720+c^7/5040+c^8/40320+
       c^9/362880+c^10/3628800/(1-c/11)) * x < 1 ∧
     c/11<1 ∧ (List.range 11).tail.prod=3628800 := by decide +kernel
#print axioms expo
theorem endcap :
    4^3*(1/10000:Rat) < (813/100000:Rat)-(813/100000:Rat)^2/2 ∧
    (1+2/6)/(1-4/7:Rat)<4 ∧ (4/7:Rat)<2/3 ∧
    2*(8+4+2+1)=30 ∧ 4*2*2=16 ∧ 30/10=3 := by decide +kernel
#print axioms endcap
end R2456.Renyi

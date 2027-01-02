namespace R2456.PilotBounds
set_option maxRecDepth 20000
def z : Rat := 6815/1000
def p : Rat := 681/100
def ea : Rat := 2544739/125000000
def eb : Rat := 26947589/500000000
def ec : Rat := 219459/200000000
def series (y : Rat) (n : Nat) : Rat := ((List.range (n+1)).map
   fun j => y^j/(List.range (j+1)).tail.prod).sum
theorem exps :
   ea*series (z*4/7) 18 > 1 ∧ eb*series (z*3/7) 18 > 1 ∧ ec*series z 18 > 1 ∧
   series z 18 + z^19/(List.range 20).tail.prod/(1-z/20) ≤ 9114175/10000 ∧ z/20<1 ∧
   (331/10000:Rat)^2*9114175/10000 < 1 := by decide +kernel
#print axioms exps
theorem plane :
   z-p=1/200 ∧ 4/7-3/(14*96:Rat)>1/2 ∧ (4/7:Rat)+11/(14*96)<2/3 ∧
   (4/7-3/(14*96:Rat))*(z-p/96)>7/2 ∧ 1/(1+1/series (7/2) 9)>97/100 ∧
   p/3+3/10*p/4/96<3 ∧ p/3/(1+1/96)-3/10*p/4/96>0 ∧
   z/96+3/96+(11/14)*z/96<1/2 ∧ 1/2/(1-(1/2:Rat)/3)=3/5 ∧
   1/(z-p/96) < 1/3 := by decide +kernel
#print axioms plane
theorem tail :
   p+88/200=29/4 ∧ 813/100000*series (29/6) 12>1 ∧
   (88*8+2/12:Rat) < 235*3 ∧ 96=8*12 := by decide +kernel
#print axioms tail
end R2456.PilotBounds

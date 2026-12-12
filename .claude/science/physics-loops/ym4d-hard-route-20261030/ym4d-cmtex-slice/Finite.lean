import Init
/- Row 2446, rational polynomial cutoff. -/
set_option maxRecDepth 20000
def s : Rat := 17/20
def h : Rat := s/2
def uniformTail : Rat :=
   6*(s^15/1307674368000 + 11*h^10/3628800/(1-1/20))
def l : Rat := 1536*uniformTail/(1-uniformTail)
def height : Rat := 1/99999
def gap : Rat := 1/16 - 1/10000

theorem edgeReduction :
    h*12/121 < 1/20 ∧ (1:Rat)+s+s^2/(2*(1-s/3)) < 12/5 ∧
    (12/5:Rat)^2 < 6 ∧ 2*l < 1/11 ∧ (10/11:Rat)*(8/3)^12 > 100000 ∧ 8*l + 4*height < 1/10000 := by decide +kernel
#print axioms edgeReduction

theorem closingTest :
    (1:Rat) + gap + gap^2/2 + gap^3/6 > 10643/10000 ∧
    (1:Rat) + (1/16+1/10000) + (1/16+1/10000)^2/(2*(1-(1/16+1/10000)/3)) < 10647/10000 := by decide +kernel
#print axioms closingTest

import Init
/- Row 2446. Rational estimates for products of the exact one-square weights. -/
set_option maxRecDepth 10000
def a : Rat := 73/10000
def b : Rat := 17/20
def t : Rat := b + 2*a
def h : Rat := b/2
def g : Rat := 1007/1000
def floorMass : Rat := 996/1000
def tail : Rat := 8/1000000
def sdBound : Rat := 254/1000
def deriv : Rat := 153/100
def addit : Rat := 51/100

theorem squareTail :
    (4/3 : Rat)^2*(h/4)^4 < 1/100 ∧
    9*(h^2/6)^4/(1-1/100) < tail ∧
    (1-2*a*t/4) / (1-a*t/2) > floorMass ∧
    (a/2+tail)^2/floorMass^2 < sdBound*a^2 := by decide +kernel
#print axioms squareTail

theorem derivativePrices :
    g*t/4 < 22/100 ∧
    1/t + t/6 + 22/100 < deriv ∧
    (1/4 : Rat) + sdBound < addit := by decide +kernel
#print axioms derivativePrices

def total : Rat := 1536*a^2*(sdBound + (7/2000)*(deriv^2*75/16 + addit))
theorem fullSquare :
    total < 243/10000 ∧
    1/16 - (243/10000 : Rat) = 382/10000 := by decide +kernel
#print axioms fullSquare

import Init

/- Row 2446. Closed rational inequalities only. The analytic and counting
   arguments assigning these prices are in library/cmtex-slice.md. -/
set_option maxRecDepth 10000
set_option maxHeartbeats 2000000

def x : Rat := 6/25
def d : Rat := 1 - 9*x^2
def allArc : Rat := x^4 + 2*x^6 + 145*x^8/d
def zeroArc : Rat := 2*x^6 + x^8 + 30*x^10 + 1449*x^12/d
def marked : Rat := 4*x^4 + 16*(97*x^8 + 347*x^10/d)
def blockArc : Rat := 4*zeroArc + 4*allArc*marked/(1 - 16*allArc)

theorem walkPrices :
    0 < d ∧ 16*allArc < 1 ∧ marked < 4/100 ∧
    2*blockArc < 7/1000 ∧ 4*blockArc < 14/1000 := by decide +kernel
#print axioms walkPrices

def cap : Rat := 212/1000
def cost : Rat := 2*(7/1000 + 14/1000) + 8/100
theorem treePrices :
    cost < 1 ∧ cap*(1+cost+cost^2/(2*(1-cost))) < x := by decide +kernel
#print axioms treePrices

def b : Rat := 17/20
def a : Rat := 73/10000
def t : Rat := b + 2*a
def ratUpper (w : Rat) : Rat := w / (4+w^2/(6+w^2/8))
def delta : Rat := 2*a*t/4
def g : Rat := 1007/1000
theorem facePrices :
    4*(ratUpper b)^4 < a ∧ t < 865/1000 ∧
    delta < 1/2 ∧ 1/(1-2*delta) < g ∧
    g*ratUpper t < cap ∧ (2/3)*(t/4) < cap := by decide +kernel
#print axioms facePrices

import Init
/- Row 2446. All single-cycle corrections, and the three-path labels
   with at least one nonfundamental long path. -/
set_option maxRecDepth 30000
set_option maxHeartbeats 4000000

def h : Rat := 17/40
def b : Rat := 2*h
def u : Rat := b/(4+b^2/(6+b^2/8))
def w : Rat := u*b/(6+b^2/(8+b^2/10))
def c : Rat := 3/5
def l1 : Rat := 2*u^3
def l2 : Rat := 3*w^3
def l3 : Rat := 4*(w*h/4)^3/(1-1/100)
def ears : Rat := 9216*(2*l1*l2*(2*u+4*w*h/4) + c*(2*l1*l3+(l2+l3)^2))
def D4 : Nat := 5^4+4*(2*5*24+264)
def long (v : Rat) : Rat :=
    11264*v^6+512*6*D4*v^8/(16*(1-25*v^2))
def cycles : Rat := 10*long w+9*long (u^2)
def delta : Rat := 11/1000

theorem singleLabels :
    (4/3 : Rat)^2*(h/4)^6 < 1/10 ∧
    (5/4 : Rat)*(h/5)^3 < 1/100 ∧ h/(1-h/2) < c ∧
    w < u/6 ∧ u < 21/100 ∧
    (4+10*(1/6 : Rat)^6)^2/(2*(1-1/100)) < 9 ∧
    (4+10*(1/6 : Rat)^6)*(21/100 : Rat)^6 < 1/100 := by decide +kernel
#print axioms singleLabels

theorem earAndCyclePrices :
    ears < 101/10000 ∧ cycles < 8/10000 ∧ ears + cycles < delta := by decide +kernel
#print axioms earAndCyclePrices

def t : Rat := 554/10000
theorem logPerturbation :
    t + t^2/(2*(1-t)) < (24/100)^2 ∧
    t + 2*delta*(24/100) + 2*delta^2 < 61/1000 ∧
    61/1000+(15/10000 : Rat) = 1/16 := by decide +kernel
#print axioms logPerturbation

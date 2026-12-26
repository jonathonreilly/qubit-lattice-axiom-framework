import Init
/- Per-axis winding supports through 12 distinct temporal bonds. -/
set_option maxRecDepth 60000
set_option maxHeartbeats 5000000
def b : Rat := 17/20
def h : Rat := b/2
def v : Rat := b/(4+b^2/(6+b^2/8))
def w : Rat := v*b/(6+b^2/(8+b^2/10))
def hi (n : Nat) : Rat := 10*w^n
def delta (n : Nat) : Rat := 4*v^n + hi n
def g (x : Rat) := x^2/(2*(1-x))
def first (a : Nat) := 2*v^a
def more (a : Nat) := 3*w^a/(1-(4/3)*(h/4)^a)
def allLab (a : Nat) := first a + more a
def full (a b c : Nat) :=
  more a*allLab b*allLab c + first a*more b*allLab c + first a*first b*more c
def fullEven (a b c : Nat) :=
  allLab a * allLab b * more c
def oddTheta (a b c : Nat) :=
  (full a b c + delta (a+b)*(delta (a+c)+delta (b+c)))/(1-delta (a+b))
def frac (a b c : Nat) :=
  (full a b c + delta (a+c)+delta (b+c))/(1-delta (a+b))
def errTheta (a b c : Nat) :=
  (fullEven a b c + delta (a+b)*(hi (a+c)+hi (b+c)))/(1-delta (a+b)) +
    g (frac a b c) + g (delta (a+c)) + g (delta (b+c))
def oddPair := delta 4 * delta 8 / (1-delta 4)
def pairRatio := oddPair/(1-delta 8)
def errPair := delta 4*hi 8/(1-delta 4) + pairRatio*delta 8 + g pairRatio
def c8 : Rat := 64
def c10 : Rat := 512*4*7/2
def c12 : Rat := 512*(8*165+24*84+4*35)/4
def ears : Rat := 64*8*4
def corners : Rat := c10*4/2
def cycleSum (f : Nat → Rat) := c8*f 8 + c10*f 10 + c12*f 12
def allShapes (f : Nat → Nat → Nat → Rat) (q : Rat) :=
   ears*(f 1 3 7 + f 2 4 6 + q) + corners*f 2 2 8

theorem windInputs :
    v < 207/1000 ∧ w < 3/100 ∧ (4/3:Rat)*(h/4) < 1 ∧
    (4/3:Rat)^2*(h/4)^4 < 1/10 ∧ delta 4 < 8/1000 ∧
    pairRatio < 1/1000 ∧ frac 1 3 7 < 1/1000 ∧
    frac 2 4 6 < 1/1000 ∧ frac 2 2 8 < 1/1000 := by decide +kernel
#print axioms windInputs

theorem windMain :
    cycleSum delta < 157/10000 ∧
    allShapes oddTheta oddPair < 1/1000 := by decide +kernel
#print axioms windMain

theorem windError :
    cycleSum (fun n => hi n + g (delta n)) < 1/10000000 ∧
    allShapes errTheta errPair < 2/1000000 := by decide +kernel
#print axioms windError

def sig : Rat := 7/1000
def m : Rat := 234/10000 + (84/10000)*(32/31) + 154/10000 +
    2*sig*(16/100) + sig^2*(37-1-12*(3/10))/(6*(3/10)^2)
def sevenPrice := m + 2*(155/10000)*(24/100) + 2*(155/10000)^2
def windPrice := sevenPrice + 6*(167/10000)^2 + 12*(21/10000000)

theorem windSum :
    sevenPrice < 606/10000 ∧ windPrice < 623/10000 ∧
    (623/10000:Rat) + (3/10000)^2 +
     2*(26/100)*(3/10000)/(1-(26/100)*(3/10000)) < 1/16 ∧
    (623/10000:Rat) + (623/10000:Rat)^2/(2*(1-623/10000)) < (26/100:Rat)^2 := by decide +kernel
#print axioms windSum

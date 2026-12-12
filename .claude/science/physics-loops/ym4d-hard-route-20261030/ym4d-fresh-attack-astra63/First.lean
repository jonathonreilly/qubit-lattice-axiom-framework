import Std
/- FINISH 2453. Pairs of natural numbers represent nonnegative fractions.
   Positive denominators, without reduction. All comparisons are of products. -/
structure Fr where
  n : Nat
  d : Nat

def q (n d : Nat) : Fr := ⟨n,d⟩
instance (n : Nat) : OfNat Fr n := ⟨q n 1⟩
instance : Add Fr := ⟨fun a b => ⟨a.n*b.d+b.n*a.d, a.d*b.d⟩⟩
instance : Mul Fr := ⟨fun a b => ⟨a.n*b.n, a.d*b.d⟩⟩
instance : Div Fr := ⟨fun a b => ⟨a.n*b.d, a.d*b.n⟩⟩
instance : Pow Fr Nat := ⟨fun a k => ⟨a.n^k,a.d^k⟩⟩
def ltf (a b : Fr) : Bool := (0 < a.d) && (0 < b.d) && (a.n*b.d < b.n*a.d)

set_option maxRecDepth 16000
set_option maxHeartbeats 4000000
def pl : Fr := 157/50
def cc : Fr := 22/3

theorem halfRatio :
    ltf ((32/31)*(cc+25/18)) ((49/48)*(3/2)*(25/4)) &&
    ltf (cc/(2*pl^3)*(1+2/64)^4*(64/62)+1/64^3) (1/6) &&
    ltf (2/9*(1+1/(8*64^2))*((12/11)^3/12+(9*64^3)/2^64)) (1/40) := by decide
#print axioms halfRatio

def x : Fr := 23/100
def y : Fr := 38/100
theorem endSlopes :
    ltf (25/8+pl*x^2/12) pl &&
    ltf (29/2+64*x^3/12) (64*x) &&
    ltf (23+64*y^3/12) (64*y) &&
    ltf (1+128*y/pl) 17 && ltf (1+64*y/pl) 9 &&
    ltf 7 (1+2+2+2^3/6+2^4/24+2^5/120) := by decide
#print axioms endSlopes

theorem earlyGrid :
    ltf (8/3 * (2*17*9^2/(7*22^4)+4*64^3/(2*22^7))) (7/1000) &&
    ltf (13/250+7/1000+27/100+(4/45)/64^3) (7/32+4/45+22/1000) := by decide
#print axioms earlyGrid

def r : Fr := 3/4
def m2 : Fr := 3/(2*3^2)
def m4 : Fr := (3*(3/8)+3*6/4)/3^4
theorem firstSeries :
    ltf (5/24*(1+r^2*m2+r^4*m4)+11/40+3/64^3)
        (7/18*(1+m2+m4)+14/576*(1+3*r^2*m2)) &&
    ltf (7/18*6+14/576*10) 3 &&
    ltf (5/24) (7/18) := by decide
#print axioms firstSeries

theorem firstMargin :
    ltf (9/20+1/40+22/1000+cc*(347/500)/(2*pl^2)) (49/100+11/40) := by decide
#print axioms firstMargin

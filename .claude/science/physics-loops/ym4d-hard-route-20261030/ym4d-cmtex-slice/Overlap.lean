import Init

/- Row 2446. A pair below stores value and v d/dv at the given radius v.
   Only the explicit rational price comparisons are checked. -/
set_option maxRecDepth 30000
set_option maxHeartbeats 5000000
structure Pair where
  val : Rat
  dot : Rat

namespace Pair
instance (n : Nat) : OfNat Pair n where ofNat := ⟨n, 0⟩
instance : Add Pair where add f g := ⟨f.val+g.val, f.dot+g.dot⟩
instance : Sub Pair where sub f g := ⟨f.val-g.val, f.dot-g.dot⟩
instance : Mul Pair where mul f g := ⟨f.val*g.val, f.dot*g.val+f.val*g.dot⟩
instance : Div Pair where div f g := ⟨f.val/g.val,(f.dot*g.val-f.val*g.dot)/g.val^2⟩
end Pair


def p (v : Rat) (n : Nat) : Pair := ⟨v^n,n*v^n⟩
def d (v : Rat) := 1 - 9*p v 2
def A (v : Rat) := p v 4 + 2*p v 6 + 25*p v 8 + 130*p v 10 + 4265*p v 12/d v
def Z (v : Rat) := 2*p v 6 + p v 8 + 10*p v 10 + 1289*p v 12/d v
def J (v : Rat) := 4*p v 4 + 16*(25*p v 8 + 130*p v 10 + 1289*p v 12/d v)
def Y (v : Rat) := J v/(1-16*A v)
def B (v : Rat) := 4*(Z v + A v*Y v)
def T (v : Rat) := 1+12*p v 2/d v
def P2 (v : Rat) := 2*p v 2 + 3*p v 4 + 22*p v 6 + 106*p v 8 + 6480*p v 10/d v
def P3 (v : Rat) := 2*p v 3 + 6*p v 5 + 36*p v 7 + 272*p v 9 + 19440*p v 11/d v
def Z2 (v : Rat) := p v 2 + p v 4 + 5*p v 6 + 19*p v 8 + 520*p v 10*T v
def Z3 (v : Rat) := 2*p v 3 + 6*p v 7 + 38*p v 9 + 2080*p v 11/d v
def G2 (v : Rat) := Z2 v + P2 v*Y v
def G3 (v : Rat) := Z3 v + P3 v*Y v
def v1 : Rat := 218/1000
def v2 : Rat := 24/100
def y : Rat := 400/1000000
def D : Rat := (12 + 4*(2/3))*y
def roots : Rat := 2*D
def row (v : Rat) := 1+4*v/(1-3*v)
def alpha (v : Rat) := (1+v^2)/(1-3*v^2)
def beta (v : Rat) := (1-v^2)/(1-3*v^2)
def diag (v : Rat) := 1+4*p v 4 + 60*p v 6*T v
def sq (v : Rat) := alpha v*(diag v).val + beta v*(diag v).dot
def X (v : Rat) := D*sq v/(1-D*row v)
def M (v : Rat) (z : Pair) (off : Rat) :=
   (alpha v+beta v*off)*z.val+beta v*z.dot
def K2 (v : Rat) := M v (Z2 v) (-2)/v^2 + 2*M v (Z2 v) 0 + 9*v^2*M v (Z2 v) 2
def K3 (v : Rat) := M v (Z3 v) (-3)/v^3 + 2*M v (Z3 v) (-1)/v +
   6*v*M v (Z3 v) 1 + 27*v^3*M v (Z3 v) 3
def X2 (v : Rat) := y*(K2 v - 1) + X v*D*row v
def X3 (v : Rat) := y*(K3 v/3 - 2/3) + X v*D*row v


def v3 : Rat := 26/100
def av (a b : Rat) := (9*a + 2*b)/11
def omega (v w f : Rat) := roots*(2*av (P2 v).dot (P3 v).dot +
     4*av (P2 v).val (P3 v).val + f*X w + 4*X v)
def omega1 := omega v1 v2 4
def omega2 := omega v2 v3 5
def dY (v o : Rat) := (J v).val/(1-16*(A v).val-o) +
       o/(1-16*(A v).val-o) - (Y v).val
def excess (v o : Rat) := av (X2 v) (X3 v) + X v*(Y v).val +
   (av (P2 v).val (P3 v).val+ X v)*dY v o
def e1 := excess v1 omega1
def e2 := excess v2 omega2
def rate := av (G2 v1).val (G3 v1).val
def slope := av (G2 v1).dot (G3 v1).dot
def ws : Rat := 23/10000
def wu : Rat := 29/10000
def through (c : Rat) := roots*(slope+c*rate+2*e2+c*e1) + 4*(B v1).dot*(ws+wu)
def branch := 2*((ws+wu)*slope+(ws+2*wu)*rate)
def rootVal := roots*768*(e1+branch)/2
def normVal : Rat := 2*(384/1000000:Rat)^2*(4608+(2/3)^2*1536)

def ss : Rat := 48/10000
def su : Rat := 54/10000
def y0 : Rat := 384/1000000
def eps1 := 768*roots*rate*(4*y0)^2/24



def bb : Rat := 17/20
def u : Rat := bb/(4+bb^2/(6+bb^2/8))
def uL : Rat := bb/(4+bb^2/6)
def r2L : Rat := uL*bb/(6+bb^2/8)
def j0 : Rat := (4/3)*u^6*(u*bb/6)
def h6 : Rat := 32/100000
def dd : Rat := 18/1000000

theorem overlapPrices :
    4*u^6 + 3*j0 < h6 ∧ (4/3)*bb/6 < uL ∧
    16*u^6*(u^2-r2L) < dd ∧ (6/5)*h6 = y0 ∧
    dd*9216 < 1/6 := by decide +kernel
#print axioms overlapPrices

theorem augmentedOverlap :
    (212/1000 : Rat)/(1-2*(ss+su)) < v1 ∧
    y0/(1-2*(ss+2*su)) < y ∧
    2*(B v1).val + ws < ss ∧ 2*(B v1).val + wu < su ∧
    D*row v3 < 1 ∧ 16*(A v2).val + omega2 < 1 ∧
    (8/3 : Rat)*(11/120+(11/120)^2/2)*4 > 1 ∧ 5*(8/3 : Rat)/13 > 1 ∧
    through 1 < ws ∧ through 2 < wu ∧
    (rootVal+normVal+eps1)*5/6 < 154/10000 := by decide +kernel
#print axioms augmentedOverlap

def a : Rat := 73/10000
def t : Rat := bb+2*a
def g : Rat := 1007/1000
def b0 : Rat := 24/10000
def c0 : Rat := 1/10 + 8*b0
def H : Rat := 18/10
def d2 : Rat := 31/100
def d3 : Rat := 19/100
def d4 : Rat := 22/100
def d5 : Rat := 145/1000
def f1 : Rat := 1/t + d5 + d4
def f2 : Rat := d5/t + d3/2 + d4*f1 + d2/2
def f3 : Rat := d3/(2*t) + d3/6 + d4*f2 + d2*f1/2 + d2/6
def f4 : Rat := d3/(6*t) + d3/24 + d4*f3 + d2*f2/2 + d2*f1/6 + d2/24
theorem cumulantPrices :
    (B v2).val < b0 ∧
    (212/1000 : Rat)*(1+c0+c0^2/(2*(1-c0))) < v2 ∧
    g*(1/4+(t/4)^2) < d2 ∧ t/6 < d5 ∧ 1/6+(t/6)^2 < d3 ∧
    f1 < H ∧ 2*f2 < H^2 ∧ 6*f3 < H^3 ∧ 24*f4 < H^4 := by decide +kernel
#print axioms cumulantPrices

def mu : Rat := 225/1000
def lambda : Rat := 34/100
def k4 : Rat := 1536*b0*H^4*(30*3/8)^3
def sig : Rat := 34/10000
theorem variancePrices :
    d4 + b0*H < mu ∧ d2 + b0*H^2*(10*3/8) < lambda ∧
    1536*lambda*(12*dd*mu)^2 < (12/10000:Rat)^2 ∧
    dd^2*(9216*lambda^2 + k4/4) < (22/10000:Rat)^2 ∧
    (12+22:Rat)/10000 = sig := by decide +kernel
#print axioms variancePrices

def exp4 (x : Rat) := 1+x+x^2/2+x^3/6+x^4/24+x^5/(120*(1-x/6))
def pp : Rat := 234/10000
def mid := pp + (84/10000)*(32/31) + 154/10000 +
    2*sig*(16/100) + sig^2*9*(55-1-4)/6
def del : Rat := 11/1000
theorem completePrice :
    exp4 1 < 272/100 ∧ (272/100:Rat)^4 < 55 ∧
    pp+pp^2/(2*(1-pp)) < (16/100)^2 ∧
    mid < 5/100 ∧ mid+mid^2/(2*(1-mid)) < (23/100)^2 ∧
    mid + 2*del*(23/100)+2*del^2 < 55/1000 := by decide +kernel
#print axioms completePrice

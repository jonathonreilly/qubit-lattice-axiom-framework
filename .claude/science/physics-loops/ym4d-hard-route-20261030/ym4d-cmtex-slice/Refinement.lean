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
def v1 : Rat := 216/1000
def v2 : Rat := 24/100
def y : Rat := 320/1000000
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
def ws : Rat := 166/100000
def wu : Rat := 21/10000
def through (c : Rat) := roots*(slope+c*rate+2*e2+c*e1) + 4*(B v1).dot*(ws+wu)
def branch := 2*((ws+wu)*slope+(ws+2*wu)*rate)
def rootVal := roots*768*(e1+branch)/2
def normVal : Rat := 2*(31/100000:Rat)^2*(4608+(2/3)^2*1536)

def ss : Rat := 39/10000
def su : Rat := 43/10000
def y0 : Rat := 31/100000
def eps1 := 768*roots*rate*(4*y0)^2/24


def mu : Rat := 17/1000
def sig : Rat := 22/10000
def single (f : Pair) := ((1 + 4*mu)*f.dot + 6*mu*f.val)/(1-6*sig)
def a : Rat := 73/10000
def t : Rat := 17/20 + 2*a
def pa : Rat := 1+a+8/1000000
def pb : Rat := 1-a-8/1000000
def dv : Rat := 4/3
def base : Rat := 1536*a^2*(254/1000 + (7/2000)*(dv^2*75/16 + 51/100))
def cross : Rat := 2*y0*dv*a*(9216*single (G2 v1) + 2048*single (G3 v1))
def aug := rootVal+normVal+eps1
def all3 := base+cross+aug

theorem tightenedRoots :
    (212/1000 : Rat)/(1-2*(ss+su)) < v1 ∧
    y0/(1-2*(ss+2*su)) < y ∧
    2*(B v1).val + ws < ss ∧ 2*(B v1).val + wu < su ∧
    D*row v3 < 1 ∧ 16*(A v2).val + omega2 < 1 ∧
    (8/3 : Rat)*(1/10)*4 > 1 ∧ 5*(8/3 : Rat)/13 > 1 ∧
    through 1 < ws ∧ through 2 < wu := by decide +kernel
#print axioms tightenedRoots

theorem tightenedDerivative :
    (212/1000 : Rat)/(1-4*sig) < v1 ∧
    2*(B v1).val < sig ∧ 2*(B v1).dot*(1+4*mu) < mu ∧
    (pa/pb)^2*(a/2+8/1000000)/pb^2 < a*dv*(2*t/(4+t^2/6)) ∧
    2*t/(4+t^2/6) > 2/5 ∧
    (212/1000 : Rat)*2 < 1/2 ∧
    (5/2 : Rat)*(pa/pb)^2*((a/2+8/1000000)/pb^2)^2 <
         a^2*(dv^2+51/100)*(2/5) ∧
    1/t+(t/8+22/100)/2 < dv := by decide +kernel
#print axioms tightenedDerivative

def lim : Rat := 424/10000
def eta : Rat := 11/1000
theorem sharper :
    base < 234/10000 ∧ cross < 84/10000 ∧ aug < 107/10000 ∧
    all3 < lim ∧ lim+lim^2/(2*(1-lim)) < (21/100)^2 ∧
    lim+2*eta*(21/100)+2*eta^2 < 473/10000 ∧
    (1/16 : Rat)-473/10000 = 152/10000 := by decide +kernel
#print axioms sharper

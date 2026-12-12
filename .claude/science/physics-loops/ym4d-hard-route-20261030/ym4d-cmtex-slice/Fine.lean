import Init

/- Row 2446. Tighter prices for the same supports. A pair below stores value and v d/dv at the given radius v.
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
def y : Rat := 388/1000000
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
def ws : Rat := 210/100000
def wu : Rat := 260/100000
def through (c : Rat) := roots*(slope+c*rate+2*e2+c*e1) + 4*(B v1).dot*(ws+wu)
def branch := 2*((ws+wu)*slope+(ws+2*wu)*rate)
def rootVal := roots*768*(e1+branch)/2
def normVal : Rat := 2*(376/1000000:Rat)^2*(4608+(2/3)^2*1536)

def ss : Rat := 430/100000
def su : Rat := 480/100000
def y0 : Rat := 376/1000000
def eps1 := 768*roots*rate*(4*y0)^2/24



def bb : Rat := 17/20
def u : Rat := bb/(4+bb^2/(6+bb^2/8))
def uL : Rat := bb/(4+bb^2/6)
def r2L : Rat := uL*bb/(6+bb^2/8)
def j0 : Rat := (4/3)*u^6*(u*bb/6)
def h6 : Rat := 313/1000000
def dd : Rat := 171/10000000

theorem refinedChord :
    (212/1000 : Rat)/(1-2*(ss+su)) < v1 ∧
    y0/(1-2*(ss+2*su)) < y ∧
    2*(B v1).val + ws < ss ∧ 2*(B v1).val + wu < su ∧
    D*row v3 < 1 ∧ 16*(A v2).val + omega2 < 1 ∧
    (8/3 : Rat)*(1/10)*4 > 1 ∧ 5*(8/3 : Rat)/13 > 1 ∧
    through 1 < ws ∧ through 2 < wu ∧
    (rootVal+normVal+eps1)*5/6 < 136/10000 := by decide +kernel
#print axioms refinedChord


def a : Rat := 73/10000
def tau : Rat := 8/1000000
def localD : Rat := 234/1000
def base : Rat := 1536*a^2*(localD+(24/10000)*((4/3)^2*(10*3/8)+51/100))
def velo : Rat := 48/100
def chi : Rat := 15/100
def cross : Rat := (84/10000)*(313/310)

def kL : Rat := (4/3)*uL^4*r2L^3
def kU : Rat := (4/3)*u^4*(u*bb/6)^3
def k : Rat := 61/1000000000
def e : Rat := 171/100000000
def eU : Rat := a*(4*u^6+5*j0)-12*kL
def z : Rat := 73/10000+tau
def den := 1/(1-z)^2
def w : Rat := u*bb/(6+bb^2/(8+bb^2/10))
def l1 : Rat := 2*u^3
def l2 : Rat := 3*w^3
def l3 : Rat := 4*(w*bb/8)^3/(1-1/100)
def rem6 : Rat := 10*(3/100:Rat)^6
def remPer : Rat := rem6+2*a*tau+tau^2
def remT : Rat := remPer + 2*l1*l2*(4*w*bb/8) + (3/5)*(2*l1*l3+(l2+l3)^2)
def skew : Rat := 2048*(rem6+9*(207/1000:Rat)^12)
def dev := den*(h6+dd+18*k+remT)
def tot := skew+9216*(den*remT+(dd+18*k)*(den-1)+
   h6*(den-1-2*z+2*tau)+dev^2/(2*(1-1/1000)))
def siglin : Rat := 52/1000000
def sig : Rat := 34/10000+(36/10000)*(2*e)/(2*a*(32/100000))+siglin
def centered : Rat := 9216*(dd*(1+34/100)+2*e*(1+59/100)+6*k*(1+225/1000))
def ct : Rat := 27/100
def exp4 (x : Rat) := 1+x+x^2/2+x^3/6+x^4/24+x^5/(120*(1-x/6))
def cost := (rootVal+normVal+eps1)*5/6
def core := base+cross+cost+2*sig*chi+sig^2*(26-1-12*ct)/(6*ct^2)
def q7 := core + 2*tot*(22/100) + 2*tot^2
def qW := q7 + 6*(167/10000:Rat)^2 + 12*(21/10000000)

theorem refinedBase :
    1-3*uL/bb-uL^2 < velo^2 ∧
    (velo+tau/a)^2/(996/1000)^2 < localD ∧
    base < 206/10000 ∧ base+base^2/(2*(1-base)) < chi^2 ∧
    4*u^6+j0 < h6 ∧ 6*h6/5 < y0 ∧
    16*u^6*(u^2-r2L) < dd ∧
    kU < k ∧ 16*k < 16*uL^10 ∧ eU < e := by decide +kernel
#print axioms refinedBase

theorem refinedVariance :
    1536*(34/100:Rat)*(36*k)^2 < siglin^2 ∧
    sig < 61/10000 ∧ centered < ct ∧
    exp4 (12*ct/4)^4 < 26 ∧
    core < 463/10000 ∧ core+core^2/(2*(1-core)) < (22/100)^2 := by decide +kernel
#print axioms refinedVariance

def fine7 : Rat := 486/10000
def fineW : Rat := 503/10000
theorem refinedFull :
    dev < 1/1000 ∧ tot < 52/10000 ∧
    q7 < fine7 ∧ qW < fineW ∧
    fine7+fine7^2/(2*(1-fine7)) < (225/1000)^2 ∧
    fineW+fineW^2/(2*(1-fineW)) < (23/100)^2 ∧
    fine7+(28/1000)^2+2*(225/1000)*(28/1000)/(1-(225/1000)*(28/1000)) < 1/16 ∧
    fineW+(1/40)^2+2*(23/100)*(1/40)/(1-(23/100)*(1/40)) < 1/16 := by decide +kernel
#print axioms refinedFull

import Init
/- Values and first three Euler derivatives at the comparison radius.
   Only rational arithmetic, including logarithmic implicit differentiation. -/
set_option maxRecDepth 50000
set_option maxHeartbeats 5000000

structure Jet where
  a : Rat
  b : Rat
  c : Rat
  e : Rat
namespace Jet
instance (n : Nat) : OfNat Jet n where ofNat := ⟨n,0,0,0⟩
instance : Add Jet where add x y := ⟨x.a+y.a,x.b+y.b,x.c+y.c,x.e+y.e⟩
instance : Sub Jet where sub x y := ⟨x.a-y.a,x.b-y.b,x.c-y.c,x.e-y.e⟩
instance : Mul Jet where mul x y :=
  ⟨x.a*y.a, x.b*y.a+x.a*y.b,
    x.c*y.a+2*x.b*y.b+x.a*y.c, x.e*y.a+3*x.c*y.b+3*x.b*y.c+x.a*y.e⟩
instance : Div Jet where div x y :=
  let a := x.a/y.a
  let b := (x.b-a*y.b)/y.a
  let c := (x.c-a*y.c-2*b*y.b)/y.a
  let e := (x.e-a*y.e-3*b*y.c-3*c*y.b)/y.a
  ⟨a,b,c,e⟩
-- Use the shifted jet only through its second derivative.
def dot (x : Jet) : Jet := ⟨x.b,x.c,x.e,0⟩
end Jet

def v : Rat := 214/1000
def p (n : Nat) : Jet := ⟨v^n,n*v^n,(n:Rat)^2*v^n,(n:Rat)^3*v^n⟩
def d := 1 - 9*p 2
def A := p 4 + 2*p 6 + 25*p 8 + 130*p 10 + 4265*p 12/d
def Z := 2*p 6 + p 8 + 10*p 10 + 1289*p 12/d
def J := 4*p 4 + 16*(25*p 8 + 130*p 10 + 1289*p 12/d)
def Y := J/(1-16*A)
def B := 4*(Z + A*Y)
def T := 1 + 12*p 2/d
def P := 2*p 2 + 3*p 4 + 22*p 6 + 106*p 8 + 6480*p 10/d
def Q := p 2 + p 4 + 5*p 6 + 19*p 8 + 520*p 10*T
def F := Q+P*Y
def alpha := (1+p 2)/(1-3*p 2)
def beta := (1-p 2)/(1-3*p 2)
def op (z : Jet) : Jet :=
   ((alpha-2*beta)*z+beta*z.dot)/p 2+
   2*(alpha*z+beta*z.dot) + 9*p 2*((alpha+2*beta)*z+beta*z.dot)
def mix := 6*(2*P.dot+4*P)*(1+Y)/(1-16*A)
def W := 6*(2*F.dot+3*F)/(1-8*B.dot)
def Wu := 6*(F.dot+2*F)+4*B.dot*W
def Ftwo := (op Q+Y*op P)/4 + P*mix + 2*(W*F.dot+(W+Wu)*F)
def H := 1/(1-12*B)
def one := H*F
def two := H*H*Ftwo
def D1 := 1/(1-8*B.b)
def D2 := 8*B.c*D1^3
def linear (x : Jet) := D1*x.b
def quad (x : Jet) := D1^2*x.c + D2*x.b

theorem treeBounds :
    16*A.a < 1 ∧ 12*B.a < 1 ∧ 8*B.b < 1 ∧
    (212/1000 : Rat)/(1-8*B.a) < v ∧
    one.a < 51/1000 ∧ linear one < 13/100 ∧
    two.a < 21/10 ∧ quad two < 103 := by decide +kernel
#print axioms treeBounds

def X : Rat := 34/100
def Jx : Rat := 18/10
def z0 : Rat := 51/1000
def x0 : Rat := 225/1000
def joint : Rat := Jx*(13/100)
def b1 : Rat := 73/10000
def b2 : Rat := 32/100000
def dd : Rat := 18/1000000
def price : Rat := 2*b1*b2
def centVar : Rat := 4608*price^2*
  (11*4*X*(1+z0)^2 + Jx^2*103/4 + 4*X*(21/10) + 2*joint*(3*joint))

theorem pairBounds :
    centVar < (33/10000:Rat)^2 ∧
    4608*(21/10)*(2*x0*price)^2 < (25/100000:Rat)^2 ∧
    1536*X*(6*z0*price)^2 < (5/100000:Rat)^2 ∧
    (33/10000:Rat) + 25/100000 + 5/100000 = 36/10000 := by decide +kernel
#print axioms pairBounds

def sig : Rat := 7/1000
def centered : Rat := 3/10
def expUpper (x : Rat) := 1+x+x^2/2+x^3/6+x^4/24+x^5/(120*(1-x/6))
def mid : Rat := 234/10000 + (84/10000)*(32/31) + 154/10000 +
    2*sig*(16/100) + sig^2*(37-1-12*centered)/(6*centered^2)
theorem pairExponent :
    (1007/1000:Rat)*(1/4+((865/1000)/4)^2) < 30/100 ∧
    (30/100:Rat)+(18/10)^2*(24/10000)*(10*3/8)+
      2*(225/1000)*(18/10)*(24/10000) < X ∧
    (59/100:Rat)^2 > X ∧
    9216*(dd*(1+X)+price*(1+59/100)) < centered ∧
    expUpper (9/10)^4 < 37 ∧
    mid < 53/1000 ∧ mid + mid^2/(2*(1-mid)) < (24/100)^2 := by decide +kernel
#print axioms pairExponent

def tau : Rat := 8/1000000
def z : Rat := b1+tau
def den : Rat := 1/(1-z)^2
def rem6 : Rat := 10*(3/100:Rat)^6
def remPer : Rat := rem6+2*b1*tau+tau^2
def earTot : Rat := 101/10000
def skew : Rat := 2048*(rem6+9*(207/1000:Rat)^12)
def delta : Rat := 155/10000
def logLoss : Rat := 1/(2*(1-1/1000))
def logErr : Rat := logLoss*(b2+dd+remPer+earTot/9216)^2*den^2
def tot : Rat := skew + den*(9216*remPer+earTot) +
    9216*(dd*(den-1)+b2*(den-1-2*z+2*tau)+logErr)

theorem seven :
    (17/20:Rat)/(4+(17/20:Rat)^2/(6+(17/20:Rat)^2/8)) < 207/1000 ∧
    (207/1000:Rat)*(17/20)/6 < 3/100 ∧
    den*(b2+dd+remPer+earTot/9216) < 1/1000 ∧
    tot < delta ∧
    mid + 2*delta*(24/100) + 2*delta^2 < 61/1000 := by decide +kernel
#print axioms seven
theorem residualPrices :
    let a : Rat := 61/1000
    let b : Rat := 473/10000
    let u : Rat := 26/100
    let v : Rat := 221/1000
    a+a^2/(2*(1-a)) < u^2 ∧ b+b^2/(2*(1-b)) < v^2 ∧
    a+(1/400)^2+2*(u/400)/(1-u/400) < 1/16 ∧
    b+(3/100)^2+2*(3*v/100)/(1-3*v/100) < 1/16 := by decide +kernel
#print axioms residualPrices

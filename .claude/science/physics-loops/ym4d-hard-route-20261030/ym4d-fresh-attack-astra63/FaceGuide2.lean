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

instance : Sub Fr := ⟨fun a b => ⟨a.n*b.d-b.n*a.d,a.d*b.d⟩⟩
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000

def b : Fr := 51/100
def H : Fr := 5*b
def J (x : Fr) : Fr := x*H
def Tm (x : Fr) : Fr := x^2+H^2
def Q (x : Fr) : Fr := 2*J x/(14+Tm x)
def AU (t : Fr) : Fr := 1/(4+t/(6+t/(8+t/(10+t/(12+t/(14+t/16))))))
def C (x : Fr) : Fr := let t := Tm x; let A := AU t; (J x)^2*(4*A+t*A^2-1)/t
def kOne (x : Fr) : Fr := let v := Q x; J x * AU (Tm x)+ v * C x / (3*(1-v^2))
def eTwo (x root : Fr) : Fr := let v := Q x; C x/(2*(1+root))*(1+v^2/2+v^4/(3*(1-v^2)))
def R (x i : Fr) : Fr :=
  let t := x^2
  x/(i+t/(i+2+t/(i+4+t/(i+6+t/(i+8)))))
def aa (x : Fr) : Fr := 4 * R x 4 * (R H 4)^2
def bb (x : Fr) : Fr := 3 * aa x * R x 6 * (R H 6)^2
def dd (x : Fr) : Fr := 1-bb x/4
def kk (x : Fr) : Fr := aa x / dd x
def ee (x : Fr) : Fr := 26/12 * bb x * R x 8 * (R H 8)^2 * R x 10 * (R H 10)^2 / dd x

def expU (x : Fr) : Fr := 1+x+x^2/2+x^3/6+x^4/24+x^5/(120*(1-x/6))
def k1 : Fr := 2611/10000
def e1 : Fr := 452/100000
def e2 : Fr := 873/10000
def k3 : Fr := 1334/10000
def e3 : Fr := 29/10000
def k4 : Fr := 555/1000
def e4 : Fr := 73/1000
def EP (k M err W e : Fr) : Bool :=
    ltf (expU k) M &&
    ltf (M*(err+29*k^2/100-(1/6-7/100)*k^3+k^4/24)) W &&
    ltf (M*err+(29*k^2/100+k^3/6+M*k^4/24)/(1+k+k^2/2)) W &&
    ltf W 1 && ltf (W+W^2/(2*(1-W))+M*err) (2*e)

def r : Fr := b/4
def s : Fr := 699/10000
def t : Fr := 363/10000
def d : Fr := 1392/10000
def u : Fr := 1372/10000
def al : Fr := 759/10000

def U : Fr := 2*(1+2*s)
def V : Fr := 6*d^2
def h : Fr := 1365/1000
def lam : Fr := 838/1000
def F : Fr := 6-3*h/(1-r)
def a0 : Fr := 1-u^2
def D0 : Fr := 1+3*t
def q0 : Fr := a0/D0
def K0 : Fr := (1+3*r)*u^2+3*(1-r)*al^2

def mil (x : Fr) : Nat := x.n*1000000 / x.d
#reduce mil (expU k4)
#reduce mil (expU e2)
#reduce mil (expU e4)
#reduce mil (h*(U-V))
#reduce mil ((4-h)*V)
#reduce mil (4*F)
#reduce mil (K0)
#reduce mil ((a0-lam*D0)*(h-lam)+(D0-a0)^2/D0)
#reduce mil (q0)
#reduce mil (1-lam*(h-lam))
#reduce mil (4*((H/6)*(H/8))^3)

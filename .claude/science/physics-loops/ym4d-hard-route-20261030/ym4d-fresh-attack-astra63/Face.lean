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

theorem pivotsAndSecants :
    ltf (14/8) 2 && ltf (14/(11/3)) 4 &&
    ltf H 3 && ltf (H^2) 14 &&
    ltf ((Q b)^2+(99/100)^2) 1 &&
    ltf ((Q H)^2+(87/100)^2) 1 &&
    ltf (kOne b) k1 && ltf (eTwo b (99/100)) e1 &&
    ltf (eTwo H (87/100)) e2 := by decide
#print axioms pivotsAndSecants

theorem coefficients :
    ltf ((6/5)^2*(51/240)^3) (1/26) &&
    ltf (8+H^2/10) 9 && ltf (6+H^2/8) 8 &&
    ltf (4+H^2/6) ((76/100)*(6+H^2/9)) &&
    ltf ((4+H^2/6)/8) (64/100) &&
    ltf (4*(H^2/48)^3) (1/100) &&
    ltf (97/100) (dd H) &&
    ltf (21/100) (3/4*(2/3)^3*(97/100)) &&
    ltf (3/4*(76/100)^3/(99/100)^2) (41/100) &&
    ltf (1/2*((76/100)*(64/100))^3/(99/100)^3) (7/100) &&
    ltf (kk b) k3 && ltf (kk H) k4 &&
    ltf (ee b) (1/1000000) && ltf (ee H) (8/100000) := by decide
#print axioms coefficients

theorem logarithms :
    ltf ((14/25)/6+(14/25)^3/120) (9/100+(14/25)^2/24) &&
    EP k3 (1144/1000) (1/1000000) (57/10000) e3 &&
    EP k4 (1743/1000) (8/100000) (1345/10000) e4 := by decide
#print axioms logarithms

theorem correlations :
    ltf (k1/4+e1) s && ltf (k3/4+e3) t &&
    ltf (k1/4*expU e2+e1) al && ltf (r*expU e2) d &&
    ltf (r*expU e4) u := by decide
#print axioms correlations

theorem highPart :
    ltf V ((1-h/4)*U) && ltf (h*(U-V)) ((1719/1000)^2) &&
    ltf ((4-h)*V) ((554/1000)^2) &&
    ltf ((1719/1000+554/1000)^2) (4*F) := by decide
#print axioms highPart

theorem faceSchur :
    ltf (3*t) 1 && ltf lam h && ltf 5 (6*lam) &&
    ltf (2*(1-q0)) (h-lam) && ltf (1-lam*(h-lam)) (q0^2) &&
    ltf (lam*D0) a0 && ltf K0 (4111/100000) &&
    ltf (4207/100000) ((a0-lam*D0)*(h-lam)+(D0-a0)^2/D0) := by decide
#print axioms faceSchur


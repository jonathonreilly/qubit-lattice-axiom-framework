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

def mil (x : Fr) : Nat := x.n*1000000 / x.d
#reduce mil (Q b)
#reduce mil (Q H)
#reduce mil (C b)
#reduce mil (C H)
#reduce mil (kOne b)
#reduce mil (eTwo b (99/100))
#reduce mil (eTwo H (87/100))
#reduce mil (R H 4)
#reduce mil (kk b)
#reduce mil (kk H)
#reduce mil (ee b)
#reduce mil (ee H)
#reduce mil (dd b)
#reduce mil (dd H)

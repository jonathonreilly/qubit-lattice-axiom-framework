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
def z : Fr := 107/100
def m : Fr := (1+z)/2
def R : Fr := 51/400
def a : Fr := 162/1000
def c : Fr := 65/100
def cost : Fr := 27/1000

theorem timeWeights :
    ltf (2*(a*(m-1)+R/2*(z^2-z))) cost &&
    ltf (2*(R/2*(z^2-z+2*(z^2-1)/c))) (cost*z^2+2*a*(z^2-m)) &&
    ltf (6*(R/2*(z-1+c*(z^2-1)))) (cost*z+6*a*(z-m)) &&
    ltf (6*(a+R)/2*(103/100-1)) cost := by decide
#print axioms timeWeights


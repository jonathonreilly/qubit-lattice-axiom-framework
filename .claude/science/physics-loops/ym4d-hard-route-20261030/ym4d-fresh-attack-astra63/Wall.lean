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

def fact : Nat → Nat
| 0 => 1
| k+1 => (k+1) * fact k

def expLower (x : Fr) : Nat → Fr
| 0 => 1
| k+1 => expLower x k + x^(k+1) / q (fact (k+1)) 1

def k : Fr := 25/8

theorem slope : ltf k ((157/50)*(299/300)) &&
    ltf (25/128) (299/1500) &&
    ltf (250/11) (expLower k 12) := by decide
#print axioms slope

theorem axisTerms : ltf (16/3 * (11/250) * (250/239)^3) (27/100) := by decide
#print axioms axisTerms

theorem roots :
    ltf ((223/100)^2) 5 && ltf ((282/100)^2) 8 &&
    ltf ((346/100)^2) 12 && ltf ((18/5)^2) 13 &&
    ltf (13*(4/5)^2) 9 := by decide
#print axioms roots

theorem shellExpsA :
    ltf 513 (expLower (k*2) 16) &&
    ltf 1050 (expLower (k*223/100) 16) &&
    ltf 6650 (expLower (k*282/100) 19) := by decide
#print axioms shellExpsA

theorem shellExpsB :
    ltf 11500 (expLower (k*3) 19) &&
    ltf 48000 (expLower (k*346/100) 21) &&
    ltf 74000 (expLower (k*18/5) 21) := by decide
#print axioms shellExpsB

theorem tailExps :
    ltf 12 (expLower (k*4/5) 8) &&
    ltf 400 (expLower 6 14) &&
    ltf 2 (expLower (7/8) 2) := by decide
#print axioms tailExps

theorem offAxisTerms :
    ltf (8/3 * (4/511 + 8/1048 + 12/6648 + 8/11498 + 8/47998 +
          16/73998 * (12/11) + 48*799/(400*399^2) +
          4*128^3/22^8)) (13/250) := by decide
#print axioms offAxisTerms

theorem zeroGrid :
    ltf (13/250) (7/32) &&
    ltf (13/250 + 27/100 + (4/45)/64^3) (7/32 + 4/45 + 3/200) := by decide
#print axioms zeroGrid

theorem fullMargin :
    ltf (9/20 + 1/40 + 3/200 + 1/50 + 1/1000) (22/3 * (69/100) * (7/22)^2) := by decide
#print axioms fullMargin

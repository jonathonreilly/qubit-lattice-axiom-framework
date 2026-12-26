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
def pu : Fr := 22/7
def cc : Fr := 22/3
def lowLog : Fr := 69/100
def hiLog : Fr := 347/500

theorem piEndpoints :
    ltf (pl + 16/(3*5^3) + 4/239) (16/5) &&
    ltf (16/5 + 16/(5*5^5) + 4/(3*239^3)) (pu + 16/(3*5^3) + 4/239) := by decide
#print axioms piEndpoints

theorem logEndpoints :
    ltf lowLog (2/3+2/81) &&
    ltf (2/3+2/81+2/5/3^5*9/8) hiLog := by decide
#print axioms logEndpoints

def fact : Nat → Nat
| 0 => 1
| k+1 => (k+1) * fact k

def expLower (x : Fr) : Nat → Fr
| 0 => 1
| k+1 => expLower x k + x^(k+1) / q (fact (k+1)) 1

theorem expEndpoints :
    ltf 23 (expLower pl 11) &&
    ltf (expLower pu 9 + (pu^10 / q (fact 10) 1)*(3/2)) 24 &&
    ltf 10 (expLower (4*pl/5) 6) := by decide
#print axioms expEndpoints

theorem tailBound :
    ltf (cc/(2*pl^3) * (1+2/128)^4 * (128/126) + 1/128^3) (1/6) := by decide
#print axioms tailBound

theorem endBound :
    ltf (2/9*(1+1/(8*128^2)) * ( (12/11)^3 / 12 + (9*128^3)/2^128 )) (1/40) := by decide
#print axioms endBound

theorem heatBounds :
    ltf ((177/100)^2) pl &&
    ltf (4*(6+3+8/9+26/4)) (12*pl*(177/100)) &&
    ltf ((12/11)^3) 2 := by decide
#print axioms heatBounds

theorem etaBound :
    ltf 3 (4*pl*(91/400) + (6/(24*pu))*(11/6)) &&
    ltf (8/5) (3/2 + 6/(24*pu)*(1+1/pu)) := by decide
#print axioms etaBound

theorem firstHalf :
    ltf (cc*(91/400/6+12/320*(4/189))) (33/125 + cc/360) := by decide
#print axioms firstHalf

theorem cothTail :
    ltf (2*cc/(2*pl)^3*(6/528 + 10/5289 + 26/(528*528))) (1/1000) := by decide
#print axioms cothTail

theorem fullDeficit :
    ltf (33/125 + cc*hiLog/(2*pl^2) + 1/1000)
        (9/20 + cc*(8/5)/(16*pu^2)) := by decide
#print axioms fullDeficit

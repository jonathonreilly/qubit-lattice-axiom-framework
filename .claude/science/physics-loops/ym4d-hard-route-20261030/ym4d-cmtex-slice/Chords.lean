import Init

/- Row 2446. A pair below stores value and v d/dv at v = 27/125.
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

def v : Rat := 27/125
def p (n : Nat) : Pair := ⟨v^n,n*v^n⟩
def d := 1 - 9*p 2
def A := p 4 + 2*p 6 + 145*p 8/d
def Z := 2*p 6 + p 8 + 30*p 10 + 1449*p 12/d
def J := 4*p 4 + 16*(97*p 8 + 347*p 10/d)
def Y := J/(1-16*A)
def B := 4*(Z + A*Y)
def T := 1+12*p 2/d
def P2 := 2*p 2 + 16*p 4 + 60*p 6*T
def P3 := 5*p 3 + 64*p 5/d
def Z2 := p 2 + 2*p 4 + 5*p 6 + 144*p 8*T
def Z3 := 3*p 3 + 5*p 5 + 38*p 7 + 576*p 9/d
def G2 := Z2 + P2*Y
def G3 := Z3 + P3*Y
def s : Rat := 3/1000
def m : Rat := 24/1000
def r : Rat := 212/1000
def liftPrice (f : Pair) := ((1+4*m)*f.dot+6*m*f.val)/(1-6*s)

theorem atRadius :
    0 < d.val ∧ 16*A.val < 1 ∧ r/(1-4*s) < v ∧
    2*B.val < s ∧ 2*B.dot*(1+4*m) < m := by decide +kernel
#print axioms atRadius

theorem chordMoments :
    liftPrice G2 < 18/100 ∧ liftPrice G3 < 18/100 := by decide +kernel
#print axioms chordMoments

def b : Rat := 17/20
def u : Rat := b/(4+b^2/(6+b^2/8))
def a : Rat := 73/10000
theorem price6 :
    4*u^6 < 31/100000 ∧
    2*11264*(31/100000 : Rat)*(153/100)*a*(18/100) < 141/10000 := by decide +kernel
#print axioms price6

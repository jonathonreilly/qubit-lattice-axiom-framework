/- OpenAI gpt-6.3-astra | persistent | FINISH 2467 | not an audit
   Closed numerical coefficients in FZ.  This file is self-contained.
   Pairs of negative terms have been brought to the other side where needed. -/
namespace SpinImpact
def fac : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fac n
def lap (n : Nat) := 2^(n+1)*fac n

theorem gaussianFour :
   (lap 4 = 768) ∧
   (8*lap 3 = 768) ∧ (2*lap 4 = 8*lap 3 + 768) ∧
   (12*(8*lap 2 + lap 4) = 2*768 + 12*8*lap 3) ∧
   (12*4*lap 3 = 4*768 + 12*8*lap 2) ∧
   (12*4*lap 2 = 768) ∧
   (12*lap 4 = 3*768 + 12*6*lap 3) ∧ (12*6*lap 3 = 9*768) := by decide
#print axioms gaussianFour

-- Twice the numerator coefficients in ascending powers of t.
def va (k : Int) : Int := if k == 0 || k == 2 then 2 else if k == 1 then -8 else 0
def vb (k : Int) : Int := if k == 0 then -3 else if k == 1 then 9 else 0
def eul (f : Int → Int) (c k : Int) : Int :=
  (2*k+c)*f k + (2*k+c-12)*f (k-1)
def cancelV (k : Int) := eul va 6 k + eul vb 4 k
theorem eulerRelation :
   (cancelV 0 = 0) ∧ (cancelV 1 = 0) ∧ (cancelV 2 = 0) ∧ (cancelV 3 = 0) := by decide
#print axioms eulerRelation

def moment (k : Nat) : Int := Int.ofNat (fac k * fac (6-k))
theorem zeroSecond :
   -8*moment 1 + 44*moment 2 + 64*moment 3 - 32*moment 4 -
     40*moment 5 + 4*moment 6 = 0 := by decide
#print axioms zeroSecond

def front := moment 0 + moment 5
def middle := moment 1 + moment 4
def lastPair := moment 2 + moment 3
theorem normalizeSpin :
   (-18*front + 150*middle + 600*lastPair = 6*12*front) ∧
   (6*front + 30*middle + 24*lastPair = 6*12*middle) ∧
   (6*front + 6*middle = 6*12*lastPair) ∧
   (9-3 = (6:Int)) ∧ ((-27:Int)+33 = 6) ∧ ((-108:Int)+108 = 0) := by decide
#print axioms normalizeSpin

theorem bases :
   (2*5*6*3*9*8*64^2 < 2^31) ∧
   (2*128*2^30*2^26 < 2^72) ∧
   (2*8*128*3*2^10*2^26 < 2^70) ∧
   (2*128*12*10^25*2^70 < 2^176) ∧
   (8*6+4*7=72+4) := by decide
#print axioms bases
end SpinImpact

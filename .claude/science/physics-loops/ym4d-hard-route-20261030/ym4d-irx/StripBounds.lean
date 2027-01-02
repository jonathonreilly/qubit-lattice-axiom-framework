import Init

/-!
Exact rational comparisons for row 1912, sections 1, 3, 4 and 6.
Every fraction below has a positive literal denominator or a product of
positive denominators. No rounding or compiled evaluator is needed.
The Gibbs-law and path comparisons are the hand proofs in the research note.
-/
namespace YM4D.IRX

structure Fraction where
  num : Nat
  den : Nat

def frac (n d : Nat) : Fraction := ⟨n, d⟩

instance (n : Nat) : OfNat Fraction n where
  ofNat := frac n 1

instance : Add Fraction where
  add a b := frac (a.num * b.den + b.num * a.den) (a.den * b.den)

instance : Mul Fraction where
  mul a b := frac (a.num * b.num) (a.den * b.den)

def atMost (a b : Fraction) : Bool :=
  decide (0 < a.den ∧ 0 < b.den ∧ a.num * b.den ≤ b.num * a.den)

def below (a b : Fraction) : Bool :=
  decide (0 < a.den ∧ 0 < b.den ∧ a.num * b.den < b.num * a.den)

def larger (a b : Fraction) : Fraction := if atMost a b then b else a

def x : Fraction := frac 11 100
def planar : Fraction := frac 17 10
def endShape : Fraction := frac 6 5

def spokeShape (endSpoke : Bool) : Fraction := if endSpoke then endShape else 1
def spokeReward (endSpoke : Bool) : Fraction := if endSpoke then planar else 1
def spokeDegree (endSpoke : Bool) : Fraction := if endSpoke then 4 else 3 + endShape

def rung (trial spoke interiorReward endReward : Fraction) : Fraction :=
  larger (interiorReward + x * (4 * spoke + 2 * trial))
         (endReward + x * ((4 + endShape) * spoke + trial))

def childReturn : Fraction := frac 9 25
def childLaunch : Fraction := frac 37 100

def returnRows (endSpoke : Bool) : Bool :=
  let a := frac 17 4
  let p := frac 87 10
  let o := frac 11 4
  let l := spokeShape endSpoke
  let inner := x * (spokeDegree endSpoke * a + larger o (childReturn * l * a))
  atMost (rung p a 4 (4 + endShape)) p &&
  atMost (rung o a 0 0) o &&
  atMost (l + inner + x * p) (l * a) &&
  atMost (x * (l + inner)) (childReturn * l)

def terminalRows (endSpoke : Bool) : Bool :=
  let u := frac 19 5
  let y := frac 22 5
  let l := spokeShape endSpoke
  let d := spokeDegree endSpoke
  let physical := spokeReward endSpoke
  let inner := larger (x * (d * u + y))
                      (childLaunch * l + x * (d + childReturn * l) * u)
  atMost (rung y u planar planar) y &&
  atMost (physical + inner + x * y) (l * u) &&
  atMost (x * (physical + inner)) (childLaunch * l)

def rootRows (children : Nat) (endSpoke : Bool) : Bool :=
  let w : Fraction := 4
  let z := frac 23 5
  let c := frac children 1
  let missing := frac (2 - children) 1
  let l := spokeShape endSpoke
  let next := (spokeDegree endSpoke + c * childReturn * l) * w + missing * z
  let normalAfterPin := (2 + endShape + c * childReturn) * w + missing * z
  atMost (rung z w planar planar) z &&
  atMost (spokeReward endSpoke + c * childLaunch * l + x * next) (l * w) &&
  atMost (x * (1 + c * childLaunch + x * normalAfterPin)) (frac 191 500) &&
  atMost (x * larger (endShape * w) z) (frac 66 125)

theorem strip_rows :
    (returnRows false && returnRows true && terminalRows false && terminalRows true &&
     rootRows 1 false && rootRows 1 true && rootRows 2 false && rootRows 2 true) = true := by
  decide +kernel

def coverAndReturns : Bool :=
  let normal := frac 191 500
  let other := frac 66 125
  let q := frac 83 85
  let fullSpoke := frac 36 5
  let fullRung := frac 22 5 + x * frac 87 10 * fullSpoke
  atMost (frac 5 2 * normal) (frac 191 200) &&
  atMost (frac 191 200) q &&
  atMost (4 * normal + frac 1 4 * other) (q * planar) &&
  atMost (frac 19 5 + x * frac 17 4 * fullSpoke) fullSpoke &&
  atMost fullRung 12 && atMost fullRung (fullSpoke * planar) &&
  atMost (endShape * fullSpoke) 12 && atMost endShape planar

theorem all_entry_prices : coverAndReturns = true := by decide +kernel

/-- The geometric exponential bound and a rational lower bound on sqrt(3)
give this rational upper bound on the single-link slope. -/
def slopeCap (expCap expExcess invFourSqrtThree : Fraction) : Fraction :=
  frac 1 8 * (expCap + 1) + expCap * expExcess * invFourSqrtThree

theorem single_link_box :
    (below (slopeCap (frac 50 49) (frac 1 49) (frac 1 6)) (frac 257 1000) &&
     below (18 * frac 201 200 * frac 21 100 * frac 257 1000 + frac 1 50)
           (frac 997 1000)) = true := by
  decide +kernel

def distanceWeight : Fraction := frac 20001 20000
def baseCoefficient : Fraction := frac 83 85

/-- Test (17) after multiplication by its positive denominator.
Writing the test this way avoids subtraction of natural numerators. -/
def stripTest (excess mixed q : Fraction) : Bool :=
  let loss := frac 31 5 * excess + 12 * mixed
  let inflow := baseCoefficient * (1 + excess) + 12 * frac 21 20 * mixed
  below loss 1 && below (inflow + q * loss) q

def coarseSquareBox : Bool :=
  let mixed := frac 1 2000
  let q := frac 99 100
  let inflow := baseCoefficient + 12 * frac 21 20 * mixed
  below (frac 1001 1000 * inflow + q * 12 * mixed) q

def squareBoxes : Bool :=
  let slope2000 := slopeCap (frac 1000 999) (frac 1 999) (frac 1 6)
  let slope500 := slopeCap (frac 250 249) (frac 1 249) (frac 7 48)
  let slope4096 := slopeCap (frac 2048 2047) (frac 1 2047) (frac 1 6)
  let mixedCap := frac 47 1000
  below slope2000 (frac 2503 10000) &&
  below (distanceWeight * 4 * slope2000) (1 + frac 13 10000) &&
  below (distanceWeight * frac 219 500 * slope500) x &&
  stripTest (frac 13 10000) (frac 1 2000) (frac 999 1000) &&
  stripTest 0 (frac 9 10000) (frac 999 1000) &&
  below (frac 3 64 * distanceWeight * distanceWeight * distanceWeight) mixedCap &&
  stripTest 0 (mixedCap * frac 1 50) (frac 9999 10000) &&
  below (distanceWeight * 4 * slope4096) (1 + frac 63 100000) &&
  stripTest (frac 63 100000) (mixedCap * frac 1 64) (frac 9999 10000)

theorem polymer_boxes : (coarseSquareBox && squareBoxes) = true := by decide +kernel

theorem size_three_norm :
    (atMost (frac 7 (30 * 24)) (frac 1 100) &&
     atMost (frac 201 200 * frac 201 200 * frac 7 (30 * 12)) (frac 1 50)) = true := by
  decide +kernel

def pairTail : Bool :=
  let y := frac 51 400
  let t := frac 5041 5100
  let self := frac 128 1000
  let cross := frac 16 1000
  below self (t*y + self*y*y) && below cross (t*y*y + cross*y*y)

theorem paired_tail_prices : pairTail = true := by decide +kernel

#print axioms strip_rows
#print axioms all_entry_prices
#print axioms single_link_box
#print axioms polymer_boxes
#print axioms size_three_norm
#print axioms paired_tail_prices

end YM4D.IRX

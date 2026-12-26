import Init

set_option autoImplicit false

namespace FlatPrice

-- For Lean 4.36.0. On replay the kernel checks the natural-number comparisons
-- stated below: the unit-coupling counterexample margins, the lower coupling,
-- the partition-function constants, and the six rational cutoff-table rows.
-- The graph, the Gibbs measures, reflection positivity, integration and the
-- spectral identities are justified in the accompanying written proof.

abbrev FractionPair := Nat × Nat

def whole (n : Nat) : FractionPair := (n, 1)

def plus (a b : FractionPair) : FractionPair :=
  (a.1 * b.2 + b.1 * a.2, a.2 * b.2)

def times (a b : FractionPair) : FractionPair :=
  (a.1 * b.1, a.2 * b.2)

def divide (a b : FractionPair) : FractionPair :=
  (a.1 * b.2, a.2 * b.1)

def power (a : FractionPair) (n : Nat) : FractionPair :=
  (a.1 ^ n, a.2 ^ n)

def below (a b : FractionPair) : Bool := decide (a.1 * b.2 < b.1 * a.2)

def ratioBound (b last : FractionPair) : FractionPair :=
  let square : FractionPair := power b 2
  let inner : FractionPair := plus (whole 6) (divide square last)
  divide b (plus (whole 4) (divide square inner))

def pencil (a : FractionPair) : FractionPair :=
  plus (divide (whole 1) a) (times (whole 5) a)

-- Positive and negative terms of the ball-area Taylor brackets are placed on
-- opposite sides of comparisons so natural-number subtraction is unnecessary.
def areaPositive (d : FractionPair) : FractionPair :=
  plus (times (2, 3) (power d 3)) (times (4, 315) (power d 7))

def areaNegative (d : FractionPair) : FractionPair := times (2, 15) (power d 5)

def passRow (b d p a : FractionPair) (h : Nat) : Bool :=
  let x : FractionPair := divide d (whole 4)
  let ballCap : FractionPair := plus (times (25, 8) p) (areaNegative d)
  let left : FractionPair := plus (plus (whole 6) (divide (power x 4) (whole 6))) (1, 6000)
  let right : FractionPair := plus (pencil a) (times (whole 2) (power x 2))
  below (ratioBound b (whole 8)) a && below (areaPositive d) ballCap &&
    below (times (whole (5 * 50 ^ h)) (power p 2)) (whole 1) && below left right

def failRow (b d p a factor : FractionPair) (h : Nat) : Bool :=
  let x : FractionPair := divide d (whole 4)
  let last : FractionPair := plus (whole 8) (divide (power b 2) (whole 10))
  let negative : FractionPair := plus (areaNegative d) (times (2, 2835) (power d 9))
  let left : FractionPair := plus (plus (pencil a) (times (whole 2) (power x 2))) (1, 20000)
  let forest : FractionPair := plus (whole 1) (times (11, 48) (power b 2))
  below a (ratioBound b last) && below (plus (times (22, 7) p) negative) (areaPositive d) &&
    below (whole 1) (times (whole (50 ^ h)) (times factor (power p 2))) &&
    below left (whole 6) && below factor forest

theorem momentAndUnitMargins :
    (512 : Nat) * (1 * 3 * 5 * 7 * 9) = 21 * (4 * 6 * 8 * 10 * 12) ∧
    (19 : Nat)^2 < 3 * 11^2 ∧ below (plus (17, 4) (20, 17)) (plus (whole 2) (38, 11)) = true ∧
    (17 : Nat) * 6 * 50 = 51 * 4 * 25 ∧ (8 : Nat) * 50 < 4^11 ∧
    (9 : Nat) < 50 ∧ (189 : Nat) < 4 * 50 := by decide

theorem lowerCoupling :
    below (ratioBound (96, 125) (whole 8)) (3, 16) = true ∧
    (2 : Nat) * 15^11 < 16^11 := by decide

theorem partitionConstants :
    below (plus (277, 16) (divide (23, 10) (7, 10))) (whole 21) = true ∧
    below (ratioBound (63, 25) (whole 8)) (13, 25) = true ∧
    below (plus (9, 5) (divide (power (8, 5) 2) (times (whole 12) (13, 15)))) (41, 20) = true ∧
    below (plus (whole 1) (divide (times (whole 4) (power (13, 25) 4)) (55, 64))) (power (7, 6) 2) = true ∧
    below (times (power (41, 20) 2) (7, 6)) (whole 5) = true := by decide

theorem physicalPass : passRow (167, 200) (137, 200) (1, 16) (20294, 100000) 1 = true := by decide

theorem physicalFlatFail :
    failRow (169, 200) (9, 10) (1314, 10000) (205232, 1000000) (29, 25) 1 = true := by decide

theorem physicalNormalizedFail :
    failRow (847, 1000) (467, 500) (142, 1000) (20569, 100000) (1, 1) 1 = true := by decide

theorem nodePass :
    passRow (1651, 2000) (349, 1000) (89, 10000) (200755, 1000000) 2 = true := by decide

theorem nodeFlatFail :
    failRow (207, 250) (57, 125) (19, 1000) (20132, 100000) (23, 20) 2 = true := by decide

theorem nodeNormalizedFail :
    failRow (829, 1000) (12, 25) (22, 1000) (20155, 100000) (1, 1) 2 = true := by decide

#print axioms momentAndUnitMargins
#print axioms lowerCoupling
#print axioms partitionConstants
#print axioms physicalPass
#print axioms physicalFlatFail
#print axioms physicalNormalizedFail
#print axioms nodePass
#print axioms nodeFlatFail
#print axioms nodeNormalizedFail

end FlatPrice

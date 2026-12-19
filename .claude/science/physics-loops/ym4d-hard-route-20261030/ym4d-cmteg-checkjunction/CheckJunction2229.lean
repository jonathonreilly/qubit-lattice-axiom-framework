/- Row 2229. Core Lean, integer arithmetic.
   The analytic correspondence to the column and the uniform error bounds
   are proved in the accompanying library note. -/
import Std

namespace R2229

set_option maxRecDepth 50000
set_option maxHeartbeats 4000000
set_option exponentiation.threshold 1024

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- The Haar moment of the fundamental character y is Catalan(k/2) for even k. -/
def haarMoment (k : Nat) : Nat :=
  if k % 2 = 0 then fact k / (fact (k / 2) * fact (k / 2 + 1)) else 0

/-- 20! times the unnormalized moment of y^i against the Taylor cap. -/
def capMoment (i : Nat) : Int :=
  Int.ofNat (((List.range 21).map fun k => (fact 20 / fact k) * haarMoment (k + i)).sum)

def charPoly : Nat → List Int
  | 0 => [1]
  | 1 => [0, 1]
  | 2 => [-1, 0, 1]
  | 3 => [0, -2, 0, 1]
  | _ => []

def derivative (p : List Int) : List Int :=
  p.tail.zipIdx.map fun (coef, k) => coef * (k + 1 : Nat)

/-- Weighted inner product in the scalar or one vector component basis.
    Angular averaging supplies the factor 4 - y^2 in the vector basis. -/
def capPair (vector : Bool) (p q : List Int) : Int :=
  (p.zipIdx.map fun (a, i) =>
    (q.zipIdx.map fun (b, j) =>
      let k := i + j
      a * b * (if vector then 4 * capMoment k - capMoment (k + 2) else capMoment k)).sum).sum

def capMean : Int := capMoment 0

def electricNum (m : Nat) : Int := capPair false (charPoly m) [1]

def electricDen (m : Nat) : Int := (m + 1 : Nat) * capMean

def basis (vector : Bool) (m : Nat) : List Int :=
  if vector then derivative (charPoly m) else charPoly m

/-- The symmetric pencil at price t / 10^7 after a positive diagonal congruence. -/
def entry (vector : Bool) (t : Int) (m n : Nat) : Int :=
  let cap := capPair vector (basis vector m) (basis vector n)
  let normSq : Int := if vector then Int.ofNat (m * (m + 2)) else 1
  let mass := if m = n then t * capMean * normSq * electricDen m ^ 4 else 0
  10 ^ 7 * electricNum m ^ 2 * electricNum n ^ 2 * cap - mass

def matrix (vector : Bool) (t : Int) : List (List Int) :=
  let modes := if vector then [1, 2, 3] else [0, 1, 2, 3]
  modes.map fun m => modes.map fun n => entry vector t m n

/-- Laplace expansion in the first row. -/
def det : Nat → List (List Int) → Int
  | 0, _ => 1
  | _ + 1, [] => 0
  | n + 1, first :: rest =>
    (first.zipIdx.map fun (a, j) =>
      let minor := rest.map fun row => row.eraseIdx j
      (if j % 2 = 0 then a else -a) * det n minor).sum

/-- Nonzero leading minors permit ordinary symmetric elimination.
    Consecutive minors of the same sign give a positive pivot. -/
def positiveCount (rows : List (List Int)) : Option Nat :=
  let ds := (List.range (rows.length + 1)).map fun k =>
    det k ((rows.take k).map fun row => row.take k)
  if ds.any (fun d => decide (d = 0)) then none
  else some (((ds.zip ds.tail).filter fun (a,b) => decide (a > 0) == decide (b > 0)).length)

theorem scalarBelow : positiveCount (matrix false 225049) = some 2 := by decide
#print axioms scalarBelow

theorem scalarAbove : positiveCount (matrix false 225051) = some 1 := by decide
#print axioms scalarAbove

theorem vectorBelow : positiveCount (matrix true 306463) = some 1 := by decide
#print axioms vectorBelow

theorem vectorAbove : positiveCount (matrix true 306465) = some 0 := by decide
#print axioms vectorAbove

/-- 2 * 2^21 / 21! < 10^(-13). -/
theorem taylorRemainder : 2 * 2^21 * 10^13 < fact 21 := by decide
#print axioms taylorRemainder

/-- 9 / (5!)^4 + 39 / 10^12 < 1 / 10^7. -/
theorem columnError :
    (9 * 10^12 + 39 * fact 5 ^ 4) * 10^7 < fact 5 ^ 4 * 10^12 := by decide
#print axioms columnError

/-- Widen the four finite thresholds by one unit, then square the ratio. -/
theorem junctionRatio :
    18543 * 225052^2 < 10000 * 306462^2 ∧
    10000 * 306466^2 < 18545 * 225048^2 := by decide
#print axioms junctionRatio

/-- Bounds used at y = R for the row-1953 mixture. -/
theorem twinBounds :
    4 * 2^15 < 2^384 ∧ 64 * 18 * 2^15 < 2^384 ∧
    3 * (4 * 5 + 1) < 64 ∧ 75 < 3^4 := by decide
#print axioms twinBounds

/-- At b = 3/2, kappa <= 1 + 3 * 3/32 < (5/4)^2. -/
theorem fourthTwinTest :
    (32 + 3 * 3) * 16 < 32 * 25 ∧ 3^4 * 147 < 8^4 * 4 := by decide
#print axioms fourthTwinTest

/-- Racah's formula for {n/2 n/2 c; n/2 n/2 f} when its sum has one term.
    Both repeated triangle factors are squares, hence rational. -/
def racahSingle (n c f : Nat) (answerNum : Int) (answerDen : Nat) : Prop :=
  let z := max (n + c) (n + f)
  let tri (k : Nat) := fact (n - k) * fact k ^ 2
  let numerator := (-1 : Int) ^ z * Int.ofNat (tri c * tri f * fact (z + 1))
  let denominator := fact (n + c + 1) * fact (n + f + 1) *
    fact (z - n - c) ^ 2 * fact (z - n - f) ^ 2 * fact (2*n - z) *
    fact (n + c + f - z) ^ 2
  c ≤ n ∧ f ≤ n ∧ z = min (2*n) (n+c+f) ∧
    numerator * Int.ofNat answerDen = answerNum * Int.ofNat denominator

instance (n c f : Nat) (s : Int) (d : Nat) : Decidable (racahSingle n c f s d) := by
  unfold racahSingle
  infer_instance

theorem wignerPhases :
    racahSingle 1 0 0 (-1) 2 ∧ racahSingle 2 0 1 (-1) 3 ∧
    racahSingle 1 1 1 1 6 := by decide
#print axioms wignerPhases

/-- Scalar expectation of chi_1 in y, and three times the normalized
    vector expectation in the first vector mode, before the Wilson cap. -/
theorem firstCapEntries :
    (haarMoment 4 : Int) - haarMoment 2 = haarMoment 2 ∧
    5 * (haarMoment 2 : Int) - haarMoment 4 - 4 * haarMoment 0 = -1 ∧
    4 * (haarMoment 0 : Int) - haarMoment 2 = 3 := by decide
#print axioms firstCapEntries

/-- Positive Gram examples used to distinguish the two channel hypotheses. -/
theorem interference :
    (1 + 1 : Int) > 0 ∧ (1 - 1 : Int) = 0 ∧
    (3 - 2 - 2 + 3 : Int) < 3 ∧ (3 - 2 - 2 + 3 : Int) = 2 := by decide
#print axioms interference

end R2229

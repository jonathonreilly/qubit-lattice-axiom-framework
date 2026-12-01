import Init

/- Row 2031. Finite steps of library/gap-obscheck-strong-astra62.md.
   Replay with Lean 4.36.0. Each proof reduces in the kernel. -/
namespace StrongChecks
set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 100000

theorem twoWeightPurity : (9/10 : Rat)^2 + (1/10 : Rat)^2 = 41/50 := by decide +kernel
theorem purityAboveSeed : (457/625 : Rat) < 41/50 := by decide +kernel

theorem chordFloor : 1 - (6 * (11/25 : Rat))^2 / 24 = 887/1250 := by decide +kernel
theorem chordReduction : 1 - (887/1250 : Rat) = 363/1250 := by decide +kernel

def covering (n : Nat) := 3*2*n^2 + 3*(n+1)*n
def charged (n : Nat) := 3*2*(2*n^2 + 4*n) + 3*(n+1)*(4*n + 2)
theorem coveringAtEight : covering 8 = 600 := by decide +kernel
theorem chargedAtEight : charged 8 = 1878 := by decide +kernel
theorem blockRatio : (3/10 : Rat) * (charged 8 : Rat) / (covering 8 : Rat) = 939/1000 := by
  decide +kernel
theorem blockBelowOne : (939/1000 : Rat) < 1 := by decide +kernel

theorem denseDimension : 10^65 < (2 : Nat)^(2*(3*6^2 : Nat) + 1) := by decide +kernel

/- The head is 32 times the integral of P_n(t)^3 on [0,1]. First pack the
   absolute coefficients of n! P_n, least significant digit first. -/
def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

def radix : Nat := 2^2048

def nextNumerator (j a : Nat) := a * 16 * (2*j + 1)

def magnitudes (j a : Nat) : Nat → List Nat
  | 0 => [a]
  | k+1 => a :: magnitudes (j+1) (nextNumerator j a / (j+1)^2) k

def exactSteps (j a : Nat) : Nat → Bool
  | 0 => true
  | k+1 =>
    let num := nextNumerator j a
    let den := (j+1)^2
    num % den == 0 && exactSteps (j+1) (num / den) k

def coeffs (n : Nat) := magnitudes 0 (fact n) n
def digitsFit (n : Nat) : Bool := decide (((coeffs n).foldl (· + ·) 0)^3 < radix)

theorem exactSteps109 : exactSteps 0 (fact 109) 109 = true := by decide +kernel
theorem exactSteps110 : exactSteps 0 (fact 110) 110 = true := by decide +kernel
theorem digitsFit109 : digitsFit 109 = true := by decide +kernel
theorem digitsFit110 : digitsFit 110 = true := by decide +kernel

def packedCube (n : Nat) : Nat :=
  ((coeffs n).foldr (fun a rest => a + radix * rest) 0)^3

-- Digit j gains sign (-1)^j when the polynomial argument changes sign.
-- Dividing common = (3*n+1)! by j+1 integrates its monomial exactly.
def integrateDigits (common : Nat) : Nat → Nat → Nat → Int → Int
  | 0, _, _, acc => acc
  | k+1, j, packed, acc =>
    let term := Int.ofNat ((packed % radix) * (common / (j+1)))
    let acc' := if j % 2 == 0 then acc + term else acc - term
    integrateDigits common k (j+1) (packed >>> 2048) acc'

def headNum (n : Nat) : Int :=
  32 * integrateDigits (fact (3*n+1)) (3*n+1) 0 (packedCube n) 0
def headDen (n : Nat) : Int := Int.ofNat (fact (3*n+1) * (fact n)^3)

-- Margin numerators below have the common decimal denominator 10^15.
theorem headLower : 946920913968531 * headDen 109 < 10^15 * headNum 109 := by decide +kernel
theorem headUpper : 10^15 * headNum 110 < 946920913968532 * headDen 110 := by decide +kernel

/- Finite tail comparisons. Machin's identity and the alternating-series
   bounds themselves are inputs from the written argument. -/
def atanSum (q terms : Nat) : Rat :=
  (List.range terms).foldl (fun acc j =>
    let den := (2*j+1) * q^(2*j+1)
    let term := (1 : Rat) / (den : Rat)
    if j % 2 == 0 then acc + term else acc - term) 0

theorem machinLower : (314159/100000 : Rat) < 16 * atanSum 5 12 - 4 * atanSum 239 5 := by
  decide +kernel
theorem machinUpper : 16 * atanSum 5 13 - 4 * atanSum 239 4 < (314160/100000 : Rat) := by
  decide +kernel
theorem expBound : 5000000 * (3 : Nat)^16 < 8^16 := by decide +kernel

def cLo : Rat := 157495/10000
def cHi : Rat := 157498/10000
theorem tailDenLower : cLo^2 < (2*(314159/100000 : Rat))^3 := by decide +kernel
theorem tailDenUpper : (2*(314160/100000 : Rat))^3 < cHi^2 := by decide +kernel

-- The j-th entry is 512 p_j. Sum the integrated cubic monomials at s=16.
def tailSeries (coeff : List Nat) : Rat := Id.run do
  let mut total : Rat := 0
  for (a, i) in coeff.zipIdx do
    for (b, j) in coeff.zipIdx do
      for (c, k) in coeff.zipIdx do
        let d := i+j+k
        let den := 512^3 * (2*d+1) * 16^d
        total := total + ((a*b*c : Nat) : Rat) / (den : Rat)
  return total

def tailLo : Rat := tailSeries [512,64,36] / cHi - 3/(1280*5000000)
def tailHi : Rat := tailSeries [512,64,36,75] / cLo + 1/(4*5000000)
theorem tailLower : (64001818872462/10^15 : Rat) < tailLo := by decide +kernel
theorem tailUpper : tailHi < (64004073855972/10^15 : Rat) := by decide +kernel

-- Combine the two bounds with a common denominator. The analytic proof
-- supplies the inequalities from the integral to the head and tail.
theorem enclosureLower :
    (1010922732840 : Nat)*1000 < 946920913968531 + 64001818872462 := by decide +kernel
theorem enclosureUpper :
    (946920913968532 : Nat) + 64004073855972 < 1010924987825*1000 := by decide +kernel
theorem thresholdLower : (101092/100000 : Rat) < 1010922732840/10^12 := by decide +kernel
theorem thresholdUpper : (1010924987825/10^12 : Rat) < 101093/100000 := by decide +kernel
theorem slabBenchmark : (101093/100000 : Rat) < 1011/1000 := by decide +kernel

#print axioms twoWeightPurity
#print axioms purityAboveSeed
#print axioms chordFloor
#print axioms chordReduction
#print axioms coveringAtEight
#print axioms chargedAtEight
#print axioms blockRatio
#print axioms blockBelowOne
#print axioms denseDimension
#print axioms exactSteps109
#print axioms exactSteps110
#print axioms digitsFit109
#print axioms digitsFit110
#print axioms headLower
#print axioms headUpper
#print axioms machinLower
#print axioms machinUpper
#print axioms expBound
#print axioms tailDenLower
#print axioms tailDenUpper
#print axioms tailLower
#print axioms tailUpper
#print axioms enclosureLower
#print axioms enclosureUpper
#print axioms thresholdLower
#print axioms thresholdUpper
#print axioms slabBenchmark
end StrongChecks

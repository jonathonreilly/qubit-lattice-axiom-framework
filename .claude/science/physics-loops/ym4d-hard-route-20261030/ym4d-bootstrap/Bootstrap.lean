import Init

set_option autoImplicit false

namespace Bootstrap

-- Closed arithmetic for the hand proofs in the report.
-- The Haar recurrence here is for even powers of one quaternion coordinate.
private def haarNumerator : Nat → Nat
  | 0 => 1
  | k + 1 => (2 * k + 1) * haarNumerator k

private def haarDenominator : Nat → Nat
  | 0 => 1
  | k + 1 => (2 * k + 4) * haarDenominator k

theorem haarBenchmarks :
    4 * haarNumerator 1 = haarDenominator 1 ∧
    8 * haarNumerator 2 = haarDenominator 2 ∧
    512 * haarNumerator 5 = 21 * haarDenominator 5 := by decide

private def coeff : List Int → Nat → Int
  | [], _ => 0
  | a :: _, 0 => a
  | _ :: rest, k + 1 => coeff rest k

private def productCoeff (p q : List Int) (k : Nat) : Int :=
  (List.range (k + 1)).foldl
    (fun (acc : Int) (j : Nat) => acc + coeff p j * coeff q (k - j)) 0

-- The four polynomial lists have a common positive denominator 192.
private def partition : List Int := [192, 0, 24, 0, 1]
private def derivative : List Int := [0, 48, 0, 4, 0]
private def plaquette : List Int := [0, 48, 0, -2, 0]
private def rectangle : List Int := [0, 0, 12, 0, -1]

theorem partitionCoefficients :
    24 * 2 * haarDenominator 1 = 192 * haarNumerator 1 ∧
    1 * 24 * haarDenominator 2 = 192 * haarNumerator 2 ∧
    48 * haarDenominator 1 = 192 * haarNumerator 1 ∧
    4 * 6 * haarDenominator 2 = 192 * haarNumerator 2 := by decide

theorem diskSeries :
    (List.range 5).map (productCoeff partition plaquette) =
        derivative.map (fun (v : Int) => 192 * v) ∧
    (List.range 5).map (productCoeff plaquette plaquette) =
        rectangle.map (fun (v : Int) => 192 * v) := by decide

-- Clearing the one-passage equation at a = 1/2 gives 64 b^4 + 5 b = 53.
-- Both endpoints below use denominator 100.
theorem rootBracket :
    64 * 93^4 + 5 * 93 * 100^3 < 53 * 100^4 ∧
    53 * 100^4 < 64 * 94^4 + 5 * 94 * 100^3 ∧
    4 * (64 : Nat) = 16 * 16 ∧ 64 + 5 = 53 + 16 := by decide

private def gramRows (left right : List Nat) : List (List Nat) :=
  (List.zip left right).map (fun (p : Nat × Nat) =>
    (List.zip left right).map (fun (q : Nat × Nat) => p.1 * q.1 + p.2 * q.2))

-- Two phase outer products for 1, the plaquette, and a two-time product.
theorem gramAndPlateau :
    gramRows [256, 0, 0] [256, 16, 1] =
        [[131072, 4096, 256], [4096, 256, 16], [256, 16, 1]] ∧
    256 * 1024 = (2 : Nat) * 131072 ∧ (32 : Nat)^2 = 1024 := by decide

end Bootstrap

#print axioms Bootstrap.haarBenchmarks
#print axioms Bootstrap.partitionCoefficients
#print axioms Bootstrap.diskSeries
#print axioms Bootstrap.rootBracket
#print axioms Bootstrap.gramAndPlateau

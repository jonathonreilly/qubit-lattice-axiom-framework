import Init

/- Finite certificates for FINISH row 2211. The note contains the uniform
   analytic proofs. Character multiplicities here are checked against the
   Fourier coefficients of the quaternion class-angle Haar integral. -/

set_option autoImplicit false
set_option maxRecDepth 32000
set_option maxHeartbeats 4000000

namespace TwoBox2211

def inside (k x y : Nat) : Bool :=
  1 ≤ x && x ≤ k && 1 ≤ y && y ≤ k

def mixedSquare (k x y : Nat) : Bool :=
  let a := inside k x y
  let b := inside k (x + 1) y
  let c := inside k x (y + 1)
  let d := inside k (x + 1) (y + 1)
  let edges := [a && b, a && c, b && d, c && d]
  edges.any id && !(edges.all id)

def mixedCount (k : Nat) : Nat :=
  let starts := List.range (k + 1)
  let perSection := (starts.map fun x => starts.countP (mixedSquare k x)).sum
  6 * k ^ 2 * perSection

theorem surface_enumeration :
    (List.range 9).all (fun i =>
      let k := i + 1
      mixedCount k == 24 * (k - 1) * k ^ 2) = true := by decide
#print axioms surface_enumeration

def reservedRows (w : Nat) : List (Nat × Nat) :=
  (List.range (w / 2)).flatMap fun i =>
    (List.range w).map fun j => (2 * i, 2 * j)

def packingCheck (w : Nat) : Bool :=
  let rows := reservedRows w
  rows.length * (2 * w) == w ^ 3 &&
  rows.all fun a => rows.all fun b =>
    (a == b || a.1 + 1 < b.1 || b.1 + 1 < a.1 ||
     a.2 + 1 < b.2 || b.2 + 1 < a.2) && a.1 != b.1 + w

theorem collar_packing :
    [2, 4, 6, 8].all packingCheck = true := by decide
#print axioms collar_packing

theorem incidence :
    4 * 3 / 2 = 6 ∧ 4 * 6 / 4 = 6 ∧
    2 * 4 * 3 = 6 * 2 * 2 ∧ 4 + 2 = 2 * 3 ∧
    6 / 2 = 3 ∧ 2 ^ 3 = 8 := by decide
#print axioms incidence

def tensorMult : Nat → Nat → Nat
  | 0, n => if n = 0 then 1 else 0
  | k + 1, 0 => tensorMult k 1
  | k + 1, n + 1 => tensorMult k n + tensorMult k (n + 2)

def fact : Nat → Nat
  | 0 => 1
  | k + 1 => (k + 1) * fact k

def binom (k j : Nat) : Nat :=
  if j ≤ k then fact k / (fact j * fact (k - j)) else 0

def quaternionMult (k n : Nat) : Nat :=
  if n ≤ k && (k - n) % 2 == 0 then
    let a := (k - n) / 2
    binom k a - (if a = 0 then 0 else binom k (a - 1))
  else 0

/-- Haar moments of twice the scalar coordinate of a unit quaternion. -/
def haarMoment (degree : Nat) : Nat :=
  if degree % 2 == 0 then binom degree (degree / 2) / (degree / 2 + 1) else 0

/-- Positive or negative terms of the exact radial Chebyshev integral. -/
def radialTerms (k n parity : Nat) : Nat :=
  ((List.range (n / 2 + 1)).map fun a =>
    if a % 2 == parity then binom (n - a) a * haarMoment (k + n - 2 * a)
    else 0).sum

theorem character_quaternion :
    (List.range 11).all (fun k =>
      (List.range 13).all (fun n => tensorMult k n == quaternionMult k n)) = true := by
  decide
#print axioms character_quaternion

theorem radial_haar_check :
    (List.range 11).all (fun k =>
      (List.range 13).all (fun n =>
        tensorMult k n + radialTerms k n 1 == radialTerms k n 0)) = true := by decide
#print axioms radial_haar_check

theorem harmonic_dimensions :
    (List.range 25).all (fun n =>
      binom (n + 3) 3 - binom (n + 1) 3 == (n + 1) ^ 2 &&
      6 * ((List.range (n + 1)).map (fun k => (k + 1) ^ 2)).sum ==
        (n + 1) * (n + 2) * (2 * n + 3)) = true := by
  decide
#print axioms harmonic_dimensions

def stirling : Nat → Nat → Nat
  | 0, k => if k = 0 then 1 else 0
  | _ + 1, 0 => 0
  | n + 1, k + 1 => (k + 1) * stirling n (k + 1) + stirling n k

def momentChanges (order : Nat) : Nat :=
  ((List.range (order + 1)).map (fun k => stirling order k * fact k)).sum

theorem cumulant_counts :
    momentChanges 2 = 3 ∧ momentChanges 3 = 13 ∧ momentChanges 4 = 75 ∧
    1 + 3 * 2 + 2 * 3 = 13 ∧ 1 + 7 * 2 + 6 * 6 + 24 = 75 := by decide
#print axioms cumulant_counts

theorem tail_constants :
    2 * (2 + 1) * 2 + 2 * 4 + 2 = 22 ∧ 2 * ((2 + 1) * 2 ^ 2 - 1) = 22 ∧
    22 < 27 ∧ 4 * 3 + 2 * 3 = 18 ∧ 2 * 9 = 18 ∧
    4 + 3 + 9 + 2 = 18 ∧
    8 * 22 * 8 = 11 * 128 ∧ 2 * 6 * 11 * 2 = 33 * 8 ∧
    26 * 6 * 24 ^ 2 * 11 = 123552 * 8 ∧ 6 * 2 * 3 = 36 := by decide
#print axioms tail_constants

theorem spectral_costs :
    6 * 3 = 18 ∧ 2 * 18 = 36 ∧ 2 * 3 = 6 ∧
    18 * 81 = 1458 ∧ 18 * 1600 = 28800 ∧
    6 * 81 = 486 ∧ 6 * 1600 = 9600 ∧
    6 * 256 ^ 3 ≤ (2 ^ 36) ^ 6 ∧ 6 * 256 ^ 4 ≤ (2 ^ 36) ^ 5 ∧
    2 * 6 = 12 ∧ 12 * 81 = 972 ∧ 12 * 1600 = 19200 := by decide
#print axioms spectral_costs

theorem budgets_256 :
    27 * (256 - 1) = 81 * 85 ∧ 25 * 256 ^ 4 = 1600 * 67108864 ∧
    32 * 81 * 36 * 256 ^ 4 * (1 + 256 ^ 3) ≤ (256 - 1) * (2 ^ 36) ^ 2 ∧
    32 * 81 * 33 * 256 ^ 4 ≤ 2 * (256 - 1) * (2 ^ 36) ^ 10 ∧
    1600 * (256 - 1) < 81 * 256 ^ 4 := by decide
#print axioms budgets_256

end TwoBox2211

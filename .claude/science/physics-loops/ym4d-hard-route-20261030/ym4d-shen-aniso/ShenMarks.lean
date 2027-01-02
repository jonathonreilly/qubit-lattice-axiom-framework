import Init

set_option autoImplicit false
set_option maxRecDepth 4096
set_option maxHeartbeats 4000000

namespace ShenMarks

-- Lean 4.36.0. The four theorems check finite natural-number comparisons.
-- They bound the two scalar series in the three box tests and locate the
-- roots of equations (1) and (4) between specified adjacent billionths.
-- The final theorem checks the cleared constants in the hand enclosures.
-- The integral identities, tail estimates and the chain count are in the note.

private def scale : Nat := 10 ^ 60

private structure Bounds where
  low : Nat
  high : Nat

private def ceilDiv (n d : Nat) : Nat := (n + d - 1) / d

private def plus (x y : Bounds) : Bounds :=
  ⟨x.low + y.low, x.high + y.high⟩

private def times (x y : Bounds) : Bounds :=
  ⟨x.low * y.low / scale, ceilDiv (x.high * y.high) scale⟩

private def reciprocal (x : Bounds) : Bounds :=
  ⟨scale ^ 2 / x.high, ceilDiv (scale ^ 2) x.low⟩

private def complement (x : Bounds) : Bounds :=
  ⟨scale - x.high, scale - x.low⟩

-- At depth 36 the normalized positive tail lies between one and two.
-- ratio k gives the numerator and denominator for term k over term k - 1.
private def horner (ratio : Nat → Nat × Nat) : Nat → Bounds → Bounds
  | 0, acc => acc
  | k + 1, acc =>
    let r := ratio (k + 1)
    horner ratio k ⟨scale + r.1 * acc.low / r.2,
      scale + ceilDiv (r.1 * acc.high) r.2⟩

private def exponential (a b : Nat) : Bounds :=
  horner (fun (k : Nat) => (a, b * k)) 36 ⟨scale, 2 * scale⟩

private def haar (a b : Nat) : Bounds :=
  horner (fun (k : Nat) => (a ^ 2, 4 * b ^ 2 * k * (k + 1))) 36 ⟨scale, 2 * scale⟩

private def oneSquare (a b : Nat) : Bounds :=
  let f := haar a b
  complement (reciprocal (times (exponential (2 * a) b) (times f f)))

private def unitCell (a b : Nat) : Bounds :=
  let r := times (haar (2 * a) b) (reciprocal (haar (3 * a) b))
  let bound := complement (times (reciprocal (exponential (2 * a) b)) (times r r))
  ⟨(oneSquare a b).low, bound.high⟩

private def containsBounds (lo hi den : Nat) (x : Bounds) : Bool :=
  decide (lo * scale ≤ den * x.low ∧ den * x.high ≤ hi * scale)

theorem threeBoxTests :
    (containsBounds 402860 402861 1000000 (oneSquare 1 4) &&
     containsBounds 568232 568233 1000000 (oneSquare 2 5) &&
     containsBounds 654297 654298 1000000 (oneSquare 1 2) &&
     containsBounds 402860 438328 1000000 (unitCell 1 4) &&
     containsBounds 568232 629123 1000000 (unitCell 2 5) &&
     containsBounds 654297 725653 1000000 (unitCell 1 2)) = true := by decide +kernel

private def binomial : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, j + 1 => binomial n j + binomial n (j + 1)

-- Keep the two signs apart to compare without cancellation or truncation.
private def momentSums (a b : Nat) : Nat → Bounds × Bounds
  | 0 => (⟨0, 0⟩, ⟨0, 0⟩)
  | j + 1 =>
    let previous := momentSums a b j
    let f := haar (((6 - j) + (j - 6)) * a) b
    let term := times (times f f) (reciprocal (exponential (2 * j * a) b))
    let c := binomial 8 j
    let weighted : Bounds := ⟨c * term.low, c * term.high⟩
    if j % 2 == 0 then (plus previous.1 weighted, previous.2)
    else (previous.1, plus previous.2 weighted)

private def uniformRoot (a k : Nat) : Bool :=
  let b := 10 ^ 9
  let left := momentSums a b 9
  let right := momentSums (a + 1) b 9
  let fl := haar (6 * a) b
  let fr := haar (6 * (a + 1)) b
  decide (k ^ 8 * left.1.high < k ^ 8 * left.2.low + (times fl fl).low ∧
    k ^ 8 * right.2.high + (times fr fr).high < k ^ 8 * right.1.low)

theorem uniformEndpoints :
    (uniformRoot 124612 3108 && uniformRoot 249248 1554) = true := by decide +kernel

private def squareRoot (a k : Nat) : Bool :=
  let b := 10 ^ 9
  decide (k * (oneSquare a b).high < scale ∧ scale < k * (oneSquare (a + 1) b).low)

theorem squareEndpoints :
    (squareRoot 160897 3108 && squareRoot 321840 1554 &&
     squareRoot 90145181 6 && squareRoot 197843767 3) = true := by decide +kernel

theorem handConstants :
    288 * 9 ^ 2 = 1458 * (4 : Nat) ^ 2 ∧ 1458 + 96 = (1554 : Nat) ∧
    64 * 2 ^ 8 + 32 * 28 * 2 ^ 6 + 40 * 70 * 2 ^ 4 + 70 * 28 * 2 ^ 2 + 147 = (126515 : Nat) ∧
    64 * 51 ^ 8 < 126515 * (20 : Nat) ^ 8 ∧ 126515 * 5 ^ 8 < 64 * (13 : Nat) ^ 8 ∧
    2 * 13 * 3108 < 5 * (2 * 8100 - 3 : Nat) ∧ 20 * (7900 + 4) < 51 * (3108 : Nat) ∧
    2 * 13 * 1554 < 5 * (2 * 4100 - 3 : Nat) ∧ 20 * (3900 + 4) < 51 * (1554 : Nat)
    := by decide +kernel

#print axioms threeBoxTests
#print axioms uniformEndpoints
#print axioms squareEndpoints
#print axioms handConstants

end ShenMarks

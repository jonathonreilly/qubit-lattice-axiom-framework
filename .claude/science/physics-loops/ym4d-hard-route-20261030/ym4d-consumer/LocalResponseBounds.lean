import Init

set_option autoImplicit false

namespace LocalResponseBounds

-- Lean 4.36.0. These theorems request ordinary kernel reduction.
-- They check two Haar moment products, the rational values of two
-- alternating partial sums, and the six rational endpoints and three
-- comparisons in the falsifier table. The covariance limit, pole
-- location, alternating remainder and torus argument have written proofs.

private def fac (n : Nat) : Nat :=
  Nat.rec 1 (fun (k product : Nat) => (k + 1) * product) n

theorem haarMoments :
    4 * fac 2 = 4 ^ 1 * fac 1 * fac 2 ∧
    512 * fac 10 = 21 * (4 ^ 5 * fac 5 * fac 6) := by decide

-- A single denominator for all terms through degree n at u = p/q.
private def scale (q n : Nat) : Nat :=
  q ^ n * fac n * fac (n + 1)

private def scaledTerm (p q n k : Nat) : Nat :=
  p ^ k * q ^ (n - k) * (fac n / fac k) * (fac (n + 1) / fac (k + 1))

-- The components sum the even and odd terms, respectively.
private def sums (p q n : Nat) : Nat × Nat :=
  Nat.rec ((0, 0) : Nat × Nat)
    (fun (k : Nat) (s : Nat × Nat) =>
      let term := scaledTerm p q n k
      if k % 2 = 0 then (s.1 + term, s.2) else (s.1, s.2 + term))
    (n + 1)

theorem positiveFifth :
    (sums 7 2 5).2 < (sums 7 2 5).1 ∧
    2764800 * (sums 7 2 5).1 =
      52853 * scale 2 5 + 2764800 * (sums 7 2 5).2 := by decide

theorem negativeFourth :
    (sums 15 4 4).1 < (sums 15 4 4).2 ∧
    16384 * (sums 15 4 4).2 =
      11 * scale 4 4 + 16384 * (sums 15 4 4).1 := by decide

private def rateNum (p : Nat) : Nat := 30 * p ^ 2

private def rateDen (p q a : Nat) : Nat := 6 * p ^ 2 + a * q ^ 2

theorem sevenTenths :
    rateNum 7 * 299 = 245 * rateDen 7 10 15 ∧
    rateNum 7 * 121 = 105 * rateDen 7 10 14 ∧ (105 : Nat) < 121 := by decide

theorem fourFifths :
    rateNum 4 * 157 = 160 * rateDen 4 5 15 ∧
    rateNum 4 * 223 = 240 * rateDen 4 5 14 ∧ (157 : Nat) < 160 := by decide

theorem nineTenths :
    rateNum 9 * 331 = 405 * rateDen 9 10 15 ∧
    rateNum 9 * 943 = 1215 * rateDen 9 10 14 ∧ (331 : Nat) < 405 := by decide

#print axioms haarMoments
#print axioms positiveFifth
#print axioms negativeFourth
#print axioms sevenTenths
#print axioms fourFifths
#print axioms nineTenths

end LocalResponseBounds

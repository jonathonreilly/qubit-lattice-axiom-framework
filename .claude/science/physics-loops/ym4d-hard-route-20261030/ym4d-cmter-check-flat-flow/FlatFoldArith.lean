/- Row 2338. Exact arithmetic used in the hand proofs of the identity-field subtraction.
   Core Lean only; no Mathlib, no native_decide, no sorry. -/
namespace FlatFold

/-- Volume ratio of the two tori: (2n)^4 = 16 n^4 (used for the fold coefficient 16). -/
theorem volume_ratio (n : Nat) : (2 * n) ^ 4 = 16 * n ^ 4 := by
  rw [Nat.mul_pow]

/-- The fold coefficient: 16 times the activity-difference factor 2. -/
theorem fold_coefficient : 16 * 2 = 32 := by decide

/-- Side inequality n * m >= n + m - 1 for n, m >= 1, written as (a+1)+(b+1) <= (a+1)(b+1)+1. -/
theorem side_shift (a b : Nat) : (a + 1) + (b + 1) ≤ (a + 1) * (b + 1) + 1 := by
  rw [Nat.succ_mul, Nat.mul_succ]
  generalize a * b = c
  omega

/-- Budget split, denominators cleared at 1000: 1 + 9 = 10 and 10/1000 = 1/100. -/
theorem budget_split : 1 + 9 = 10 ∧ 10 * 100 = 1000 := by decide

/-- 5! and 6! used in exp(u) >= u^5/5!, u^6/6!. -/
theorem factorials : 1 * 2 * 3 * 4 * 5 = 120 ∧ 1 * 2 * 3 * 4 * 5 * 6 = 720 := by decide

/-- Alignment with a dyadic side: an odd modulus divides 2^s * r iff it divides r. -/
theorem odd_dvd_two_pow_mul (d s r : Nat) (hd : d % 2 = 1) :
    d ∣ 2 ^ s * r ↔ d ∣ r := by
  constructor
  · intro h
    have h2 : Nat.Coprime d 2 := by
      unfold Nat.Coprime
      rw [Nat.gcd_comm, Nat.gcd_rec, hd]
      decide
    have hc : Nat.Coprime d (2 ^ s) := Nat.Coprime.pow_right s h2
    exact hc.dvd_of_dvd_mul_left h
  · intro h
    exact Nat.dvd_trans h (Nat.dvd_mul_left r (2 ^ s))

/-- Constants in the explicit bound C_* <= 30720 e^a / a^6 and |A| <= 3686400 e^a / (a^11 n):
    720 * (4/3) = 960, 32 * 960 = 30720, 30720 * 120 = 3686400 (denominators cleared). -/
theorem explicit_constants : 720 * 4 = 960 * 3 ∧ 32 * 960 = 30720 ∧ 30720 * 120 = 3686400 := by decide

end FlatFold

#print axioms FlatFold.volume_ratio
#print axioms FlatFold.fold_coefficient
#print axioms FlatFold.side_shift
#print axioms FlatFold.budget_split
#print axioms FlatFold.factorials
#print axioms FlatFold.odd_dvd_two_pow_mul
#print axioms FlatFold.explicit_constants

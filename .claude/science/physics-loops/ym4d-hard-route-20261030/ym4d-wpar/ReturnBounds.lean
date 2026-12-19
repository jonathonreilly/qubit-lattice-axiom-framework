import Std

set_option autoImplicit false

namespace WPar2189

-- Exact arithmetic in the order in which the bounds occur in the note.
-- No infinite-volume, integration, differentiability, or group-theoretic
-- statement is assumed by this file.

theorem seamMargin : (1/4 - 3/128 - 1/8 : Rat) * 256 = 26 := by decide +kernel
#print axioms seamMargin

theorem bareMomentPrice : (2 * 4 * (9/16) * 8 : Rat) = 36 := by decide +kernel
#print axioms bareMomentPrice

theorem lastPinFloor :
    (7/2 : Rat) ≤ (63/64) * 4 * (1 - 3/64) := by decide +kernel
#print axioms lastPinFloor

theorem firstFitFails : (36 : Rat) * 4 < 12 * (7/2) ^ 2 := by decide +kernel
#print axioms firstFitFails

theorem transverseVariance :
    (15/32 : Rat) ≤ (9/16) * (127/128) * (1 - (3/8) ^ 2) := by decide +kernel
#print axioms transverseVariance

theorem axialMean : (1/32 : Rat) < (127/128) * (3/8) - 1/3 := by decide +kernel
#print axioms axialMean

theorem axialVariance :
    (15/32 : Rat) / 4096 < (9/16) * (1/32) ^ 2 := by decide +kernel
#print axioms axialVariance

theorem previousPinFloor :
    (11/6 : Rat) ≤ 4 * (15/32) * (1 - 12 * (15/32) / 4096) := by decide +kernel
#print axioms previousPinFloor

theorem secondFitFails : (36 : Rat) < 12 * (11/6) ^ 2 * (19/20) ^ 2 := by decide +kernel
#print axioms secondFitFails

def squaredCurrentNorm (straight detour : Rat) : Rat :=
  3 * straight ^ 2 + 18 * detour ^ 2

theorem oldCurrentNorm : squaredCurrentNorm (3/4) (1/24) = 55/32 := by decide +kernel
#print axioms oldCurrentNorm

theorem newCurrentNorm : squaredCurrentNorm (13/25) (2/25) = 579/625 := by decide +kernel
#print axioms newCurrentNorm

theorem polarLowerBound : (13/25 - 6*(2/25) : Rat) = 1/25 := by decide +kernel
#print axioms polarLowerBound

theorem principalAliasDefect : (2 * (2/25) + 2/3 : Rat) / 9 < 1 := by decide +kernel
#print axioms principalAliasDefect

-- If the regular part starts below one, its scalar upper recurrence is
-- u_(n+1) = 1 + c + c*u_n. Store its numerator over 625^n.
def regularPrice : Nat → Nat
  | 0 => 1
  | n + 1 => 1204 * 625 ^ n + 579 * regularPrice n

theorem regularCap (n : Nat) : regularPrice n ≤ 27 * 625 ^ n := by
  induction n with
  | zero => decide
  | succ n ih =>
    calc
      regularPrice (n+1) = 1204 * 625 ^ n + 579 * regularPrice n := rfl
      _ ≤ 1204 * 625 ^ n + 579 * (27 * 625 ^ n) :=
        Nat.add_le_add_left (Nat.mul_le_mul_left 579 ih) _
      _ = (1204 + 579 * 27) * 625 ^ n := by rw [Nat.add_mul, Nat.mul_assoc]
      _ ≤ (27 * 625) * 625 ^ n := Nat.mul_le_mul_right _ (by decide)
      _ = 27 * 625 ^ (n+1) := by rw [Nat.pow_succ]; ac_rfl
#print axioms regularCap

theorem goodFieldCost :
    (579/625 : Rat) < (97/100)^2 ∧
    (97/100 : Rat) + 14 * 3 / 8192 < 49/50 := by decide +kernel
#print axioms goodFieldCost

theorem smallStapleCost : 4 * 3^6 ≤ (12 : Nat) * 256 := by decide +kernel
#print axioms smallStapleCost

theorem bareTailCost :
    200 * 72 * 2^26 ≤ (2 : Nat)^40 ∧
    26^2 * 6480 * 2^40 < (2 : Nat)^64 ∧
    100 * 2^32 < (2 : Nat)^200 := by decide +kernel
#print axioms bareTailCost

theorem primitiveChordCount :
    4 + 9 + 4 * 6 * 3 = 85 ∧ (13 + 144 * (2/25) : Rat) < 25 := by decide +kernel
#print axioms primitiveChordCount

theorem horizonConstants :
    625 < (2 : Nat)^10 ∧ 64^2 ≤ (2 : Nat)^20 ∧ 20 * 2^36 ≤ (2 : Nat)^41 := by decide
#print axioms horizonConstants

theorem horizonTail :
    26^2 * 270 < (2 : Nat)^18 ∧
    1024 * 144 * 2^26 < (2 : Nat)^50 ∧ 409 < (1024 : Nat) := by decide
#print axioms horizonTail

-- The exponents are compared before exponentiation. The double exponential
-- is never constructed.
theorem namedHorizon (k b : Nat) (hk : k = 2^36) (hb : b = 2^41) :
    (2 : Nat)^(20*k) ≤ 2^b := by
  apply Nat.pow_le_pow_right (by decide)
  simpa only [hk, hb] using horizonConstants.2.2
#print axioms namedHorizon

theorem cutAndCircle :
    112 * 27 < (117 : Nat) * 26 ∧
    26^2 * 720 < (2 : Nat)^20 ∧ 410 < (1024 : Nat) := by decide
#print axioms cutAndCircle

theorem pinnedTreeIncidence :
    (12 : Rat) * (2/25) < 1 ∧
    3 * (36^2 + 1) * 8 * 81 < (2 : Nat)^22 ∧ 3 * 27 < (2 : Nat)^22 := by decide +kernel
#print axioms pinnedTreeIncidence

theorem pinnedIntegralCost :
    486 * 8 + 4 * 50 < (256 : Nat) * 16 ∧
    256 + 244 * 47 < (2 : Nat)^14 ∧ 2 * (1 + 11) + 3 * 23 ≤ (2 : Nat) * 47 := by decide
#print axioms pinnedIntegralCost

end WPar2189

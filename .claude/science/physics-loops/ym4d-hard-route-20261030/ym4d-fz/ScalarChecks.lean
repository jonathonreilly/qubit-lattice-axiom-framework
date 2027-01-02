import Init

-- Cross-multiplied arithmetic for the written lens and finite-volume proofs.
-- These statements contain no Haar integrations, analytic functions or zero counts.
namespace FisherTorus

theorem diskPrice :
    63 * 245 * 59 * 1000 < 172 * 400 * 237 * 56 := by decide

theorem slabNumeratorRange :
    8 * 353 ^ 2 < 4 * 500 ^ 2 := by decide

theorem slabDenominator :
    353 ^ 2 - 10 ^ 2 > 249 * 500 ∧
    249 ^ 2 * 25 > 6 * 500 ^ 2 ∧
    4999 * 2127 * 1000 > 1063 * 5000 * 2000 := by decide

theorem slabPrice :
    17307 * 401814 = 69541 * 100000 + 94898 := by decide

theorem largeCubeThreshold :
    13 ^ 4 * 11 ^ 8 * 7 < 8192 * 10 ^ 4 * 4 ^ 8 * 8 ∧
    95 * 8192 + 1 < 786432 ∧ 786432 < 2 ^ 20 ∧
    8 ^ 5 > 2 ^ 7 * 3 ^ 5 ∧ 13 ^ 5 > 1500 * 3 ^ 5 := by decide

-- Clear the positive denominator 46080 * P * 5^6 in the mapped coefficient.
abbrev stripIdentity (faces planes numerator denominator : Nat) : Prop :=
  denominator * (23 * 128 * faces * 24 ^ 2 * 5 ^ 4 +
    80 * 3 * planes * 24 ^ 4 * 5 ^ 2 + 5 * 7 * faces * 24 ^ 6) =
  denominator * (80 * 2 * faces * 24 ^ 4 * 5 ^ 2 +
    5 * 6 * planes * 24 ^ 6 + 7680 * faces * 24 * 5 ^ 5) +
  numerator * 46080 * faces * 5 ^ 6

theorem stripCoefficients :
    stripIdentity 96 24 106548 15625 ∧
    stripIdentity 192 24 4668 625 ∧
    stripIdentity 384 16 123468 15625 := by decide

theorem stripContradiction :
    497 * 106548 * 25 > 168 * 500 * 15625 ∧
    4668 * 15625 > 106548 * 625 ∧ 123468 > 106548 := by decide

-- Split the positive and negative terms of the fifth alternating partial sum.
theorem besselHeight :
    78125 * (86400 * 5 ^ 5 + 7200 * 18 ^ 2 * 5 ^ 3 + 30 * 18 ^ 4 * 5) =
    78125 * (43200 * 18 * 5 ^ 4 + 600 * 18 ^ 3 * 5 ^ 2 + 18 ^ 5) +
    572 * 86400 * 5 ^ 5 := by decide

theorem haarCap :
    8 * (192 * 15625 + 12 * 192 * 625 + 6897 * 2 * 25 + 54947) <
    13 * 192 * 15625 ∧ 512 * 81 < 6 * 56 * 125 := by decide

theorem spinTail :
    3 * 11 * 64 < 2 * 5 * 256 ∧
    4 * 384 * 257 < 2 ^ 19 ∧ 383 * 11 < 843 * 5 ∧
    19 + 1265 + 250 < 6 * 256 := by decide

end FisherTorus

#print axioms FisherTorus.diskPrice
#print axioms FisherTorus.slabNumeratorRange
#print axioms FisherTorus.slabDenominator
#print axioms FisherTorus.slabPrice
#print axioms FisherTorus.largeCubeThreshold
#print axioms FisherTorus.stripCoefficients
#print axioms FisherTorus.stripContradiction
#print axioms FisherTorus.besselHeight
#print axioms FisherTorus.haarCap
#print axioms FisherTorus.spinTail

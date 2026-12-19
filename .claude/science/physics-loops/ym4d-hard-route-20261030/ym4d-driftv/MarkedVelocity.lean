import Init

/- Rational certificates for the bare four-step slab in row 2050.
   The measure identities, walk comparison and passage to the spectrum
   are written arguments in the accompanying note. -/
namespace MarkedVelocity

private def radius : Rat := 3 / 2

/-- Upper bound for the exponential. The ratio after its sixth term
    is at most (3/2)/7. The Haar normalizer is at least 1 + r²/8. -/
theorem oneSiteFlux :
    1 + radius + radius^2/2 + radius^3/6 + radius^4/24 +
        radius^5/120 + radius^6/720 / (1 - 3/14) < 9/2 ∧
    (9/2 : Rat) / (1 + radius^2/8) = 144/41 ∧
    (144/41 : Rat) < 4 := by decide +kernel

/-- Numerators for the left spins, seven spatial layers and right spins. -/
private def layer (t : Nat) : Nat :=
  [140187, 108625, 29106, 7799, 2090, 561, 154, 55, 33][t]!

private def denominator : Nat := 31255

/-- Each line is the integer form of a row of the comparison system. -/
theorem layerProfile :
    10 * layer 0 = 24 * denominator + 6 * layer 1 ∧
    4 * layer 1 = 4 * denominator + 2 * layer 0 + layer 2 ∧
    (∀ t : Fin 5, 4 * layer (t.val + 2) = layer (t.val + 1) + layer (t.val + 3)) ∧
    4 * layer 7 = layer 6 + 2 * layer 8 ∧
    10 * layer 8 = 6 * layer 7 ∧
    layer 4 * 329 = 22 * denominator := by decide +kernel

/-- The base case and the ratio for the induction on even periods. -/
theorem windingTail :
    (15/16 : Rat)^16 < 1/2 ∧
    (1 + 2/2048 : Rat)^3 * (15/16) < 1 ∧
    16 * 63 ≤ (2048 : Nat)/2 - 2 ∧
    (2048 : Rat)^3 * (1/2)^63 = 1/2^30 ∧
    (192 : Rat)/2^30 < 1/2 := by decide +kernel

/-- Comparison with the reference centre sector and the total marked cost. -/
theorem markedBudget :
    (4 * (1/4) / (1 - 15/16) : Rat) = 16 ∧
    (4 / (1 - 15/16) * 2^2 * 16 : Rat) = 4096 ∧
    3 * 4096 = (12288 : Nat) ∧
    (144/41 : Rat) * (22/329) + 12288/2^30 < 1/4 ∧
    (1 + 8 * (1/4) : Rat) = 3 ∧
    4 * (1/4 : Rat)^2 < 1 ∧
    4 * (3/16 : Rat) < 1 := by decide +kernel

/-- Row 1912 (17) at zero remainder, with distance weight 3/2. -/
theorem earlyPeriodInput :
    (3/2 : Rat) * (1/4) / 4 ≤ 11/100 ∧
    (83/85 : Rat) < 1 ∧
    (36/49 : Rat) ≥ 457/625 := by decide +kernel

/-- A common constant in row 1912 (19) and the endpoint for even u₀ ≥ 2048. -/
theorem earlyPeriodBudget :
    2 * 8 * 8^2 * (17/10 : Rat) ≤ 2048 ∧
    8 * (2048 : Rat) * (3/2) / ((1 - 83/85) * (1/3)) ≤ 2^22 ∧
    (2 : Rat) < (3/2)^2 ∧
    (2 : Rat)^55 * 2048^4 / 2^128 = 1/2^29 ∧
    (4 : Rat)/2048 < (1/2)/16 ∧
    (1 : Rat)/8 < 1/6 := by decide +kernel

#print axioms oneSiteFlux
#print axioms layerProfile
#print axioms windingTail
#print axioms markedBudget
#print axioms earlyPeriodInput
#print axioms earlyPeriodBudget

end MarkedVelocity

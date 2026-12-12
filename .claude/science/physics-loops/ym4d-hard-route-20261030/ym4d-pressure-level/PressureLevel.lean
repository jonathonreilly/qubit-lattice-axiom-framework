import Init

set_option autoImplicit false
set_option Elab.async false

namespace PressureLevel

/-- Integer checks used when the dilation-eight test is amplified in space. -/
theorem amplificationMargins :
    8 ^ 4 * 2 = (2 : Nat) ^ 13 ∧
    2 * 5041 < (13 : Nat) ^ 4 ∧
    (9 : Nat) ^ 4 < 2 * 8 ^ 4 ∧
    2 ^ 16 * (128 : Nat) ^ 4 ≤ 2 ^ 128 ∧
    16 * 128 ≤ (13 : Nat) ^ 3 ∧
    648 ≤ (13 : Nat) ^ 3 - 1 := by decide

/-- Integer margins in the first small doubling radius test. -/
theorem firstRadiusMargins :
    8 ^ 4 ≤ 2 * (13 : Nat) ^ 3 ∧
    2 ^ 11 ≤ (13 : Nat) ^ 3 ∧
    2 ^ 9 < (648 : Nat) ∧
    1024 < (6 : Nat) ^ 4 ∧
    2 ^ 24 < 47 * 511 * (700 : Nat) ∧
    1920 * 700 ^ 2 < (2 : Nat) ^ 30 ∧
    16 * 1024 * 5041 * 700 ^ 4 < (2 : Nat) ^ 107 := by decide

/-- Dilation six bounds the pressure at all eligible sides above the exit. -/
theorem sixfoldExitMargins :
    6 ^ 4 * 4096 < 10400 * (511 : Nat) ∧
    10400 * 32 < 2100 * (159 : Nat) ∧
    675 * 2100 < 648 * (13 : Nat) ^ 3 ∧
    4 * 1024 * 2100 < 19 * (675 : Nat) ^ 2 := by decide

/-- At each admitted physical radius, the same test works on the tail. -/
theorem uniformChoiceOfBand
    (q lower onset : Nat) (radiusAt : Nat → Nat)
    (inner outer : Nat → Nat → Prop)
    (inBand : ∀ (j : Nat), onset ≤ j →
      lower ≤ radiusAt j ∧ radiusAt j ≤ q * lower)
    (innerOf : ∀ (j u : Nat), u < radiusAt j → inner j u)
    (outerOf : ∀ (j u : Nat), radiusAt j ≤ q * u → outer j u) :
    ∀ (u : Nat), (∀ (j : Nat), onset ≤ j → inner j u) ∨
      (∀ (j : Nat), onset ≤ j → outer j u) := by
  intro u
  by_cases hu : u < lower
  · apply Or.inl
    intro j hj
    exact innerOf j u (Nat.lt_of_lt_of_le hu (inBand j hj).1)
  · apply Or.inr
    intro j hj
    have hle : lower ≤ u := by omega
    exact outerOf j u (Nat.le_trans (inBand j hj).2 (Nat.mul_le_mul_left q hle))

/-- Constants for the conditional influence, wall variance and final source error. -/
theorem wallMargins :
    22 * 64 ≤ (2 : Nat) ^ 12 ∧
    4 * (65 ^ 2 - 63 ^ 2 : Nat) < 63 ^ 2 ∧
    (8 + 4 + 2 + 1 : Nat) = 15 ∧
    2 * 2 * 16 * 15 < (2 : Nat) ^ 10 ∧
    32 * 2 ^ 31 = (2 : Nat) ^ 36 := by decide

/-- Units are 2^-19 for the weighted signed expectation. -/
theorem signedAllowance (unit actual reduced : Int)
    (unitNonnegative : 0 ≤ unit) (discarded : actual - reduced ≤ unit)
    (sourceBound : reduced ≤ 4 * unit) : actual ≤ 8 * unit := by
  omega

/-- The four shapes must pass at one index of the given witness sequence. -/
theorem frequentOnFrozenSide
    (source : Nat → Prop) (outer seed : Nat → Nat → Prop)
    (onset radius physicalSide : Nat)
    (frequent : ∀ (floor : Nat), ∃ j : Nat, floor ≤ j ∧ source j)
    (carry : ∀ (j : Nat), onset ≤ j → source j →
      outer j radius ∧ seed j physicalSide) :
    ∀ (floor : Nat), ∃ j : Nat, floor ≤ j ∧ outer j radius ∧ seed j physicalSide := by
  intro floor
  obtain ⟨j, hj, hSource⟩ := frequent (onset + floor)
  exact ⟨j, by omega, carry j (by omega) hSource⟩

#print axioms amplificationMargins
#print axioms firstRadiusMargins
#print axioms sixfoldExitMargins
#print axioms uniformChoiceOfBand
#print axioms wallMargins
#print axioms signedAllowance
#print axioms frequentOnFrozenSide

end PressureLevel

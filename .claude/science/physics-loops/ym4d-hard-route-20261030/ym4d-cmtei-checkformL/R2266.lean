/- Cleared rational inequalities in the row 2266 proof. Lean core only.
   Real-variable estimates and lattice arguments are in the accompanying note. -/

abbrev Corner := Nat × Nat × Nat × Nat

/-- Walk from a vertex to its anchor, in the order specified in row 2073. -/
def parentStep (p : Corner) : Corner :=
  let (x, y, z, w) := p
  if x % 2 = 1 then (x - 1, y, z, w)
  else if y % 2 = 1 then (x, y - 1, z, w)
  else if z % 2 = 1 then (x, y, z - 1, w)
  else if w % 2 = 1 then (x, y, z, w - 1)
  else p

theorem stacked_tree_paths :
    parentStep (3,2,0,0) = (2,2,0,0) ∧
    parentStep (3,3,0,0) = (2,3,0,0) ∧ parentStep (2,3,0,0) = (2,2,0,0) ∧
    parentStep (3,2,0,1) = (2,2,0,1) ∧
    parentStep (3,3,0,1) = (2,3,0,1) ∧ parentStep (2,3,0,1) = (2,2,0,1) ∧
    parentStep (2,2,0,1) = (2,2,0,0) := by decide
#print axioms stacked_tree_paths

theorem stacked_integral_and_fourier :
    18 + 6 = 20 + 4 ∧ 4 * 324 = 1296 ∧
    4 * 49 = 14 ^ 2 ∧ 2 * 81 > 2 * 49 := by decide
#print axioms stacked_integral_and_fourier

theorem original_polymer_constants :
    50 * 98 = 49 * 100 ∧ 4 * 49 = 2 * 98 ∧
    49 * 94 = 98 * 47 ∧ 50 ≤ 94 ∧ 10000 ≤ 107 * 94 := by decide
#print axioms original_polymer_constants

theorem four_cell_constant :
    (3 * 50 * 94 + 4 * 3300 * 94 + 4 * 3300 * 50) * 10000 ≤
      1235 * 3300 * 50 * 94 ∧
    10000000 ≤ 8765 * 1141 := by decide
#print axioms four_cell_constant

theorem thirty_two_cell_constant :
    (31 * 50 * 94 + 32 * 3300 * 94 + 32 * 3300 * 50) * 100 <
      99 * 3300 * 50 * 94 ∧
    (163 * 72 + 7) * 25 < 68 * 4320 ∧
    68 * 100 * 10 < 25 * 101 * 27 := by decide
#print axioms thirty_two_cell_constant

theorem sign_and_cell_bounds :
    8 * 81 = 2 * 324 ∧ 7 * 2 * 891 = 14 * 11 * 81 ∧
    172 * 891 * 8 * 1141 < 14 * 1000 * 100000 ∧
    2 * 100000 < 172 * 3300 := by decide
#print axioms sign_and_cell_bounds

theorem stacked_wilson_thresholds :
    16 * 1141 * 10 < 183 * 1000 ∧
    16 * 1141 * 10000 < 56 * 3300 * 1000 ∧
    16 * 1141 * 10000 < 23 * 8100 * 1000 := by decide
#print axioms stacked_wilson_thresholds

theorem radial_witness :
    71 * 81 ^ 2 * 68 * 22 < 4 * 25 * 7 * 1000000 ∧
    16 * 1000000 * 16 * 27 < 71 * 10 * 10000000 := by decide
#print axioms radial_witness

theorem tightened_polymer_constant :
    90 * 890 = 9 * 89 * 100 ∧ 890 - 4 * 9 = 854 ∧ 9 * 90 < 854 ∧
    (90 - 4) * 45 = 90 * 43 ∧
    4 * 201 * 45 * 24 * 9 < 14 * 200 * 43 * 65 := by decide
#print axioms tightened_polymer_constant

/- For x=614/10000 use exp(x) <= 1 + x + x^2/(2(1-x)). -/
theorem interpolation_rounding :
    (2 * 10614 * 9386 + 614 ^ 2) * 1000 < 1064 * 2 * 9386 * 10000 ∧
    2 * 1064 < 2130 ∧ 4 * 213 * 60 < 314 * 163 := by decide
#print axioms interpolation_rounding

theorem nested_comparisons :
    2 * 48 = 16 * 6 ∧ 256 = 8 * 16 * 2 ∧
    9 * 128 ^ 2 = 3 * 32 ^ 2 * 48 ∧
    48 ≥ 8 * 3 ∧ 256 ≥ 5 * 8 * 4 := by decide
#print axioms nested_comparisons

theorem printed_and_repaired_thresholds :
    14 * 1000 < 1567 * 9 ∧ 28 * 100 < 313 * 9 ∧ 638 * 14 < 9 * 1000 ∧
    (28 * 128) ^ 2 < 3 * (9 * 300) ^ 2 ∧
    (313 * 128) ^ 2 < 3 * (100 * 300) ^ 2 ∧
    (313 * 128) ^ 2 > 3 * (100 * 200) ^ 2 := by decide
#print axioms printed_and_repaired_thresholds

theorem other_groups_and_twin :
    18 ^ 2 * 32 ^ 2 * 3 < 1000 ^ 2 ∧
    (28 * 512) ^ 2 < 45 * (9 * 300) ^ 2 ∧
    2 * (5 - 1) = 8 ∧ 2 ^ 5 = 32 ∧ 2 ^ (5 - 1) = 16 ∧
    512 * 3 = 4 * (369 + 15) := by decide
#print axioms other_groups_and_twin

theorem reassigned_nested_margin :
    64 * 27 * 24 * 50 < 10 * 65 * 3300 ∧
    128 ^ 2 < 18 * 50 ^ 2 ∧ 32 ^ 2 < 2 * 50 ^ 2 ∧
    3 ^ 4 - 1 = 80 ∧ 2 * 4 + 4 * 6 = 32 ∧ 6 ^ 4 = 1296 := by decide
#print axioms reassigned_nested_margin

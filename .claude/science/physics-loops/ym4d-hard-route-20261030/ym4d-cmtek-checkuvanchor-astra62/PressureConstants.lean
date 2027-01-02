namespace PressureAnchor

theorem volumeDoubling : (2 : Nat) ^ 4 = 16 := by decide
#print axioms volumeDoubling

theorem threeSpatialDoublings : (2 : Nat) ^ 3 = 8 := by decide
#print axioms threeSpatialDoublings

-- Four times the log coefficient at one volume is 2*9 minus the
-- number of quartically scaled coordinates. The log-log residue is one.
theorem twelveCoordinateCount :
    ((2 : Nat) ^ 4 - 1) * (2 * 9 - 12) = 2 * 45 ∧
    (2 : Nat) ^ 4 - 1 = 15 := by decide
#print axioms twelveCoordinateCount

theorem nineCoordinateCount :
    ((2 : Nat) ^ 4 - 1) * (2 * 9 - 9) = 135 ∧ (135 : Nat) ≠ 2 * 45 := by decide
#print axioms nineCoordinateCount

theorem volumeBoundCoefficient :
    (45 : Nat) + 2 * 15 ≤ 2 * 2 ^ 4 * 6 := by decide
#print axioms volumeBoundCoefficient

theorem sideThresholdPower : (4 : Nat) * 25 = 100 := by decide
#print axioms sideThresholdPower

end PressureAnchor

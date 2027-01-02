namespace Walk85d

-- The three pairings at the selected link of a single-link cube join
-- give one two-loop and two one-loop terms before its visit factor.
theorem cubeTests :
    (2 : Rat)^8 / 2^12 * 2^6 = 4 ∧
    (3 : Rat)^8 / 3^12 * 3^6 = 9 ∧
    ((4 : Rat)^2 + 2*4) * (2/3) = 4^2 := by decide +kernel
#print axioms cubeTests

end Walk85d

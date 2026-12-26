namespace Radiation2512

-- Per polarization, 4π times the second exponential moment divided by
-- the cube of 2π. The common π factors have been stripped.
theorem radialFactor : (4:Nat) * 2 = 2^3 := by decide
#print axioms radialFactor

theorem seriesWeight (m : Nat) : m * m^3 = m^4 := by grind
#print axioms seriesWeight

-- Clearing the 8 of the doubled spatial normalization and the 4 of
-- the final denominator. z stands for zeta(4)/pi^2.
theorem doubledCost (z : Int) :
    4*(8*(2*(2*z)) - 2*z) = 8*(15*z) := by omega
#print axioms doubledCost

theorem shellMargin (m : Int) : (2*m+1)^3 - (2*m-1)^3 = 24*m^2+2 := by grind
#print axioms shellMargin

end Radiation2512

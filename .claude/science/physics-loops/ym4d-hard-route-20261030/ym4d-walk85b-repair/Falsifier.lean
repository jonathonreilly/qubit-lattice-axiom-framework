namespace Repair2182

-- (5x)^13 rho at x = 209/1000 and beta = 17/20.
theorem densityTest :
    (209 : Nat)^13 * (2*(9600+289)) > 200^13 * (3*9600) := by decide
#print axioms densityTest

end Repair2182

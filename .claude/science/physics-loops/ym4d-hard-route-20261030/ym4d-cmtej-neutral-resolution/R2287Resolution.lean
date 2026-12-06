/-! Row 2287. Finite arithmetic for the sampling example and the optional
    numerical corollaries. The Wilson estimates are analytic in D and β. -/
namespace R2287

def normSq (a b c : Nat) : Nat := a*a + b*b + c*c

theorem toy_geometry :
    normSq 4 1 1 = 18 ∧ normSq 1 2 1 = 6 ∧ normSq 1 1 2 = 6 ∧
    1*1 + 2*1 + 1*2 = 5 ∧ 18 + 6 + 6 = 30 := by decide
#print axioms toy_geometry

/-- Numerators and denominators of the second bin under both sampling laws. -/
theorem toy_bin_weights :
    5 * (6+6) = 2 * (18+6+6) ∧
    13 * (6+6)^2 = 4 * (18^2 + (6+6)^2) := by decide
#print axioms toy_bin_weights

/-- Under a mixed-bin draw the two different rows have conditional mass
    2*6*6/12^2. Their affinity deficit is (6-5)/6. -/
theorem toy_losses :
    30 * 12 * (2*6*6) * (6-5) = 30 * 12^2 * 6 ∧
    39 * 12^2 * (2*6*6) * (6-5) = (18^2 + 12^2) * 12^2 * 6 := by decide
#print axioms toy_losses

/-- After log(6/5) < 1/5, the collision log estimate is below 1/30. -/
theorem collision_log_margin : 2*30 < 13*5 := by decide
#print axioms collision_log_margin

theorem shares :
    32 * 7689 = 246048 ∧ 64 * 7689 = 492096 ∧
    64 * 7689 < 8 * (8*64)^2 := by decide
#print axioms shares

/-- Each term of the Gaussian-plus-rotor envelope is below half of the
    first share. Use exp(-128) < 2^(-128) and 2*2^(-128) < 2^(-40). -/
theorem gaussian_margins :
    32 * (128*7689) < 7 * 8^12 ∧
    (4*23^3 + 3) * (128*7689) < 2^40 ∧
    2 * 2^40 < 2^128 ∧ 2*3^7 < 7689 := by decide
#print axioms gaussian_margins

end R2287

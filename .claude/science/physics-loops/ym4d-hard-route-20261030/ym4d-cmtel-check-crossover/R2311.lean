-- Row 2311: exact finite facts used by the check of row 2298.
namespace Row2311

/-- kappa < g1 reduces (with pi < 22/7 and log 2 > 56/81) to
    3 * (22/7)^2 < 44 * 56/81, cleared: 3*22^2*81 < 44*56*7^2. -/
theorem kappa_lt_g1_cleared : 3 * 22 ^ 2 * 81 < 44 * 56 * 7 ^ 2 := by decide

/-- Wilson shape coefficient 1/24 in the loss formula (1-1/m)(1/3 - 20 b):
    1/3 - 20/24 = -1/2, over 24: 8 - 20 = -12. -/
theorem wilson_shape_head : (8 : Int) - 20 = -12 := by decide

/-- Second Wilson step at m = 4 with shape 1/(24*16):
    (3/4)(1/3 - 20/384) = 81/384, cleared: 3*(128-20)*384 = 81*4*384*... -/
theorem wilson_second_step : 3 * (128 - 20) * 384 = 81 * 4 * 384 := by decide

/-- Adjoint-mixed reset with shape -1/12 at m = 4: loss (3/4)(1/3+20/12) = 3/2,
    and 3/2 > g1 * log 2 using pi > 3, log 2 < 7/10: 3*27*10 > 2*11*7. -/
theorem adjoint_loss_value : 3 * (4 + 20) * 2 = 3 * 4 * 12 := by decide
theorem adjoint_beats_calibrated : 2 * 11 * 7 < 3 * 27 * 10 := by decide

/-- Shear carry identity, checked for every side 1 <= n <= 9 and all x, xi < n:
    floor((x+xi)/n) + [ (x+xi) mod n = n-1 ]
      = floor(((x+1) mod n + xi)/n) + [ x = n-1 ]. -/
theorem carry_bounded :
    ∀ n, n < 10 → ∀ x, x < n → ∀ s, s < n →
      (x + s) / n + (if (x + s) % n = n - 1 then 1 else 0)
        = ((x + 1) % n + s) / n + (if x = n - 1 then 1 else 0) := by decide

end Row2311

#print axioms Row2311.kappa_lt_g1_cleared
#print axioms Row2311.wilson_shape_head
#print axioms Row2311.wilson_second_step
#print axioms Row2311.adjoint_loss_value
#print axioms Row2311.adjoint_beats_calibrated
#print axioms Row2311.carry_bounded

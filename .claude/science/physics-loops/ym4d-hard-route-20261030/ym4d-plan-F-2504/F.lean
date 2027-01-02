import Init

namespace FixedObservation

-- p = 8/3. Each psi factor loses (p-2)/p = 1/4; two cost 1/2.
-- For the L^(4/3) tail the clipped mass exponent is 1/3, then square root.
theorem holderTrace (p q : Nat) (hp : p = 8) (hq : q = 3) :
    4 * (p - 2*q) = p ∧ 2 * 2 * (p - 2*q) = p ∧
    2 * (p - 2*(p - 2*q)) = p ∧ p = 2 * 4 ∧
    3 * (4 - q) = q ∧ 2*q = 6 ∧ 2*3 + 3 = 9 := by
  subst p
  subst q
  decide
#print axioms holderTrace

-- R = u^(-3) in (3).
-- In units of eta / 20 the two gains are 1 and 10 - 9.
theorem smallParameter : 2 * 10 = 20 ∧ 20 / 2 - 9 = 1 ∧ 3 * 2 = 6 := by decide
#print axioms smallParameter

-- Exponents of the three-dimensional Fourier and Morrey estimates, in quarters.
theorem shellPowers :
    3 + 4 = 6 + 1 ∧ 4 - 3 = 1 ∧ 2 * 1 = 2 ∧ 4 * 1 = 4 ∧
    3 + 2 - 4 = 1 ∧ 1 + 1 = 2 ∧ 4 + 2 = 2 * 3 := by decide
#print axioms shellPowers

-- Interval margins, with K chosen large. s is the mesh of the coarse grid.
theorem chartMargins (s : Nat) (hs : 4 ≤ s) :
    2 * (s + 2) ≤ 3 * s ∧ 2 * (10 * s) < 40 * s ∧
    6 * s + s + 1 + s ≤ 10 * s ∧ 40 * s < 100 * s ∧
    100 * s + 2 * (40 * s) < 200 * s := by omega
#print axioms chartMargins

-- Hole filling in (13)-(16). Clear the denominator of the one-radius bound.
theorem iterateShell (old newVal c b : Int)
    (h : old ≤ c * (newVal - old) + b) :
    (1+c) * (old-b) ≤ c * (newVal-b) := by
  simp only [Int.add_mul, Int.one_mul, Int.mul_sub] at *
  omega
#print axioms iterateShell

theorem energyPowers :
    4 * 2 = 8 ∧ 4 * 1 = 8 / 2 ∧ 8 * 2 = 16 ∧ 16 < 64 ∧
    4 * 16 = 64 ∧ 2 * 8 = 16 ∧ 1 < 4 := by decide
#print axioms energyPowers

-- Gaussian completion in (17), with twice the tilt carried in a Gram kernel.
theorem gaussianShift (x y t : Int) :
    (x + y - t)^2 + 2 * t * (x + y) = (x+y)^2 + t^2 ∧
    (x + y + t)^2 - 2 * t * (x + y) = (x+y)^2 + t^2 := by
  constructor <;> grind
#print axioms gaussianShift

theorem stripPowers :
    2 * 2 = 4 ∧ 2 * 4 = 8 ∧ 2 * 8 = 16 ∧ 8 < 16 := by decide
#print axioms stripPowers

-- Exponents relative to r in units of 1/32. alpha = 1/32, sqrt beta ~ r^32.
-- T = r^(7/4); T^(-1/2) times r^(1/2+alpha) is r^(-11/32).
theorem parametrixPowers :
    7 * 32 = 4 * 56 ∧ 56 < 2 * 32 ∧
    56 / 2 = 16 + 1 + 11 ∧ 11 ≥ 1 + 8 ∧
    (8+2) * 32 + 2 + 11 ≤ 32 * 32 ∧ (4+2) ≤ 8 := by decide
#print axioms parametrixPowers

theorem variationPowers :
    8 + 8 + 4 = 20 ∧ 8 + 8 = 16 ∧ 8 + 4 = 12 ∧
    20 * 32 + 3 + 8 ≤ 32 * 32 ∧ 16 * 32 + 1 + 8 ≤ 32 * 32 ∧
    12 * 32 + 1 + 8 ≤ 32 * 32 ∧ 2 * (5 + 8) + 1 ≤ 2 * 16 ∧
    8 * 32 + 3 + 8 ≤ 32 * 32 := by decide
#print axioms variationPowers

-- beta units in 1/256ths in (31)-(33).
theorem windowPowers :
    64 * 4 = 256 ∧ 64 * 2 = 128 ∧
    2 * 16 + 4 = 36 ∧ 36 < 64 ∧
    2 * 256 + 1 + 1 = 2 * 256 + 256 / 128 ∧
    4 * 36 + 1 < 256 ∧ 2 * 256 + 1 + 1 < 20 * 256 ∧
    256 < 384 ∧ 384 < 512 := by decide
#print axioms windowPowers

-- For (38) in quarter units, and the exponent budget in (40)-(43).
theorem retainedDirection (t ell : Int) (h : 8 * ell ≤ t) :
    t ≤ 2*t - 8*ell := by omega
#print axioms retainedDirection

theorem finalVolume (c v : Nat) :
    (4*2 + 2)*c*v + 4*3*v ≤ 12*(c+1)*v := by
  rw [← Nat.add_mul]
  apply Nat.mul_le_mul_right
  omega
#print axioms finalVolume

-- The numerator and denominator of the sign correlation in (48),
-- in homogeneous coordinates r0 = b/a, before division.
theorem signWeights (a b : Int) :
    (a+b)^2 - (a-b)^2 = 4*a*b ∧
    (a+b)^2 + (a-b)^2 = 2*(a^2+b^2) ∧
    2*(2*a*b) = 4*a*b := by
  constructor
  · grind
  · constructor <;> grind
#print axioms signWeights

theorem signProjection (x y : Int) :
    ((x+y) + (x+y) = 2 * (x+y)) ∧
    ((x-y) - (y-x) = 2 * (x-y)) ∧
    ((x-y) + (y-x) = 0) ∧ ((x+y) - (x+y) = 0) := by omega
#print axioms signProjection

theorem templatePowers :
    4 - 1 = 3 ∧ 2 * 2 = 4 ∧ 4 * 2 = 8 ∧
    2 * 3 = 6 ∧ 2 * 4 * 3 = 24 := by decide
#print axioms templatePowers

end FixedObservation

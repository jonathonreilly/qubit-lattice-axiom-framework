import Init

namespace EffKP

-- Coefficient of σ r₁ in ∫ u h, using the normalized Haar moment ∫u² = 1/4.
-- The last comparison is the β-linear term of the same integral.
theorem oneFace : (2 : Rat) * 2 * (1/4) = 1 ∧
    (-2 : Rat) * 2 * (1/4) = -1 ∧ (1/2 : Rat) * 2 * (1/4) = 1/4 := by
  decide +kernel
#print axioms oneFace

end EffKP

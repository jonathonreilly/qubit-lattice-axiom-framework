import Std
namespace Margin

-- g2 = E g^2, gMean = E g, w2 = E w^2, wMean = E w.
-- b is the actual retained square of the unit trial vector.
theorem fromPrice (J ell g2 gMean w2 wMean p b zeta : Rat)
    (hJ : 0 < J) (hg : 0 < g2) (hgMean : gMean^2 = p*g2)
    (test : J*(ell*w2+(1+zeta)*g2-gMean^2) ≤ ell*wMean^2)
    (cost : ell*wMean^2 ≤ J*(g2*b+ell*w2)) :
    1+zeta ≤ p+b := by
  have hc := Rat.le_trans test cost
  have h : J*g2*(1+zeta) ≤ J*g2*(p+b) := by
    rw [hgMean] at hc
    grind
  exact Rat.le_of_mul_le_mul_left h (Rat.mul_pos hJ hg)

#print axioms fromPrice

-- Algebraic, eliminating angles. r is the square root of retained fraction.
theorem toFraction (r s c d p zeta : Rat)
    (hr : 0 ≤ r) (hz : 0 ≤ zeta)
    (hu : r^2+s^2=1) (hv : c^2+d^2=1)
    (overlap : p ≤ (r*c+s*d)^2) (margin : 1+zeta ≤ p+c^2) :
    zeta^2 ≤ r^2 := by
  have hs : 2*(r+1-c^2-(r*c+s*d)^2) =
       r*((r-(c^2-d^2))^2 + (s-2*c*d)^2) := by grind
  have sq : ∀ x : Rat, 0 ≤ x^2 := by
    intro x
    by_cases hx : 0 ≤ x
    · have hp := Rat.mul_nonneg hx hx
      grind
    · have hn : 0 ≤ -x := by grind
      have hp := Rat.mul_nonneg hn hn
      grind
  have a : 0 ≤ (r-(c^2-d^2))^2 := sq _
  have b : 0 ≤ (s-2*c*d)^2 := sq _
  have h := Rat.mul_nonneg hr (Rat.add_nonneg a b)
  rw [← hs] at h
  have hzr : zeta ≤ r := by grind
  have t := Rat.mul_nonneg (show 0 ≤ r-zeta by grind) (Rat.add_nonneg hr hz)
  grind

#print axioms toFraction
end Margin

import Init

/-! Algebra for the full Wilson susceptibility comparison.
    The analytic Wilson estimates in the note are hand arguments. -/
namespace CubicSusceptibility
open Lean.Grind

section Ring
variable {R : Type} [CommRing R]

/-- The four slots are the small cube, its dilation, the bulk reference
cube and its dilation. The weight is the ratio of the two site counts. -/
def diff (w small large ref refLarge : R) : R :=
  large - small - w * (refLarge - ref)

theorem fold (w v scale c₀ c₁ c₂ c₃ : R) :
    diff w (w*v*c₀) (scale*w*v*c₁) (v*c₂) (scale*v*c₃) =
      w*v*(scale*(c₁-c₃) - (c₀-c₂)) := by
  unfold diff
  grind

theorem siteAndConstant (w v scale bulk const : R) :
    diff w (bulk*(w*v)+const) (bulk*(scale*w*v)+const)
      (bulk*v+const) (bulk*(scale*v)+const) = 0 := by
  unfold diff
  grind

/-- After conditioning on both exteriors, the two mixed-copy products
factor. The inputs joint₁ and joint₂ are the same-copy second moments. -/
theorem conditionalPair (x₁ z₁ x₂ z₂ joint₁ joint₂ : R) :
    joint₁ - x₁*z₂ - x₂*z₁ + joint₂ =
      (joint₁-x₁*z₁) + (joint₂-x₂*z₂) + (x₁-x₂)*(z₁-z₂) := by
  grind

/-- Elimination of the two SU(2) integration-by-parts contact identities. -/
theorem forceVariance (b v energy cross h forceVar : R)
    (first : 12*v + b*cross = energy)
    (second : 12*cross + b*forceVar = h) :
    144*v = 12*energy - b*h + b^2*forceVar := by
  calc
    144*v = 12*(12*v + b*cross) - b*(12*cross + b*forceVar) +
      b^2*forceVar := by grind
    _ = _ := by rw [first, second]

/-- An unnormalized four-level spectrum for the strictness example. -/
def base (z : R) := 2 + 2*z + 2*z^2 + 2*z^3

def perturbed (a z : R) := 2 + (2-a)*z + (3+a)*z^2 + z^3

theorem spectralDifference (a z : R) :
    perturbed a z - base z = z*(1-z)*(z-a) := by
  unfold perturbed base
  grind

theorem spectralEndpoints (a : R) :
    perturbed a 0 = base 0 ∧ perturbed a 1 = base 1 ∧
    perturbed a a = base a := by
  unfold perturbed base
  grind
end Ring

section Order
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

theorem quarterBudget (a bulk endpoint source : R)
    (hb : 16*bulk ≤ a) (he : 16*endpoint ≤ a) (hs : 8*source ≤ a) :
    4*(bulk+endpoint+source) ≤ a := by grind

theorem crossCalibration (small large : R)
    (h : 8*(large-small) ≤ large+6*small) : large ≤ 2*small := by grind

theorem spectralInterior (a z : R) (hz : 0 < z) (hza : z < a) (ha : a < 1) :
    perturbed a z < base z := by
  have h₁ : 0 < 1-z := by grind
  have h₂ : 0 < a-z := by grind
  have hprod := OrderedRing.mul_pos (OrderedRing.mul_pos hz h₁) h₂
  have hd := spectralDifference a z
  grind
end Order

#print axioms fold
#print axioms siteAndConstant
#print axioms conditionalPair
#print axioms forceVariance
#print axioms spectralDifference
#print axioms spectralEndpoints
#print axioms quarterBudget
#print axioms crossCalibration
#print axioms spectralInterior
end CubicSusceptibility

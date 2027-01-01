import Thermal.Triangular
import Thermal.EraseMean

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k p : PairFn (Slice R)}

def amplitudeError (k p : PairFn (Slice R)) :=
  ∫ z, (k z - p z)^2 ∂boundaryLaw R

def triangleCost (k p : PairFn (Slice R)) :=
  ∫ z, triangleValue (k z) (p z) ∂boundaryLaw R

def priceMap (k p : PairFn (Slice R)) (hk : StrictAmp k) (hp : StrictAmp p) :
    PairFn (Slice R) :=
  ⟨fun z => tangentPrice (k z) (p z),by
    unfold tangentPrice
    have hh (z) : k z ^ 2 + p z ^ 2 ≠ 0 := by have := hk z; have := hp z; positivity
    fun_prop⟩

theorem triangle_integrable (hk : StrictAmp k) (hp : StrictAmp p) :
    Integrable (fun z => triangleValue (k z) (p z)) (boundaryLaw R) := by
  have hh (z) : k z ^ 2 + p z ^ 2 ≠ 0 := by have := hk z; have := hp z; positivity
  exact Continuous.integrable_of_hasCompactSupport (by unfold triangleValue; fun_prop)
    (HasCompactSupport.of_compactSpace _)

theorem amplitude_floor (hk : StrictAmp k) (hp : StrictAmp p) :
    amplitudeError k p ≤ triangleCost k p :=
  integral_mono (Continuous.integrable_of_hasCompactSupport (by fun_prop)
    (HasCompactSupport.of_compactSpace _)) (triangle_integrable hk hp)
    (fun z => triangle_floor (hk z) (hp z))

theorem triangle_self (k : PairFn (Slice R)) : triangleCost k k = 0 := by
  simp [triangleCost,triangleValue]

theorem triangle_prices (hk : StrictAmp k) (hp : StrictAmp p) :
    triangleCost k p = weighted k (priceMap k p hk hp) + weighted p (priceMap p k hp hk) := by
  have hi (a w : PairFn (Slice R)) : Integrable (fun z => a z^2*w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [weighted,weighted,← integral_add (hi _ _) (hi _ _)]
  exact integral_congr_ae (ae_of_all _ fun z => (price_identity (hk z) (hp z)).symm)

theorem triangle_step (e : Edge R) (hk : StrictAmp k) (hp : StrictAmp p)
    {w : PairFn (Slice R)} (hw : ∀ z, w z = hidden e k z * p z / hidden e p z) :
    triangleCost k p ≤ triangleCost (hidden e k) (hidden e p) + 4 * amplitudeError k w := by
  have hi (a w : PairFn (Slice R)) : Integrable (fun z => a z^2*w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => (k z - w z)^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hf (a b : PairFn (Slice R)) (ha : StrictAmp a) (hb : StrictAmp b) :
      FixedAt e (priceMap _ _ (hidden_pos e ha) (hidden_pos e hb)) := by
    intro g z
    simp only [priceMap,ContinuousMap.coe_mk,hidden_fixed e _ g z]
  have hs : Integrable (fun z =>
      k z^2 * priceMap _ _ (hidden_pos e hk) (hidden_pos e hp) z +
      p z^2 * priceMap _ _ (hidden_pos e hp) (hidden_pos e hk) z) (boundaryLaw R) :=
    (hi k _).add (hi p _)
  rw [triangle_prices (hidden_pos e hk) (hidden_pos e hp),weighted_erase e k (hf k p hk hp),
    weighted_erase e p (hf p k hp hk),weighted,weighted,amplitudeError,← integral_const_mul,
    ← integral_add (hi _ _) (hi _ _),← integral_add hs (hj.const_mul _)]
  refine integral_mono (triangle_integrable hk hp) (hs.add (hj.const_mul _))
    fun z => ?_
  rw [hw]
  exact triangle_excess (hk z) (hp z) (hidden_pos e hk z) (hidden_pos e hp z)

#print axioms triangle_integrable
#print axioms amplitude_floor
#print axioms triangle_self
#print axioms triangle_prices
#print axioms triangle_step
end
end GapChain.Thermal

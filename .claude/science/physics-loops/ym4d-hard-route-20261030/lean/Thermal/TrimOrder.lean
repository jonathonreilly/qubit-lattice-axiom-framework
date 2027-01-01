import Thermal.SquareOrders

/-! Decreasing an amplitude commutes with the order inequality after
arbitrary prefix marginalization. The normalization of the conditional
product can change. Track its ratio separately. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {R : Box} {k p : PairFn (Slice R)}

theorem hidden_order (e : Edge R) (hp : StrictAmp p) (hle : ∀ z, p z ≤ k z) (z) :
    hidden e p z ≤ hidden e k z := by
  have hi (q : PairFn (Slice R)) : Integrable (fun g => q (put e g z)^2) linkHaar :=
    Continuous.integrable_of_hasCompactSupport (by unfold put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  exact Real.sqrt_le_sqrt (integral_mono (hi p) (hi k) (fun _ =>
    pow_le_pow_left₀ (hp _).le (hle _) 2))

theorem front_order (f : Edge R) (hp : StrictAmp p) (hle : ∀ z, p z ≤ k z) (z) :
    front f p z ≤ front f k z :=
  hidden_order f (reverse_pos hp) (k := reverseEnds k) (fun y => hle y.swap) z.swap

theorem hide_order (s : List (Edge R)) (hp : StrictAmp p) (hle : ∀ z, p z ≤ k z) :
    ∀ z, hideAll s p z ≤ hideAll s k z := by
  induction s generalizing p k with
  | nil => exact hle
  | cons e s ih => exact ih (hidden_pos e hp) (hidden_order e hp hle)

theorem prefix_order (u v : List (Edge R)) (hp : StrictAmp p) (hle : ∀ z, p z ≤ k z) (z) :
    twoEnds p u v z ≤ twoEnds k u v z :=
  hide_order u (reverse_pos (hide_positive v hp)) (k := reverseEnds (hideAll v k))
    (fun y => hide_order v hp hle y.swap) z.swap

def trimPrice (f e : Edge R) (p : PairFn (Slice R)) (hk : StrictAmp k) : PairFn (Slice R) :=
  ⟨fun z => 1 - hidden e (front f p) z / hidden e (front f k) z,
    continuous_const.sub ((hidden e (front f p)).continuous.div
      (hidden e (front f k)).continuous fun z => (hidden_pos e (front_pos f hk) z).ne')⟩

theorem trim_fixed (f e : Edge R) (p : PairFn (Slice R)) (hk : StrictAmp k) :
    FixedAt e (trimPrice f e p hk) ∧ FirstFixed f (trimPrice f e p hk) := by
  constructor
  · intro g z
    simp only [trimPrice,ContinuousMap.coe_mk,hidden_fixed e _ g z]
  intro g z
  have h (q : PairFn (Slice R)) :
      hidden e (front f q) (put f g z).swap = hidden e (front f q) z.swap :=
    first_stays f e (front_fixed f q) g z
  simp only [reverseEnds,trimPrice,ContinuousMap.coe_mk,h]

theorem price_integral (f e : Edge R) (hp : StrictAmp p) (hk : StrictAmp k) :
    2 * weighted p (trimPrice f e p hk) ≤ costMass k - costMass p := by
  let b := hidden e (front f p)
  let a := hidden e (front f k)
  have hm (q : PairFn (Slice R)) : costMass (hidden e (front f q)) = costMass q := by
    rw [hidden_mass,← weighted_one,weighted_front f q (w := 1) (fun _ _ => rfl),weighted_one]
  obtain ⟨he,hf⟩ := trim_fixed f e p hk
  rw [← weighted_front f _ hf,← weighted_erase e _ he,← hm k,← hm p]
  change 2 * (∫ z, b z^2 * trimPrice f e p hk z ∂boundaryLaw R) ≤
    (∫ z, a z^2 ∂boundaryLaw R) - ∫ z, b z^2 ∂boundaryLaw R
  have hi (q : PairFn (Slice R)) : Integrable (fun z => q z^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [← integral_const_mul,← integral_sub (hi a) (hi b)]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport (by fun_prop)
    (HasCompactSupport.of_compactSpace _)) ((hi a).sub (hi b)) fun z => ?_
  change 2 * (b z^2 * (1 - b z/a z)) ≤ a z^2 - b z^2
  have ha : 0 < a z := hidden_pos e (front_pos f hk) z
  have hb : 0 < b z := hidden_pos e (front_pos f hp) z
  field_simp
  nlinarith only [mul_nonneg (sq_nonneg (a z-b z)) (show 0 ≤ a z + 2*b z by positivity)]

#print axioms hidden_order
#print axioms front_order
#print axioms hide_order
#print axioms prefix_order
#print axioms trim_fixed
#print axioms price_integral
end
end GapChain.Thermal

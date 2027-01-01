import Thermal.TrimOrder

/-! Stability under removal of part of the density, uniformly in both
ordered prefixes. No uniform lower bound on a conditional mass is used. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {R : Box} {k p : PairFn (Slice R)}

def trimAffinity (k q : PairFn (Slice R)) := ∫ z, k z * q z ∂boundaryLaw R

theorem square_affinity (hk : StrictAmp k) (f e : Edge R) :
    pairSquare k hk f e = 2*costMass k - 2*trimAffinity k (recoupled f e k hk) := by
  let q := recoupled f e k hk
  have he : costMass q = costMass k := by
    rw [← hidden_mass e q,show hidden e q = hidden e k from recoupled_end f e hk,hidden_mass]
  have hi (p : PairFn (Slice R)) : Integrable (fun z => p z^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => 2 * (k z * q z)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  calc
    _ = ∫ z, k z^2 + q z^2 - 2 * (k z*q z) ∂boundaryLaw R := by
      refine integral_congr_ae (ae_of_all _ fun z => ?_)
      change (k z - q z)^2 = _
      ring
    _ = _ := by
      have hsum : Integrable (fun z => k z^2 + q z^2) (boundaryLaw R) := (hi k).add (hi q)
      rw [integral_sub hsum hj,integral_add (hi k) (hi q),integral_const_mul]
      change costMass k + costMass q - 2*trimAffinity k q = 2*costMass k - 2*trimAffinity k q
      rw [he,two_mul (costMass k)]

theorem trim_point (f e : Edge R) (hp : StrictAmp p) (hk : StrictAmp k)
    (hle : ∀ z, p z ≤ k z) (z) :
    2 * (p z * recoupled f e p hp z) ≤ 2 * (k z * recoupled f e k hk z) +
      (p z^2 * trimPrice f e p hk z + recoupled f e p hp z^2 * trimPrice f e p hk z) := by
  let b := hidden e (front f p) z
  let a := hidden e (front f k) z
  let q := recoupled f e p hp z
  have ha : 0 < a := hidden_pos e (front_pos f hk) z
  have hb : 0 < b := hidden_pos e (front_pos f hp) z
  have hba : b ≤ a := hidden_order e (front_pos f hp) (front_order f hp hle) z
  have hw : 0 ≤ 1-b/a := sub_nonneg.mpr ((div_le_one ha).mpr hba)
  have hq : q * (b/a) ≤ recoupled f e k hk z := by
    change hidden e p z * front f p z / b * (b/a) ≤ hidden e k z * front f k z / a
    rw [← mul_div_assoc,div_mul_cancel₀ _ hb.ne']
    exact div_le_div_of_nonneg_right (mul_le_mul (hidden_order e hp hle z) (front_order f hp hle z)
      (front_pos f hp z).le (hidden_pos e hk z).le) ha.le
  have hm := mul_le_mul (hle z) hq
    (mul_nonneg (recoupled_pos f e hp z).le (div_pos hb ha).le) (hk z).le
  change 2 * (p z*q) ≤ 2 * (k z * recoupled f e k hk z) +
    (p z^2 * (1-b/a) + q^2 * (1-b/a))
  nlinarith only [hm,mul_nonneg (sq_nonneg (p z-q)) hw]

theorem trim_affinity (f e : Edge R) (hp : StrictAmp p) (hk : StrictAmp k)
    (hle : ∀ z, p z ≤ k z) :
    2 * trimAffinity p (recoupled f e p hp) ≤ 2 * trimAffinity k (recoupled f e k hk)
      + (costMass k - costMass p) := by
  let q := recoupled f e p hp
  let r := recoupled f e k hk
  let w := trimPrice f e p hk
  have he : weighted q w = weighted p w := by
    have hw : FixedAt e w := (trim_fixed f e p hk).1
    rw [← weighted_erase e _ hw,show hidden e q = hidden e p from recoupled_end f e hp,
      weighted_erase _ _ hw]
  have hi (u v : PairFn (Slice R)) : Integrable (fun z => 2 * (u z*v z)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj (u : PairFn (Slice R)) : Integrable (fun z => u z^2*w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have h := integral_mono (hi p q) ((hi k r).add ((hj p).add (hj q))) (trim_point f e hp hk hle)
  simp only [Pi.add_apply] at h
  have hsum : Integrable (fun z => p z^2*w z + q z^2*w z) (boundaryLaw R) := (hj p).add (hj q)
  rw [integral_add (hi k r) hsum,integral_add (hj p) (hj q),
    integral_const_mul,integral_const_mul] at h
  change 2 * trimAffinity p q ≤ 2 * trimAffinity k r + (weighted p w + weighted q w) at h
  rw [he,← two_mul] at h
  exact h.trans (add_le_add le_rfl (price_integral f e hp hk))

theorem trim_square (u v : List (Edge R)) (f e : Edge R) (hp : StrictAmp p) (hk : StrictAmp k)
    (hle : ∀ z, p z ≤ k z) :
    pairSquare _ (twoEnds_pos hk u v) f e ≤ pairSquare _ (twoEnds_pos hp u v) f e +
      3 * (costMass k - costMass p) := by
  have h := trim_affinity f e (twoEnds_pos hp u v) (twoEnds_pos hk u v) (prefix_order u v hp hle)
  rw [twoEnds_mass,twoEnds_mass] at h
  rw [square_affinity,square_affinity,twoEnds_mass,twoEnds_mass]
  linarith only [h]

#print axioms square_affinity
#print axioms trim_point
#print axioms trim_affinity
#print axioms trim_square
end
end GapChain.Thermal

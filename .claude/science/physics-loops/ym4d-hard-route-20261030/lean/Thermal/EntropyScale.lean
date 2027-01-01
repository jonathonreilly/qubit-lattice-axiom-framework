import Thermal.EntropyUpper
import Thermal.Front

/-! Keep an arbitrary positive scale on the product of the two
one-boundary functions before applying the logarithmic bound. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k q w : PairFn (Slice R)} {c : ℝ}

theorem positive_scale (hc : 0 < c) (hw : StrictAmp w) : StrictAmp (c • w) :=
  fun z => mul_pos hc (hw z)

theorem log_scale (k : PairFn (Slice R)) (hc : 0 < c) (hw : StrictAmp w) :
    weighted k (ampLog (c • w) (positive_scale hc hw)) =
      costMass k * Real.log c + weighted k (ampLog w hw) := by
  have hi : Integrable (fun z => k z ^ 2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z^2 * ampLog w hw z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [weighted,weighted,costMass,mass2,← integral_mul_const,← integral_add (hi.mul_const _) hj]
  exact integral_congr_ae (ae_of_all _ fun z => by
    simp only [ampLog,ContinuousMap.coe_mk,ContinuousMap.smul_apply,smul_eq_mul,
      Real.log_mul hc.ne' (hw z).ne',mul_add])

theorem mass_scale (q w : PairFn (Slice R)) (c : ℝ) :
    weighted q ((c • w)^2) = c^2 * weighted q (w^2) := by
  rw [weighted,weighted,← integral_const_mul]
  exact integral_congr_ae (ae_of_all _ fun z => by
    simp only [ContinuousMap.smul_apply,ContinuousMap.pow_apply,smul_eq_mul]; ring)

theorem pairing_scale (k q w : PairFn (Slice R)) (c : ℝ) :
    pairingMass k q (c • w) = c * pairingMass k q w := by
  rw [pairingMass,pairingMass,← integral_const_mul]
  exact integral_congr_ae (ae_of_all _ fun z => by
    simp only [ContinuousMap.smul_apply,smul_eq_mul]; ring)

theorem product_ceiling (hk : StrictAmp k) (hq : StrictAmp q) (hw : StrictAmp w)
    (he : ∀ z, k z ≤ w z * q z) :
    information k q ≤ weighted k (ampLog w hw) := by
  have hi : Integrable (fun z => k z^2 * logDist k q z) (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hq)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z^2 * ampLog w hw z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  refine integral_mono hi hj fun z => mul_le_mul_of_nonneg_left ?_ (sq_nonneg _)
  have hl := Real.log_le_log (hk z) (he z)
  rw [Real.log_mul (hw z).ne' (hq z).ne'] at hl
  exact sub_le_iff_le_add.mpr hl

theorem chain_domination (s : List (Edge R)) (hk : StrictAmp k) (hq : StrictAmp q)
    {u : C(Slice R,ℝ)} (hu : StrictAmp (firstWeight u))
    (he : ∀ z, k z ≤ firstWeight u z * q z)
    (hp : 0 < weighted q ((firstWeight u)^2)) :
    2 * chainCost s k q ≤ costMass k *
      (Real.log (weighted q ((firstWeight u)^2)) - Real.log (costMass k)) := by
  let A := weighted q ((firstWeight u)^2)
  have hm := cost_pos hk
  let c := Real.sqrt (costMass k / A)
  have hc : 0 < c := Real.sqrt_pos.mpr (div_pos hm hp)
  have hs : c^2 = costMass k / A := Real.sq_sqrt (div_pos hm hp).le
  have hl := congrArg Real.log hs
  unfold A at hl hs
  rw [Real.log_pow,Real.log_div hm.ne' hp.ne'] at hl
  push_cast at hl
  have ht := terminal_lower s hk hq (u := c • u) (positive_scale hc hu)
  change weighted k (ampLog (c • firstWeight u) (positive_scale hc hu)) +
    (costMass k - weighted q ((c • firstWeight u)^2))/2 ≤ _ at ht
  rw [log_scale k hc hu,mass_scale,hs,div_mul_cancel₀ _ hp.ne'] at ht
  rw [chain_identity s hk hq]
  linarith only [ht,product_ceiling hk hq hu he,congrArg (costMass k * ·) hl]

#print axioms positive_scale
#print axioms log_scale
#print axioms mass_scale
#print axioms pairing_scale
#print axioms product_ceiling
#print axioms chain_domination
end
end GapChain.Thermal

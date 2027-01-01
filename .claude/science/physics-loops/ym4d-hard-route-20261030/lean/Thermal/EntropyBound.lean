import Thermal.EntropyChain

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k q w : PairFn (Slice R)}

def ampLog (w : PairFn (Slice R)) (hw : StrictAmp w) : PairFn (Slice R) :=
  ⟨fun z => Real.log (w z), w.continuous.log fun z => (hw z).ne'⟩

def costMass (k : PairFn (Slice R)) := mass2 (sliceHaar R) k

def pairingMass (k q w : PairFn (Slice R)) :=
  ∫ z, k z * (w z * q z) ∂boundaryLaw R

theorem log_lower_scalar {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    a^2 - a * (c*b) ≤ a^2*(Real.log a - Real.log b) - a^2 * Real.log c := by
  have he := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (div_pos (mul_pos hc hb) ha)) (sq_nonneg a)
  rw [Real.log_div (by positivity) ha.ne',Real.log_mul hc.ne' hb.ne',
    mul_sub _ _ (1:ℝ),show a^2*(c*b/a) = a*(c*b) by field_simp] at he
  linarith only [he]

theorem entropy_lower (hk : StrictAmp k) (hq : StrictAmp q) (hw : StrictAmp w) :
    costMass k - pairingMass k q w ≤ information k q - weighted k (ampLog w hw) := by
  have hi : Integrable (fun z => k z ^ 2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z * (w z * q z)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hl : Integrable (fun z => k z^2 * logDist k q z) (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hq)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hm : Integrable (fun z => k z^2 * ampLog w hw z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  exact (integral_sub hi hj).symm.le.trans ((integral_mono (hi.sub hj) (hl.sub hm)
    (fun z => log_lower_scalar (hk z) (hq z) (hw z))).trans_eq (integral_sub hl hm))

theorem pairing_le (k q w : PairFn (Slice R)) :
    2 * pairingMass k q w ≤ costMass k + weighted q (w^2) := by
  have hi : Integrable (fun z => k z ^ 2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z * (w z * q z)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hm : Integrable (fun z => q z^2 * (w^2) z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [pairingMass,← integral_const_mul]
  refine le_trans ?_ (integral_add hi hm).le
  apply integral_mono (hj.const_mul _) (hi.add hm)
  intro z
  simp only [Pi.add_apply,ContinuousMap.pow_apply]
  linarith only [sq_nonneg (k z - w z*q z)]

theorem cost_matches (hq : StrictAmp q) (hw : StrictAmp w)
    (he : ∀ z, k z = w z * q z) :
    information k q = weighted k (ampLog w hw) ∧ weighted q (w^2) = costMass k := by
  constructor
  · exact integral_congr_ae (ae_of_all _ fun z => by
      simp only [logDist,he,ampLog,ContinuousMap.coe_mk,Real.log_mul (hw z).ne' (hq z).ne',
        add_sub_cancel_right])
  · exact integral_congr_ae (ae_of_all _ fun z => by
      simp only [he,ContinuousMap.pow_apply,mul_pow,mul_comm])

#print axioms log_lower_scalar
#print axioms entropy_lower
#print axioms pairing_le
#print axioms cost_matches
end
end GapChain.Thermal

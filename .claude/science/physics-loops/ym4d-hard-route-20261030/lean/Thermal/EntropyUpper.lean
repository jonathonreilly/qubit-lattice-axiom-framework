import Thermal.EntropyRow

/-! A reverse bound from any product weight. No normalization is needed.
The dependence on the pointwise ratio is logarithmic. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k q : PairFn (Slice R)} {u : C(Slice R, ℝ)}

theorem log_upper_scalar {a b c H : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hh : 0 ≤ H) (hl : Real.log a - Real.log b - Real.log c ≤ H) :
    a^2*(Real.log a - Real.log b) - a^2*Real.log c ≤
      (4*H+3)*(a-c*b)^2 + (a^2 - b^2*c^2)/2 := by
  by_cases hx : a ≤ 2*(c*b)
  · have ht := mul_le_mul_of_nonneg_left
      (Real.log_le_sub_one_of_pos (div_pos ha (mul_pos hc hb))) (sq_nonneg a)
    rw [Real.log_div ha.ne' (mul_pos hc hb).ne',Real.log_mul hc.ne' hb.ne'] at ht
    have he : a^2*(a/(c*b)-1) ≤ 3*(a-c*b)^2 + (a^2 - b^2*c^2)/2 := by
      field_simp
      linarith only [mul_nonneg (sq_nonneg (a-c*b))
        (show 0 ≤ 5*(c*b)-2*a by linarith [mul_pos hc hb])]
    linarith only [ht,he,mul_nonneg hh (sq_nonneg (a-c*b))]
  · have he : a^2 ≤ 4*(a-c*b)^2 := by
      linarith only [pow_le_pow_left₀ ha.le (show a ≤ 2*(a-c*b) by linarith) 2]
    have hz := pow_le_pow_left₀ (mul_pos hc hb).le
      (show c*b ≤ a by linarith [mul_pos hc hb]) 2
    linarith only [mul_le_mul_of_nonneg_left hl (sq_nonneg a),
      mul_le_mul_of_nonneg_left he hh,hz,sq_nonneg (a-c*b)]

theorem terminal_lower (s : List (Edge R)) (hk : StrictAmp k) (hq : StrictAmp q)
    (hu : StrictAmp (firstWeight u)) :
    weighted k (ampLog (firstWeight u) hu) + (costMass k - weighted q ((firstWeight u)^2))/2 ≤
      information (hideAll s k) (hideAll s q) := by
  let v : C(Slice R, ℝ) := ⟨fun x => Real.log (u x),u.continuous.log fun x => (hu (x,1)).ne'⟩
  have hl := entropy_lower (hide_positive s hk) (hide_positive s hq) hu
  have hp := pairing_le (hideAll s k) (hideAll s q) (firstWeight u)
  have hw : weighted (hideAll s k) (ampLog (firstWeight u) hu) =
      weighted k (ampLog (firstWeight u) hu) := weighted_all s _ v
  have ht : weighted (hideAll s q) ((firstWeight u)^2) =
      weighted q ((firstWeight u)^2) := weighted_all s _ (u^2)
  rw [hw,all_mass] at hl
  rw [ht,all_mass] at hp
  linarith only [hl,hp]

theorem chain_upper (s : List (Edge R)) (hk : StrictAmp k) (hq : StrictAmp q)
    (hu : StrictAmp (firstWeight u)) {H : ℝ} (hh : 0 ≤ H)
    (hl : ∀ z, logDist k q z - Real.log (u z.1) ≤ H) :
    chainCost s k q ≤ (4*H+3) * ∫ z, (k z - u z.1*q z)^2 ∂boundaryLaw R := by
  let w := firstWeight u
  have hi : Integrable (fun z => k z^2 * logDist k q z) (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hq)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z^2 * ampLog w hu z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hr : Integrable (fun z => (k z - u z.1*q z)^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hm : Integrable (fun z => k z^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hn : Integrable (fun z => q z^2 * (w^2) z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hb : information k q - weighted k (ampLog w hu) ≤
      (4*H+3) * (∫ z, (k z - u z.1*q z)^2 ∂boundaryLaw R) + (costMass k - weighted q (w^2))/2 := by
    unfold information weighted costMass mass2
    rw [← integral_sub hi hj,← integral_sub hm hn,← integral_const_mul,
      ← integral_div]
    have hc := hr.const_mul (4*H+3)
    have hd : Integrable (fun z => (k z^2 - q z^2*(w^2) z)/2) (boundaryLaw R) :=
      (hm.sub hn).div_const _
    refine (integral_mono (hi.sub hj) (hc.add hd) ?_).trans_eq (integral_add hc hd)
    exact fun z => log_upper_scalar (hk z) (hq z) (hu z) hh (hl z)
  rw [chain_identity s hk hq]
  unfold w at hb
  linarith only [hb,terminal_lower s hk hq hu]

#print axioms log_upper_scalar
#print axioms terminal_lower
#print axioms chain_upper
end
end GapChain.Thermal

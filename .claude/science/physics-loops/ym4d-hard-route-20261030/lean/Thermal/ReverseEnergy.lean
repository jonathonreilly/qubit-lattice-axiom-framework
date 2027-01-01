import Thermal.BothLinks

/-! The recoupled log density gives an additive fit. Control its
mean-square error in terms of the same two-link information. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k p : PairFn (Slice R)} {H : ℝ}

theorem one_log_square {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (hh : 0 ≤ H)
    (hu : Real.log a - Real.log b ≤ H) :
    a^2*(Real.log a-Real.log b)^2 ≤ (1+H)^2*(a-b)^2 := by
  have he (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
      y*(Real.log x-Real.log y) ≤ x-y := by
    have ht := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos (div_pos hx hy)) hy.le
    rw [Real.log_div hx.ne' hy.ne',mul_sub _ _ (1:ℝ),mul_div_cancel₀ _ hy.ne'] at ht
    linarith
  rw [← mul_pow,← mul_pow]
  rcases le_total b a with h|h
  · apply pow_le_pow_left₀ (mul_nonneg ha.le (sub_nonneg.mpr (Real.log_le_log hb h)))
    linarith only [he a b ha hb,mul_le_mul_of_nonneg_left hu (sub_nonneg.mpr h)]
  rw [← neg_sq (a*_ : ℝ),← neg_sq ((1+H)*_ : ℝ)]
  apply pow_le_pow_left₀ (neg_nonneg.mpr
    (mul_nonpos_of_nonneg_of_nonpos ha.le (sub_nonpos.mpr (Real.log_le_log ha h))))
  linarith only [he b a hb ha,mul_nonneg hh (sub_nonneg.mpr h)]

theorem square_log_scalar {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (hh : 0 ≤ H)
    (hl : Real.log b-Real.log a ≤ H) (hu : Real.log a-Real.log b ≤ H) :
    a^2*(Real.log a-Real.log b)^2 + b^2*(Real.log a-Real.log b)^2 ≤
      4*(1+H)^2*(a^2*(Real.log a-Real.log b) - (a^2-b^2)/2) := by
  have h := log_lower_scalar ha hb zero_lt_one
  rw [Real.log_one] at h
  have h₁ : (a-b)^2 ≤ 2*(a^2*(Real.log a-Real.log b) - (a^2-b^2)/2) :=
    by linarith only [h]
  linarith only [one_log_square ha hb hh hu,one_log_square hb ha hh hl,
    mul_le_mul_of_nonneg_left h₁ (sq_nonneg (1+H))]

theorem reverse_energy (hk : StrictAmp k) (hp : StrictAmp p)
    (hm : costMass k = costMass p) (hh : 0 ≤ H)
    (hl : ∀ z, Real.log (p z)-Real.log (k z) ≤ H)
    (hu : ∀ z, Real.log (k z)-Real.log (p z) ≤ H) :
    errorEnergy k p hk (ampLog p hp) ≤ 4*(1+H)^2*information k p := by
  let w := (ampLog k hk - ampLog p hp)^2
  let g := fun z => k z^2 * logDist k p z
  have hi (a : PairFn (Slice R)) : Integrable (fun z => a z^2*w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj (a : PairFn (Slice R)) : Integrable (fun z => a z^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hg : Integrable g (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hp)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hb : Integrable (fun z => (k z^2-p z^2)/2) (boundaryLaw R) :=
    ((hj k).sub (hj p)).div_const 2
  have ht : weighted k w + weighted p w ≤
      4*(1+H)^2 * (information k p - (costMass k-costMass p)/2) := by
    unfold weighted information costMass mass2
    rw [← integral_add (hi k) (hi p),← integral_sub (hj k) (hj p),← integral_div,
      ← integral_sub hg hb,← integral_const_mul]
    exact integral_mono ((hi k).add (hi p)) ((hg.sub hb).const_mul _) fun z =>
      square_log_scalar (hk z) (hp z) hh (hl z) (hu z)
  rwa [hm,sub_self,zero_div,sub_zero] at ht

#print axioms one_log_square
#print axioms square_log_scalar
#print axioms reverse_energy
end
end GapChain.Thermal

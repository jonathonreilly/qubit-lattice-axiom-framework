import Thermal.Recouple

/-! Diagonal least-squares estimate for conditional information.
The energy uses both the original and the independent conditional law. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k p : PairFn (Slice R)}

theorem interaction_scalar {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (h : ℝ) :
    a^2*(Real.log a - Real.log b) ≤
      (a^2+b^2)*(Real.log a - h)^2 +
        (a^2-b^2)*(h - Real.log b + 1/2) := by
  have hh := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (div_pos ha hb)) (sq_nonneg b)
  rw [Real.log_div ha.ne' hb.ne',mul_sub _ _ (1:ℝ),show b^2*(a/b) = a*b by field_simp] at hh
  linarith only [hh,sq_nonneg (a-b-(a+b)*(Real.log a-h)),
    sq_nonneg ((a-b)*(Real.log a-h))]

def errorEnergy (k p : PairFn (Slice R)) (hk : StrictAmp k) (h : PairFn (Slice R)) :=
  weighted k ((ampLog k hk - h)^2) + weighted p ((ampLog k hk - h)^2)

theorem interaction_bound (hk : StrictAmp k) (hp : StrictAmp p)
    (h : PairFn (Slice R))
    (hb : weighted k (h - ampLog p hp + ContinuousMap.const _ (1/2)) =
      weighted p (h - ampLog p hp + ContinuousMap.const _ (1/2))) :
    information k p ≤ errorEnergy k p hk h := by
  let g := (ampLog k hk - h)^2
  let w := h - ampLog p hp + ContinuousMap.const _ (1/2)
  have hi (a b : PairFn (Slice R)) : Integrable (fun z => a z^2 * b z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z^2 * logDist k p z) (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hp)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have he : information k p ≤ weighted k g + weighted p g + (weighted k w - weighted p w) := by
    have hu : Integrable (fun z => k z^2*g z + p z^2*g z) (boundaryLaw R) :=
      (hi k g).add (hi p g)
    have hv : Integrable (fun z => k z^2*w z - p z^2*w z) (boundaryLaw R) :=
      (hi k w).sub (hi p w)
    rw [weighted,weighted,weighted,weighted,← integral_add (hi k g) (hi p g),
      ← integral_sub (hi k w) (hi p w),← integral_add hu hv]
    refine integral_mono hj (hu.add hv) fun z => ?_
    simp only [g,w,ContinuousMap.pow_apply,ContinuousMap.add_apply,
      ContinuousMap.sub_apply,ContinuousMap.const_apply,ampLog,ContinuousMap.coe_mk,logDist]
    linarith only [interaction_scalar (hk z) (hp z) (h z)]
  change weighted k w = weighted p w at hb
  rwa [hb,sub_self,add_zero] at he

#print axioms interaction_scalar
#print axioms interaction_bound
end
end GapChain.Thermal

import Thermal.LinkRatio
import Thermal.Mutual

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {β : ℝ} {k q : PairFn (Slice R)}

theorem hidden_log (e : Edge R) (hk : StrictAmp k) (hs : LinkStable β k) (z) :
    Real.log (k z) ≤ 6*β + Real.log (hidden e k z) ∧
    Real.log (hidden e k z) ≤ 6*β + Real.log (k z) := by
  have hi : Integrable (fun g => k (put e g z)^2) linkHaar :=
    Continuous.integrable_of_hasCompactSupport (by unfold put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have he (g : SU2) (f : Edge R) (hf : f ≠ e) : ((rotateLink e g)⁻¹*z.2) f = z.2 f := by
    simp [rotateLink,hf]
  have hm {a b : ℝ} (ha : 0 < a) (hb : 0 < b)
      (h : a^2 ≤ Real.exp (6*β)^2 * b^2) :
      Real.log a ≤ 6*β + Real.log b := by
    rw [← mul_pow] at h
    have hl := Real.log_le_log ha ((sq_le_sq₀ ha.le (mul_pos (Real.exp_pos _) hb).le).mp h)
    rwa [Real.log_mul (Real.exp_pos _).ne' hb.ne',Real.log_exp] at hl
  constructor
  · apply hm (hk z) (hidden_pos e hk z)
    rw [hidden_square,← integral_const_mul]
    have h := integral_mono (integrable_const (μ := linkHaar) (k z^2))
      (hi.const_mul (Real.exp (6*β)^2)) fun g =>
        (pow_le_pow_left₀ (hk z).le (hs e z.1 z.2 _ (he g)) 2).trans_eq (mul_pow _ _ _)
    simpa only [integral_const,probReal_univ,one_smul] using h
  · apply hm (hidden_pos e hk z) (hk z)
    rw [hidden_square]
    have h := integral_mono hi (integrable_const (Real.exp (6*β)^2 * k z^2)) fun g =>
      (pow_le_pow_left₀ (hk (put e g z)).le
        (hs e z.1 ((rotateLink e g)⁻¹*z.2) z.2 (fun f hf => (he g f hf).symm)) 2).trans_eq
        (mul_pow _ _ _)
    simpa only [integral_const,probReal_univ,one_smul] using h

theorem link_ceiling (e : Edge R) (hk : StrictAmp k) (hq : StrictAmp q)
    (hs : LinkStable β k) (ht : LinkStable β q) :
    linkInformation e k q ≤ 12*β * costMass k := by
  have hi : Integrable (fun z => k z^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj := (k.continuous.pow 2).mul ((continuous_dist hk hq).sub
    (continuous_dist (hidden_pos e hk) (hidden_pos e hq)))
  unfold costMass mass2
  rw [← integral_const_mul]
  refine integral_mono (hj.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (hi.const_mul _) fun z => ?_
  change k z^2 * (logDist k q z - logDist (hidden e k) (hidden e q) z) ≤ 12*β * k z^2
  rw [mul_comm (12*β)]
  apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
  unfold logDist
  linarith only [(hidden_log e hk hs z).1,(hidden_log e hq ht z).2]

theorem linkCost_ceiling (s : List (Edge R)) (e : Edge R) (hk : StrictAmp k)
    (hs : LinkStable β k) : linkCost k s e ≤ 12*β * costMass k := by
  have hp := last_pos (marginal_pos hk)
  have h := link_ceiling e (hide_positive s hk) (hide_positive s hp)
    (hide_stable s hk hs) (hide_stable s hp (marginal_stable hk hs))
  rw [all_mass] at h
  exact h

#print axioms hidden_log
#print axioms link_ceiling
#print axioms linkCost_ceiling
end
end GapChain.Thermal

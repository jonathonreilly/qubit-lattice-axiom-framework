import ShortSteps.Response

/-! Derivatives in the bare coupling on a fixed periodic Wilson lattice. -/

namespace GapChain.Thermal
open MeasureTheory Filter Set Wilson ShortSteps
open scoped ContDiff
noncomputable section

def integrand {s : Sides} (k : ℕ) (β : ℝ) (U : Config s) : ℝ :=
  density β U * (-action U)^k

def integralMoment (s : Sides) (k : ℕ) (β : ℝ) : ℝ :=
  ∫ U, integrand k β U ∂haar s

theorem moment_deriv (s : Sides) (k : ℕ) (β : ℝ) :
    HasDerivAt (integralMoment s k) (integralMoment s (k+1) β) β := by
  have hc (i : ℕ) (b : ℝ) : Continuous (integrand (s := s) i b) :=
    ((continuous_const.mul (continuous_action s)).rexp).mul ((continuous_action s).neg.pow i)
  have hi (b : ℝ) : Integrable (integrand k b) (haar s) :=
    (hc k b).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hd : Integrable (fun U => ‖integrand (k+1) (β-1) U‖) (haar s) :=
    (hc _ _).norm.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  apply (hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := integrand k) (F' := integrand (k+1))
    (Ioi_mem_nhds (by linarith : β-1 < β))
    (Eventually.of_forall fun b => (hi b).aestronglyMeasurable)
    (hi β) (hc _ _).aestronglyMeasurable _ hd _).2
  · filter_upwards with U
    intro b hb
    have ha : 0 ≤ action U := div_nonneg
      (Finset.sum_nonneg (fun p _ => sub_nonneg.mpr (halfTrace_le_one _))) (by norm_num)
    simp only [integrand, norm_mul, Real.norm_eq_abs, density, abs_of_pos (Real.exp_pos _)]
    exact mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr
      (mul_le_mul_of_nonneg_right (neg_le_neg (le_of_lt hb)) ha)) (abs_nonneg _)
  · filter_upwards with U
    intro b _
    have h := (((hasDerivAt_id' b).neg.mul_const (action U)).exp).mul_const ((-action U)^k)
    simpa only [integrand, density, pow_succ', Pi.neg_apply, neg_one_mul, mul_assoc] using h

theorem moment_smooth (s : Sides) (k : ℕ) : ContDiff ℝ ∞ (integralMoment s k) := by
  apply contDiff_infty.mpr
  intro m
  induction m generalizing k with
  | zero =>
    simp only [Nat.cast_zero, contDiff_zero]
    exact continuous_iff_continuousAt.mpr fun b => (moment_deriv s k b).continuousAt
  | succ m ih =>
    rw [Nat.cast_succ, contDiff_succ_iff_deriv]
    refine ⟨fun b => (moment_deriv s k b).differentiableAt, by simp, ?_⟩
    rw [show deriv (integralMoment s k) = integralMoment s (k+1) from
      funext fun b => (moment_deriv s k b).deriv]
    exact ih _

theorem log_smooth (s : Sides) : ContDiff ℝ ∞ (fun b => Real.log (partition b s)) := by
  have h : ContDiff ℝ ∞ (fun b => partition b s) := by
    have he : (fun b => partition b s) = integralMoment s 0 := by
      funext b
      simp [integralMoment, integrand, partition]
    rw [he]
    exact moment_smooth s 0
  exact h.log fun _ => (partition_pos _ _).ne'

theorem pressure_smooth (n : ℕ) : ContDiff ℝ ∞ (pressure n) :=
  (contDiff_const.mul (log_smooth (sides n (cube (2*n))))).sub
    (log_smooth (sides (2*n) (cube (2*n))))

#print axioms moment_deriv
#print axioms moment_smooth
#print axioms log_smooth
#print axioms pressure_smooth
end
end GapChain.Thermal

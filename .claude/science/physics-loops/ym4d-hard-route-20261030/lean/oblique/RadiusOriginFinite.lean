import RadiusOriginAnyClock

/-! At the physical time origin the measure need not have finite mass. Finiteness of the heat at all positive times controls each heat-weighted first moment. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Real
variable (μ : Weights)

def ready := ∀ t : ℝ, 0 < t → Integrable (fun x => exp (-t*energy x)) (original μ)

theorem first_price {t : ℝ} (a : 0 < t) (x : Base) :
    energy x * exp (-t*energy x) ≤ 1/(t/2) * exp (-(t/2)*energy x) := by
  let y := t/2*energy x
  have h : energy x * exp (-y) ≤ 1/(t/2) := by
    rw [exp_neg,← div_eq_mul_inv,div_le_div_iff₀ (exp_pos _) (half_pos a),one_mul,mul_comm]
    exact le_trans (by linarith : y ≤ y+1) (add_one_le_exp _)
  have k := mul_le_mul_of_nonneg_right h (exp_pos (-(t/2)*energy x)).le
  rwa [mul_assoc,← exp_add,show -y + -(t/2)*energy x = -t*energy x by unfold y; ring] at k

theorem first_ready (h : ready μ) (t : ℝ) (a : 0 < t) :
    Integrable (fun x => energy x * exp (-t*energy x)) (original μ) := by
  apply ((h _ (half_pos a)).const_mul (1/(t/2))).mono'
    (measurable_energy.mul (measurable_const.mul measurable_energy).exp).aestronglyMeasurable
  refine Eventually.of_forall fun x => ?_
  change ‖energy x * exp (-t*energy x)‖ ≤ _
  rw [Real.norm_of_nonneg (mul_nonneg (nn x) (exp_pos _).le)]
  exact first_price a x

def law (h : ready μ) : CurlRay.Spectrum Base where
  μ := original μ
  E := energy
  positive := nn
  finite := h
  first := first_ready μ h

theorem unshifted (h : ready μ) {t : ℝ} (a : 0 < t) :
    CurlRay.heat (law μ h) (log t) = signal μ t := by
  rw [CurlRay.heat,exp_log a]
  rfl

#print axioms first_price
#print axioms first_ready
#print axioms unshifted
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

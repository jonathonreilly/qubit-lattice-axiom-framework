import RecoverySix

/-! Differentiate a heat transform on the open half-line using
its first moment at half the time. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

theorem heat_deriv (S : CurlRay.Spectrum α) {t : ℝ} (ht : 0 < t) :
    HasDerivAt (fun u => CurlRay.heat S (log u)) (-CurlRay.moment S (log t)) t := by
  let F (u : ℝ) (z : α) := exp (-u * S.E z)
  let G (u : ℝ) (z : α) := -(S.E z * F u z)
  have m : ∀ᶠ u in 𝓝 t, AEStronglyMeasurable (F u) S.μ :=
    (lt_mem_nhds ht).mono fun u h => (S.finite u h).aestronglyMeasurable
  have a : Set.Ioi (t/2) ∈ 𝓝 t := Ioi_mem_nhds (by linarith)
  have b : ∀ᵐ z ∂S.μ, ∀ u ∈ Set.Ioi (t/2), ‖G u z‖ ≤ S.E z * F (t/2) z := by
    refine .of_forall fun z u hu => ?_
    have pos := S.positive z
    dsimp only [G,F]
    rw [norm_neg,Real.norm_eq_abs,abs_of_nonneg (mul_nonneg pos (exp_pos _).le)]
    exact mul_le_mul_of_nonneg_left
      (exp_monotone (mul_le_mul_of_nonneg_right (neg_le_neg (le_of_lt hu)) pos)) pos
  have d : ∀ᵐ z ∂S.μ, ∀ u ∈ Set.Ioi (t/2), HasDerivAt (fun r => F r z) (G u z) u := by
    refine .of_forall fun z u _ => ?_
    simpa [F,G,mul_comm] using (((hasDerivAt_id' u).neg.mul_const (S.E z)).exp)
  have h := (hasDerivAt_integral_of_dominated_loc_of_deriv_le
    a m (S.finite _ ht) (S.first _ ht).neg.aestronglyMeasurable b
    (S.first _ (half_pos ht)) d).2
  unfold CurlRay.moment
  rw [exp_log ht,← integral_neg]
  apply h.congr_of_eventuallyEq
  filter_upwards [lt_mem_nhds ht] with u hu
  simp only [CurlRay.heat,exp_log hu,F]

theorem V_deriv {t : ℝ} (ht : 0 < t) :
    HasDerivAt (fun u => (p.u u).V) (-(p.u t).D/t) t := by
  rw [p.derivative t ht,neg_div,mul_div_cancel_left₀ _ ht.ne']
  exact (heat_deriv p.law ht).congr_of_eventuallyEq
    ((lt_mem_nhds ht).mono fun u hu => p.heat u hu)

#print axioms heat_deriv
#print axioms V_deriv
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime

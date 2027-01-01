import RecoveryKernel

/-! Positive measures on (mass, scaled energy). Any common
heat weight is included in the measure. The measures for the
scalar and spin-two channels can be different. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

namespace ShellMass

structure Columns (B C : ℝ → ℝ) where
  μ : Measure Coord
  first : ∀ r, 0 < r → Integrable (mixed r) μ
  second : ∀ r, 0 < r → Integrable (pure r) μ
  left : ∀ r, 0 < r → (∫ z, mixed r z ∂μ) = r^4 * B r
  right : ∀ r, 0 < r → (∫ z, pure r z ∂μ) = r^2 * C r

variable {B C : ℝ → ℝ} (w : Columns B C)

theorem pure_nn (r : ℝ) (z : Coord) : 0 ≤ pure r z := by unfold pure; positivity

include w
theorem powers {r t : ℝ} (hr : 0 < r) (h : r ≤ t) :
    t^4*B t ≤ r^4*B r ∧ t^2*C t ≤ r^2*C r := by
  have ht := hr.trans_le h
  rw [← w.left t ht,← w.left r hr,← w.right t ht,← w.right r hr]
  exact ⟨integral_mono (w.first t ht) (w.first r hr) (fun z => (kernel_anti hr h z).1),
    integral_mono (w.second t ht) (w.second r hr) (fun z => (kernel_anti hr h z).2)⟩

theorem weighted_deriv {t : ℝ} (ht : 0 < t) :
    HasDerivAt (fun r => r^4 * B r) (-3*t * (t^2 * C t)) t := by
  let G (r : ℝ) (z : Coord) := -3*r * pure r z
  have m : ∀ᶠ r in 𝓝 t, AEStronglyMeasurable (mixed r) w.μ :=
    (lt_mem_nhds ht).mono fun r h => (w.first r h).aestronglyMeasurable
  have s : Set.Ioo (t/2) (2*t) ∈ 𝓝 t := Ioo_mem_nhds (by linarith) (by linarith)
  have b : ∀ᵐ z ∂w.μ, ∀ r ∈ Set.Ioo (t/2) (2*t), ‖G r z‖ ≤ 6*t * pure (t/2) z := by
    refine .of_forall fun z r hr => ?_
    have u := (half_pos ht).trans hr.1
    dsimp only [G]
    rw [Real.norm_eq_abs,abs_mul,abs_of_nonneg (pure_nn _ _),
      abs_of_nonpos (by linarith : -3*r ≤ 0)]
    exact mul_le_mul (by linarith [hr.2]) (kernel_anti (half_pos ht) hr.1.le z).2
      (pure_nn _ _) (by positivity)
  have d : ∀ᵐ z ∂w.μ, ∀ r ∈ Set.Ioo (t/2) (2*t), HasDerivAt (fun a => mixed a z) (G r z) r :=
    .of_forall fun z r _ => mixed_deriv z r
  have h := (hasDerivAt_integral_of_dominated_loc_of_deriv_le s m (w.first t ht)
    ((w.second t ht).const_mul (-3*t)).aestronglyMeasurable b
    ((w.second _ (half_pos ht)).const_mul (6*t)) d).2
  rw [← w.right t ht,← integral_const_mul]
  exact h.congr_of_eventuallyEq ((lt_mem_nhds ht).mono fun r hr => (w.left r hr).symm)

theorem unweighted {t : ℝ} (ht : 0 < t) :
    HasDerivAt B (-(4*B t+3*C t)/t) t := by
  have h := (weighted_deriv w ht).div ((hasDerivAt_id' t).fun_pow 4) (by positivity)
  have a : B =ᶠ[𝓝 t] ((fun r => r^4 * B r) / (fun r : ℝ => r^4)) :=
    (lt_mem_nhds ht).mono fun r hr => (mul_div_cancel_left₀ (B r) (pow_ne_zero 4 hr.ne')).symm
  convert h.congr_of_eventuallyEq a using 1 <;> try rfl
  simp only [Nat.cast_ofNat,Nat.reduceSub]
  field_simp
  ring

#print axioms powers
#print axioms weighted_deriv
#print axioms unweighted
end ShellMass
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime

import Thermal.RealPair

namespace GapChain.Thermal
open MeasureTheory Wilson Wilson.Assembly Kernel
open scoped InnerProductSpace
noncomputable section
variable {R : Box}

/-- A continuous positive trial density and the Rayleigh bound for
every multiplier odd under at least one spatial centre shift. -/
structure OddBound (β q : ℝ) (u : C(Slice R, ℝ)) : Prop where
  nonneg : ∀ x, 0 ≤ u x
  mass : 0 < ‖trial u‖^2
  lower : ∀ f : C(Slice R, ℝ),
    ‖transfer β R‖ * ‖trial (f*u)‖^2 ≤ form β (f^2*u) u
  upper : ∀ f : C(Slice R, ℝ), ∀ b, (∀ x, f (seam R b * x) = -f x) →
    form β (f*u) (f*u) ≤ q * ‖transfer β R‖ * ‖trial (f*u)‖^2

theorem odd_bound {β q : ℝ} (hb : 0 < β) (hR : R.Valid)
    (hq : 0 ≤ q) (hu : q < 1) (h : ∀ i, ((torusData β hb).spectrum R).ratio i ≤ q) :
    ∃ u : C(Slice R, ℝ), OddBound β q u := by
  have ht : 0 < ‖transfer β R‖ := norm_pos_iff.mpr (transfer_ne_zero β R)
  rw [torusData_spectrum β hb R hR] at h
  obtain ⟨hB,⟨t,he,hen⟩,_⟩ := (transfer_boxSpectrum β hb R hR).choose_spec
  obtain ⟨v,hv,heig,hc⟩ := slot_complement (transfer_compact β R)
    (transfer_positive hb.le R) hB he hen hq h
  obtain ⟨w,hw,hwv,hwa⟩ := smooth_vector hb.le v heig
  obtain ⟨u,hwu,hs,ha⟩ := average_vector hw hwa
  have hp (x) := (hw x).trans (hwu x)
  have hn : trial u ≠ 0 := by
    have hl : ‖(‖transfer β R‖:ℂ) • v‖ ≤ ‖trial u‖ := by
      apply Lp.norm_le_norm_of_ae_le
      filter_upwards [Lp.coeFn_smul (‖transfer β R‖:ℂ) v,hwv,
        (trial_lp u).coeFn_toLp] with x hx hy hz
      change trial u x = (u x:ℂ) at hz
      rw [hx,Pi.smul_apply,norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos ht,
        hz,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (hp x)]
      exact hy.trans (hwu x)
    rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos ht,hv,mul_one] at hl
    exact norm_pos_iff.mp (ht.trans_le hl)
  have hl := form_lower hp ha
  have hm : ‖transfer β R‖ * ‖trial u‖^2 ≤ (⟪trial u,transfer β R (trial u)⟫_ℂ).re := by
    rw [trial_pair,Complex.ofReal_re]
    simpa using hl 1
  refine ⟨u,hp,sq_pos_of_pos (norm_pos_iff.mpr hn),hl,fun f b hf => ?_⟩
  have ho : ⟪trial u,trial (f*u)⟫_ℂ = 0 := by
    rw [trial_inner,Complex.ofReal_eq_zero]
    apply integral_eq_zero_of_mul_left_eq_neg (g := seam R b)
    intro x
    simp only [ContinuousMap.mul_apply,hs,hf,neg_mul,mul_neg]
  have hh := complement_change ht hu hv heig hc hn hm _ ho
  rwa [trial_pair,Complex.ofReal_re] at hh

#print axioms odd_bound
end
end GapChain.Thermal

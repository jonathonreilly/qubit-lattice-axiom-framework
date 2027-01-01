import Thermal.OneRatio
import Thermal.RealPair

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
open scoped InnerProductSpace
noncomputable section
variable {R : Box}

def traceMoment := ∫ g, halfTrace g ^ 2 ∂linkHaar

theorem traceMoment_pos : 0 < traceMoment := by
  have h : Continuous fun g => halfTrace g ^ 2 := continuous_halfTrace.pow 2
  have he : halfTrace 1 = 1 := by
    change (1 : Matrix (Fin 2) (Fin 2) ℂ).trace.re / 2 = 1
    norm_num
  exact integral_pos_of_integrable_nonneg_nonzero (x := 1) h
    (h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (fun g => sq_nonneg _) (by simp [he])

theorem haar_variance (α : ℝ) (x : SU2) :
    traceMoment ≤ ∫ g, (halfTrace (g*x) - α)^2 ∂linkHaar := by
  have hx (g : SU2) : halfTrace (g*x) = halfTrace (x*g) :=
    congrArg (fun z : ℂ => z.re / 2) (Matrix.trace_mul_comm g.val x.val)
  simp_rw [hx]
  rw [integral_mul_left_eq_self (fun g => (halfTrace g - α)^2) x]
  have hi : Integrable halfTrace linkHaar :=
    continuous_halfTrace.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun g => halfTrace g ^ 2) linkHaar :=
    (continuous_halfTrace.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hz : (∫ g, halfTrace g ∂linkHaar) = 0 :=
    integral_eq_zero_of_mul_left_eq_neg halfTrace_centerMinus
  have he (g : SU2) : (halfTrace g - α)^2 = halfTrace g^2 - 2*α*halfTrace g + α^2 := by ring
  simp_rw [he]
  have hi' : Integrable (fun g => 2*α*halfTrace g) linkHaar := hi.const_mul _
  have hk : Integrable (fun g => halfTrace g^2 - 2*α*halfTrace g) linkHaar := hj.sub hi'
  rw [integral_add hk (integrable_const _),
    integral_sub hj hi',integral_const_mul,hz,mul_zero,sub_zero]
  exact le_add_of_nonneg_right (integral_nonneg fun g => sq_nonneg _)

theorem ae_top {β : ℝ} {u : C(Slice R, ℝ)}
    (hm : ‖transfer β R‖ * ‖trial u‖^2 ≤ form β u u) :
    ∀ᵐ x ∂sliceHaar R, ‖transfer β R‖ * u x =
      ∫ y, transferKernel β R (x,y) * u y ∂sliceHaar R := by
  have he : transfer β R (trial u) = (‖transfer β R‖:ℂ) • trial u := by
    apply saturate
    rwa [trial_pair,Complex.ofReal_re]
  have hh := transfer_apply β R (trial u)
  rw [he] at hh
  have hu : ∀ᵐ x ∂sliceHaar R, trial u x = (u x:ℂ) := (trial_lp u).coeFn_toLp
  filter_upwards [hh,hu,Lp.coeFn_smul (‖transfer β R‖:ℂ) (trial u)] with x hx hx' hs
  rw [hs,Pi.smul_apply,hx',smul_eq_mul] at hx
  apply Complex.ofReal_injective
  rw [Complex.ofReal_mul,hx,← integral_complex_ofReal]
  apply integral_congr_ae
  filter_upwards [hu] with y hy
  rw [hy,Complex.ofReal_mul]

theorem top_single {β : ℝ} (hb : 0 ≤ β) {u : C(Slice R, ℝ)}
    (hp : ∀ x, 0 ≤ u x) (hm : ‖transfer β R‖ * ‖trial u‖^2 ≤ form β u u)
    (e : Edge R) (g : SU2) :
    ∀ᵐ x ∂sliceHaar R, Real.exp (-6*β) * u x ≤ u (rotateLink e g * x) := by
  have he := ae_top hm
  have hi (z : Slice R) : Integrable (fun y => transferKernel β R (z,y) * u y) (sliceHaar R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  filter_upwards [he,(measurePreserving_mul_left (sliceHaar R) (rotateLink e g)).quasiMeasurePreserving.ae he]
    with x hx hy
  apply le_of_mul_le_mul_left _ (norm_pos_iff.mpr (transfer_ne_zero β R))
  rw [mul_left_comm,hx,hy,← integral_const_mul]
  refine integral_mono ((hi _).const_mul _) (hi _) fun y => ?_
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right (kernel_single hb e (rotate_apply e g x) y) (hp y)

#print axioms traceMoment_pos
#print axioms haar_variance
#print axioms ae_top
#print axioms top_single
end
end GapChain.Thermal

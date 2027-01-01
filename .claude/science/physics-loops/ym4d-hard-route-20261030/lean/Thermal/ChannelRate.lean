import Thermal.ChannelMotion

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 1000000
open Filter Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice

theorem channel_step_rate {β t : ℝ} {V : ℕ} (hv : 2 ≤ V) (ht : 0 < t)
    (h : ChannelStepBound β V (Real.exp (-t))) : Radial β V (Real.exp t) := by
  have hr := Real.exp_pos t
  have hl := Real.one_lt_exp_iff.mpr ht
  have hf := channel_step_floor hv (Real.exp_pos _)
    (Real.exp_le_one_iff.mpr (by linarith)) h
  rw [Real.exp_neg,show (1-(Real.exp t)⁻¹)/(1+(Real.exp t)⁻¹) =
    (Real.exp t-1)/(Real.exp t+1) by field_simp] at hf
  intro b a n P Q hs
  have hh := hf b a n P Q hs
  rw [div_pow,div_mul_eq_mul_div,div_le_iff₀ (by positivity),mul_comm (channelForm _ Q Q)] at hh
  exact sub_nonneg.mpr hh

theorem channel_poincare_rate {β t : ℝ} {V : ℕ} (hv : 2 ≤ V) (ht : 0 < t)
    (h : ChannelPoincare β V (Real.exp (2*t) - 1)) : Radial β V (Real.exp t) := by
  apply channel_step_rate hv ht
  refine channel_poincare hv (sub_nonneg.mpr (Real.one_le_exp_iff.mpr (by positivity))) ?_ h
  rw [show 1 + (Real.exp (2*t)-1) = Real.exp (2*t) by ring,sq,← Real.exp_add,← Real.exp_add,
    show 2*t+(-t + -t) = 0 by ring,Real.exp_zero]

def ChannelMotionAt (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) (j : ℕ) :=
  ∀ᶠ v in atTop, ChannelPoincare (betaAt L M (K j) g₀)
    (volumeSide L (K j) v) (Real.exp (2*(m * mesh L K j)) - 1)

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem channel_motion_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, ChannelMotionAt L M g₀ K m j) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  refine channel_gap hL h hm (hp.mono fun j hj => ?_)
  have hl : 0 < L := by have := hL.2; omega
  have grow := volumeSide_tendsto (L := L) (by have := hL.2; omega) (K j : ℕ)
  filter_upwards [grow (eventually_ge_atTop 2),hj] with v hv hh
  exact channel_poincare_rate hv (mul_pos hm (mesh_pos hl K j)) hh

#print axioms channel_step_rate
#print axioms channel_poincare_rate
#print axioms channel_motion_gap
end
end GapChain.Thermal

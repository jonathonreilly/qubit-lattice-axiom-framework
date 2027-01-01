import ArmIsolated
import WilsonShearProbeGap

/-! Dropping the final subtraction gives a test on one moving
dyadic lag. An energy threshold for the measured law gives
convergence to zero even with the tenth power. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Real Topology
variable (L : Mesh) (X : Block L)

def OneLag : Prop := ∃ C : ℝ, ∃ᶠ j : ℕ in atTop, ∃ᶠ n in atTop,
    R j^10 * lag L X n (2^j) ≤ C * lag L X n 1

theorem one_suffices (h : OneLag L X) : Isolated L X := by
  obtain ⟨C,b⟩ := h
  refine ⟨C,b.mono fun j hj => ?_⟩
  refine (hj.and_eventually (Probe.positive L X (j+5*j))).mono fun n hn => ?_
  refine le_trans ?_ hn.1
  rw [isolatedCost,Recovery.difference]
  have u := mul_nonneg (show 0 ≤ R j ^ 10 * R (5*j) ^ 6 by positivity) hn.2
  rw [at_scale L X n (j+5*j)]
  linarith only [u]

theorem cooling {δ : ℝ} (hd : 0 < δ)
    (edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z)
    {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ j : ℕ in atTop, R j ^ 10 * (p.u (R j)).V < ε := by
  by_cases live : p.law.μ = 0
  · refine .of_forall fun j => ?_
    rw [p.heat _ (R_pos _),CurlRay.heat,live,integral_zero_measure,mul_zero]
    exact he
  have u : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have d := half_pos hd
  have z := ((Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 10).comp
    (u.const_mul_atTop d)).mul_const ((p.u 1).V / (δ/2)^10)
  rw [zero_mul] at z
  filter_upwards [z.eventually (gt_mem_nhds he),u.eventually_ge_atTop 2] with j h hj
  have hr : 0 < R j/2 := by linarith
  have a := rate (atZero p) live edge hr
  rw [show 2*(R j/2) = R j by ring,zero_value _ (R_pos _),zero_value _ hr,
    show -(R j/2)*δ = -(δ/2*R j) by ring] at a
  have v := a.trans (mul_le_mul_of_nonneg_left (reserve p (by linarith)) (exp_pos _).le)
  refine (mul_le_mul_of_nonneg_left v (by positivity : 0 ≤ R j ^ 10)).trans_lt ?_
  refine lt_of_eq_of_lt ?_ h
  simp only [Function.comp_apply]
  field_simp

#print axioms one_suffices
#print axioms cooling
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward

import RadiusPinMass

/-! Convert the uniform escape probability to a quadratic bound for the coefficient detected by the two-link difference. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

variable (hn : 5 ≤ N) (bp : 0 ≤ β)
include hn bp

theorem unit_cost (F : Obs G N) (h : tracks F 1) :
    Noise.floorCost ≤ (max 1 β)^2 * Q β F := by
  let L := max 1 β
  let Y := fun U => L * |F U|
  let μ := law G N β
  have a : 1 ≤ 100000000000 * μ.real {U | 1/3840 ≤ Y U} := probability β hn bp F h
  have i : Integrable (fun U => Y U ^ 2) μ :=
    ((continuous_const.mul F.continuous.abs).pow 2).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have b := mul_meas_ge_le_integral_of_nonneg
    (ae_of_all _ (fun U => sq_nonneg _)) i ((1/3840)^2)
  have k : μ.real {U | 1/3840 ≤ Y U} ≤ μ.real {U | (1/3840)^2 ≤ Y U ^ 2} :=
    measureReal_mono (fun _ h => pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1/3840) h 2)
  have e : (∫ U, Y U ^ 2 ∂μ) = (max 1 β)^2 * Q β F := by
    simp only [Y,mul_pow,sq_abs]
    rw [integral_const_mul]
    simp only [sq]
    rfl
  rw [e] at b
  unfold Noise.floorCost
  exact le_trans (by linarith only [a,k]) b

theorem coefficient_cost {F : Obs G N} {a : ℝ} (h : tracks F a) :
    Noise.floorCost * a^2 ≤ (max 1 β)^2 * Q β F := by
  by_cases z : a = 0
  · rw [z,zero_pow (by decide : 2 ≠ 0),mul_zero]
    exact mul_nonneg (sq_nonneg _) (nonneg _ _)
  have e : tracks (a⁻¹ • F) 1 := by
    intro U p q
    rw [one_mul]
    have k := h U p q
    simp only [change,Noise.delta,ContinuousMap.smul_apply,smul_eq_mul] at k ⊢
    field_simp
    linarith only [k]
  have t := unit_cost β hn bp _ e
  rw [scaleQ,inv_pow] at t
  apply (mul_le_mul_of_nonneg_right t (sq_nonneg a)).trans_eq
  field_simp

#print axioms unit_cost
#print axioms coefficient_cost
end Pin
end ObliqueWilson.Time.Staple.Radius

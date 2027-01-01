import RadiusGaugeRatio
import FacePrice
import WilsonTimeFace

/-! An absolute mean action bound at every coupling with β/2 ≤ 2^N, from the pressure ratio. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

theorem ratio (N : ℕ) [NeZero N] (bp : 0 ≤ β) (side : β/2 ≤ 2^N) :
    Pressure.partition G N (β/2) ≤ Real.exp (3500*(N:ℝ)^4) * Pressure.partition G N β := by
  have m : 1 ≤ (N:ℝ) := by exact_mod_cast NeZero.pos N
  have h := log_ratio β N bp N side
  have a : Real.log (Pressure.partition G N (β/2)) ≤
      3500*(N:ℝ)^4 + Real.log (Pressure.partition G N β) := by
    linarith only [h,pow_le_pow_right₀ m (by decide : 3 ≤ 4)]
  have b := Real.exp_le_exp.mpr a
  rwa [Real.exp_log (pos_partition _ _),Real.exp_add,Real.exp_log (pos_partition _ _)] at b

theorem action_mean (N : ℕ) [NeZero N] (bp : 0 ≤ β) (side : β/2 ≤ 2^N) :
    β * Pressure.mean G N β ≤ 7000 * (N:ℝ)^4 := by
  let S (U : Field G N) := action G U
  have i (b : ℝ) : Integrable (weight b) (base G N) :=
    (weight_cont ct b).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j : Integrable (fun U => S U * weight β U) (base G N) :=
    ((Pressure.act_cont ct).mul (weight_cont ct β)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have e (x : Field G N) : Real.exp (-β*S x/2) = weight (β/2) x := by
    unfold weight S
    congr 1
    ring
  have h := FacePrice.entropy (base G N) S β (3500*(N:ℝ)^4) (i β)
    (by simp only [e]; exact i _) j (by simp only [e]; exact ratio β N bp side)
  change β/2 * (∫ U, S U * weight β U ∂base G N) ≤
    _ * Pressure.partition G N β at h
  simp_rw [mul_comm (S _)] at h
  unfold Pressure.mean
  rw [law_int ct,← mul_div_assoc]
  apply (div_le_iff₀ (pos_partition β N)).mpr
  change β * (∫ U, weight β U * S U ∂base G N) ≤ _ * Pressure.partition G N β
  linarith only [h]

#print axioms ratio
#print axioms action_mean
end Line
end ObliqueWilson.Time.Staple.Radius

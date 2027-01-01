import RadiusTailCap

/-! Integrate the nonnegative clipped pairing on the intersection of the prediction error and central events. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

theorem response_pair (F P : Obs G N) {b r a : ℝ}
    (ha : 1/3840 * |a| ≤ max 1 β * r)
    (hp : 1/200000000000 ≤ (law G N β).real (inside β F P b r a)) :
    Noise.floorCost/2 * a^2 ≤
      (max 1 β)^2 * bil β (F-P) (limited b r F - limited b r P) := by
  let μ := law G N β
  let L := max 1 β
  let H := limited b r F - limited b r P
  let Y (U : Field G N) := L^2 * ((F U-P U)*H U)
  let t := (1/3840 * |a|)^2
  have i : Integrable Y μ := (mul_int μ (F-P) H).const_mul (L^2)
  have z (U : Field G N) : 0 ≤ Y U := mul_nonneg (sq_nonneg L) (cap_sign b r (F U) (P U))
  have k := mul_meas_ge_le_integral_of_nonneg (ae_of_all _ z) i t
  have d : 1/200000000000 ≤ μ.real {U | t ≤ Y U} := by
    apply hp.trans
    refine measureReal_mono ?_
    intro U h
    exact cap_product (by positivity : 0 ≤ max 1 β) (by positivity) h.1 ha h.2
  have e : (∫ U, Y U ∂μ) = L^2 * bil β (F-P) H := by
    unfold Y
    rw [integral_const_mul,Columns.sym]
    rfl
  rw [e] at k
  apply le_trans _ k
  have q := mul_le_mul_of_nonneg_left d (show 0 ≤ t from sq_nonneg _)
  unfold Noise.floorCost
  unfold t at q ⊢
  rw [mul_pow,sq_abs] at q ⊢
  linarith only [q]

theorem one_pair (i : Site N) (F : Obs G N) (b r : ℝ) :
    bil β (diff β i F) (limited b r F - limited b r (prediction β i F)) =
    bil β (diff β i F) (limited b r F) := by
  have h : blind i (limited b r (prediction β i F)) :=
    fun U V hv => congrArg (limitValue b r) (predicted_blind β i F U V hv)
  rw [map_sub,proj_off β i F h,sub_zero]

#print axioms response_pair
#print axioms one_pair
end Pin
end ObliqueWilson.Time.Staple.Radius

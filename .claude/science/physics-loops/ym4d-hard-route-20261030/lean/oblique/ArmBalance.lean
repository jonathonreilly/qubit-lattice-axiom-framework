import ArmProfile

/-! Balance the old contributions against a single signed pair
at heights i and 6i. Here YU = X², K is an earlier radius
and X⁶ is the far endpoint. -/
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

variable {K X Y U c C h v : ℝ}

theorem middle (hk : 0 < K) (hy : 0 < Y) (hu : 1 ≤ U)
    (hc : 0 < c) (balance : Y*U = X^2) (ky : K ≤ Y)
    (old : v ≤ c / U^2) (late : X ≤ K → X^4 * v ≤ C) (cap : C ≤ U^2 * c) :
    K^4 * v ≤ Y^2 * c := by
  have u : 0 < U := by linarith
  have e : X^4 = Y^2 * U^2 := by rw [← mul_pow,balance]; ring
  rcases le_total K X with k|k
  · refine (mul_le_mul_of_nonneg_left old (by positivity : 0 ≤ K^4)).trans ?_
    refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hk.le k 4)
      (by positivity : 0 ≤ c / U^2)).trans ?_
    rw [e,mul_assoc,mul_div_cancel₀ _ (by positivity)]
  have z : Y^2 * v ≤ c := by
    apply le_of_mul_le_mul_left _ (show 0 < U^2 by positivity)
    rw [← mul_assoc,mul_comm (U^2),← e]
    exact (late k).trans cap
  have a : v ≤ c / Y^2 := (le_div_iff₀ (by positivity)).mpr (by rwa [mul_comm])
  refine (mul_le_mul_of_nonneg_left a (by positivity : 0 ≤ K^4)).trans ?_
  refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hk.le ky 4)
    (by positivity : 0 ≤ c / Y^2)).trans ?_
  rw [show Y^4 = Y^2*Y^2 by ring,mul_assoc,mul_div_cancel₀ _ (by positivity)]

theorem endpoint (hk : 0 < K) (hx : 0 < X) (hy : 0 < Y) (hu : 1 ≤ U)
    (hc : 0 < c) (balance : Y*U = X^2) (ky : K ≤ Y) (cap : h ≤ U^2*c) :
    K^4 * (K / X^6 * h) ≤ Y^2 * c := by
  have u : 0 < U := by linarith
  have a : h ≤ U^3*c := cap.trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_right₀ hu (by decide)) hc.le)
  calc
    _ ≤ K^4 * (K / X^6 * (U^3*c)) := by gcongr
    _ ≤ Y^4 * (Y / X^6 * (U^3*c)) := by gcongr
    _ = Y^2 * c := by
      rw [show X^6 = Y^3*U^3 by rw [← mul_pow,balance]; ring]
      field_simp

#print axioms middle
#print axioms endpoint
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward

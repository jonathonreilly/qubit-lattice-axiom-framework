import ArmTrial

/-! Irrespective of matching, a successful upper trial must pay
on every intervening pair of cuts up to the reference distance.
The obstruction is quantitative when the reference is positive. -/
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

variable (L : Mesh)

theorem multiplier_grows (r : ℕ) : Tendsto (multiplier r) atTop atTop := by
  have u : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  refine tendsto_atTop.2 fun c => ?_
  filter_upwards [u.eventually_ge_atTop c] with j hj
  have z : 1 ≤ R j := one_le_pow₀ (by norm_num)
  refine hj.trans ((le_self_pow₀ z (by decide : (8:ℕ) ≠ 0)).trans ?_)
  exact le_mul_of_one_le_left (by positivity) (one_le_pow₀ (by norm_num))

theorem range_required (r : ℕ) (C : ℝ) :
    ∀ᶠ j in atTop, ∀ᶠ n in atTop,
      ∀ A : Slab (side L n), A.a = 5 → A.opposed →
      ∀ v : Site (side L n) → Obs G (side L n),
        Centered (L.β n) (Information.both A) v →
        multiplier r j * Q (L.β n) (placedStress L n j - ∑ x, v x) ≤ C * readings L n 0 →
        ∀ t, 4 ≤ t → t ≤ step L n →
          readings L n 0 ≤ 64 * Q (L.β n)
            (onCut (Information.both A) (shiftCut L n j t) v) := by
  filter_upwards [(multiplier_grows r).eventually_ge_atTop (2*C)] with j hj
  filter_upwards [room_all L (j+1)] with n h
  intro A l o v c b t lo hi
  refine extent L (m:=j) h A l o v c ?_ lo hi
  have w := readings_nn L h (Nat.zero_le _)
  have a : 0 < multiplier r j := by have := R_pos j; unfold multiplier; positivity
  apply le_of_mul_le_mul_left _ a
  linarith only [b,mul_le_mul_of_nonneg_right hj w,mul_nonneg a.le w]

#print axioms multiplier_grows
#print axioms range_required
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward

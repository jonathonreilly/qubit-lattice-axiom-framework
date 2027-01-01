import RadiusFarPrice

/-! Absorb the size of the lattice using half the available distance. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


theorem long_half : Tendsto (fun n => L.B n / 2) atTop atTop := by
  refine tendsto_atTop_mono' _ ?_ (Mixing.long L)
  filter_upwards [room_mul L 2] with n h
  omega

theorem volume_small {δ : ℝ} (d : 0 < δ) : ∀ᶠ n in atTop,
    16 * (side L n:ℝ)^4 < δ * (2:ℝ)^(L.B n / 2) := by
  have t := (tendsto_pow_const_div_const_pow_of_one_lt 4
    (by norm_num : (1:ℝ) < 2)).comp (long_half L)
  filter_upwards [t.eventually (gt_mem_nhds (show 0 < δ/(16*8^4) by positivity)),
    (long_half L).eventually_ge_atTop 1] with n h a
  let j := L.B n / 2
  have e : side L n ≤ 8*j := by unfold side j; omega
  have u : (side L n:ℝ) ≤ 8*(j:ℝ) := by exact_mod_cast e
  have v := pow_le_pow_left₀ (by positivity) u 4
  change (j:ℝ)^4 / (2:ℝ)^j < δ/(16*8^4) at h
  rw [div_lt_div_iff₀ (by positivity) (by positivity)] at h
  change 16 * (side L n:ℝ)^4 < δ * 2^j
  linarith only [h,v]

theorem deep {δ : ℝ} (d : 0 < δ) (K : ℕ) : ∀ᶠ n in atTop, ∀ q : ℝ, 2 ≤ q →
    16 * (side L n:ℝ)^4 * q^(K*step L n) < δ * q^(L.B n-2*step L n) := by
  filter_upwards [volume_small L d,room_mul L (2*(K+2))] with n h u
  intro q hq
  have qp : 1 ≤ q := by linarith only [hq]
  have z := pow_le_pow_left₀ (by norm_num) hq (L.B n / 2)
  have w := h.trans_le (mul_le_mul_of_nonneg_left z d.le)
  refine (mul_lt_mul_of_pos_right w (pow_pos (zero_lt_one.trans_le qp) _)).trans_le ?_
  rw [mul_assoc,← pow_add]
  rw [mul_assoc,add_mul] at u
  exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ qp (by omega)) d.le

#print axioms long_half
#print axioms volume_small
#print axioms deep
end Averages
end ObliqueWilson.Time.Staple.Radius

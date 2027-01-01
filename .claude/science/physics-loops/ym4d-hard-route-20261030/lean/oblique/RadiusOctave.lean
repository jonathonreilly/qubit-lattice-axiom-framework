import RadiusBand

/-! A comparison between two trapezoids on the same box.
The long one covers a factor of two in distance. Its left
and right endpoints are consecutive dyadic lags. -/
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


def mean (j n : ℕ) := trapezoid L n (height L n j) (height L n j)

def Pass (r : ℕ) : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∃ᶠ j in atTop, ∃ᶠ n in atTop,
    multiplier r j * mean L j n ≤ C * mean L 0 n

theorem ends (j : ℕ) : ∀ᶠ n in atTop,
    lag L (twin L) n (2^(j+1)) ≤ 4 * mean L j n ∧
    4 * mean L j n ≤ lag L (twin L) n (2^j) := by
  filter_upwards [room_all L (j+1),large_step L] with n h s
  have lo : 8 ≤ height L n j := s.trans (Nat.le_mul_of_pos_left _ (by positivity))
  have hi := h.2 (j+1) le_rfl
  have e : height L n (j+1) = height L n j + height L n j := by
    unfold Shear.Probe.height
    rw [pow_succ]
    ring
  obtain ⟨a,b⟩ := bracket L (n:=n) (by omega : 5 ≤ height L n j) le_rfl
    (by omega : 0 < height L n j) e.ge (by omega)
  change lag L (twin L) n (2^(j+1)) / 4 ≤ mean L j n at a
  change mean L j n ≤ lag L (twin L) n (2^j) / 4 at b
  constructor <;> linarith only [a,b]

theorem factor (r j : ℕ) (hr : 1 ≤ r) :
    multiplier r (j+1) ≤ 1024 * multiplier r j := by
  have f : (j+1)/r ≤ j/r+1 := by
    have t := Nat.mod_lt j hr
    have a := Nat.mod_add_div j r
    apply Nat.le_of_lt_succ
    rw [Nat.div_lt_iff_lt_mul hr]
    rw [Nat.succ_mul,Nat.add_mul,mul_comm (j/r)]
    omega
  have b := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 4) f
  rw [pow_succ] at b
  rw [multiplier,multiplier,R_succ,mul_pow]
  linarith only [mul_le_mul_of_nonneg_right b (pow_nonneg (R_pos j).le 8)]

#print axioms ends
#print axioms factor
end Averages
end ObliqueWilson.Time.Staple.Radius

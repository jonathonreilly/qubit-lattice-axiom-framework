import RadiusClock

/-! Translate the two strict inequalities to the original clover.
Keep the estimates in raw units, even when the normalization varies. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace CloverPath
open Sweep

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


variable {B s a b t r j y i m : ℕ} {δ q ε : ℝ}
def signal (N : ℕ) [NeZero N] (r : ℕ) := V β (clover N) (2*r)

structure Flat (N : ℕ) [NeZero N] (B s t : ℕ) (q δ : ℝ) : Prop where
  lo : 4 ≤ t
  room : 4*(t+s)+6 ≤ B
  reference : 0 < δ
  above : δ < signal β N (t+s)
  near : q * signal β N t < signal β N (t+s)
  far : 4 * signal β N (2*(t+s)) < signal β N (t+s)

def start (n j : ℕ) := (2^j-1) * Shear.Probe.step L n
def floorAt (n j : ℕ) := unitLag L n (Shear.Probe.step L n) / R j^10

theorem plateau (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
    (live : ∀ x, 0 < x → 0 < (p.u x).V) (pos : 0 < q) (lt : q < 1)
    (fail : ¬ OneLag L (Circle.localBlock L)) :
    ∀ᶠ j : ℕ in atTop, ∀ᶠ n in atTop,
      Flat (L.β n) (side L n) (L.B n+1) (Shear.Probe.step L n) (start L n j) q
        (floorAt L n j) := by
  obtain ⟨_,_,h⟩ := two_readings L p g ok (live _ one_pos)
  filter_upwards [before L q pos lt fail,eventually_ge_atTop 1] with j hq hj
  have w : 2 ≤ (2:ℕ)^j := by simpa using
    (Nat.pow_le_pow_right (show 0 < 2 by decide) hj)
  filter_upwards [hq,h,room_all L (j+1),pin p L g ok (live _ one_pos) j
    (live _ (R_pos j))] with n k d f u
  have a : 4 ≤ start L n j := f.1.trans (Nat.le_mul_of_pos_left _ (by omega))
  have e : start L n j + Shear.Probe.step L n = height L n j := by
    rw [start,← Nat.succ_mul,Nat.succ_eq_add_one,Nat.sub_add_cancel (by omega : 1 ≤ (2:ℕ)^j)]
    rfl
  have l := f.2 (j+1) le_rfl
  rw [show height L n (j+1) = 2 * height L n j by
    unfold Shear.Probe.height; rw [pow_succ',mul_assoc]] at l
  have z := R_pos j
  have c := k.1
  have b := k.2
  rw [mass,tick,tick,one_mul,mul_left_comm (R j^10)] at c
  rw [mass,tick,tick,mul_left_comm q] at b
  refine ⟨a,by omega,div_pos d.2.1 (by positivity),?_,?_,?_⟩
  · rw [e,floorAt,div_lt_iff₀ (by positivity),mul_comm]
    exact lt_of_mul_lt_mul_left c (sq_nonneg _)
  · rw [e]
    exact lt_of_mul_lt_mul_left b (sq_nonneg _)
  · rw [e]
    exact u

#print axioms plateau
end CloverPath
end ObliqueWilson.Time.Staple.Radius

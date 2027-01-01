import RadiusNoiseLine
import ArmEarlyIntegral

/-! Back up by the polynomial offset in the actual clock of a short row. The offset may change with the row index. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


def back (l : ℕ → ℕ) (k i n : ℕ) :=
  step L n - Earlier.offset k i * l n

variable {l : ℕ → ℕ} {k i : ℕ}
theorem spent (h : Located L l (tick (k+i))) :
    Located L (fun n => Earlier.offset k i * l n) (1 - tick k) := by
  unfold Located at h ⊢
  rw [← Earlier.clock k i]
  exact (h.const_mul _).congr' (.of_forall fun n => by dsimp; push_cast; ring)

theorem affordable (h : Located L l (tick (k+i))) :
    ∀ᶠ n in atTop, Earlier.offset k i * l n < step L n :=
  order L (spent L h) (anchor L) (sub_lt_self _ (Earlier.tick_pos _))

theorem back_clock (h : Located L l (tick (k+i))) :
    Located L (back L l k i) (tick k) := by
  have a := spent L h
  have b := anchor L
  unfold Located at a b ⊢
  have t := b.sub a
  rw [sub_sub_cancel] at t
  apply t.congr'
  filter_upwards [affordable L h] with n hn
  dsimp only [back]
  rw [Nat.cast_sub hn.le]
  ring

#print axioms spent
#print axioms affordable
#print axioms back_clock
end Drift
end ObliqueWilson.Time.Staple.Radius

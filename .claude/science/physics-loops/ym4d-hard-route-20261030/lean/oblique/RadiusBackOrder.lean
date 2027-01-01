import RadiusBackClock

/-! A finite one-sided polynomial estimate at the earlier tick, with no divisibility relation between mesh distances. -/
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


variable {l : ℕ → ℕ} {k i : ℕ}

theorem back_order (h : Located L l (tick (k+i))) :
    ∀ᶠ n in atTop, Earlier.collect (Earlier.offset k i) i (row L X l n) ≤
      atHeight L X n (back L l k i n) := by
  have fit := fitting L X (Averages.shift L h (Earlier.lengthAt i))
  filter_upwards [fit,large_step L,Averages.fit L (back_clock L h) (Earlier.tick_pos k),
    affordable L h] with n a b c e
  let r := back L l k i n
  have small : 4 ≤ r := by have := c.1; unfold r; omega
  have paid : r + Earlier.offset k i * l n = step L n := Nat.sub_add_cancel e.le
  have room : r + (Earlier.offset k i + Earlier.lengthAt i) * l n + X.depth n + 4 ≤ L.B n+1 := by
    rw [add_mul,← add_assoc,paid]
    omega
  have t := Earlier.apply_order _ _ _
    (Moments.predicted L X small room)
  have w : (fun s => Moments.row L X n r (l n) (2*Earlier.offset k i + 2*s)) =
      row L X l n := by
    funext s
    rw [row,Moments.row,Moments.row,← paid]
    exact congrArg (Shear.Probe.pair _ _ _) (by ring)
  rw [w] at t
  simpa only [atHeight,Moments.row,zero_mul,add_zero,two_mul] using t

theorem size_back (k i : ℕ) : Earlier.lengthAt i ≤ count (k+i) 1 := by
  have a := Nat.lt_two_pow_self (n:=k+i)
  have b : (2:ℕ)^(k+i) ≤ ((2:ℕ)^(k+i))^3 :=
    le_self_pow₀ (one_le_pow₀ (by decide)) (by decide)
  unfold Earlier.lengthAt count
  omega

#print axioms back_order
#print axioms size_back
end Drift
end ObliqueWilson.Time.Staple.Radius

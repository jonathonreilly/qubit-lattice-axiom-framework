import RadiusModulus

/-! Comparison of integer clocks by their physical limits.
No rate for the mesh convergence is imposed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


variable {a b : ℕ → ℕ} {v : ℝ} {j k : ℕ}

def Located (a : ℕ → ℕ) (v : ℝ) :=
  Tendsto (fun n => L.a n * (2*(a n:ℝ))) atTop (𝓝 v)

theorem anchor : Located L (step L) 1 := by
  simpa only [Located,Shear.Probe.height,R,pow_zero,one_mul] using physical L 0

theorem units (k : ℕ) : Located L (fun n => k*step L n) k := by
  have h := (show Tendsto _ _ _ from anchor L).const_mul (k:ℝ)
  rw [mul_one] at h
  apply h.congr'
  exact .of_forall fun n => by dsimp; push_cast; ring

theorem order {u : ℝ} (ha : Located L a u) (hb : Located L b v) (lt : u < v) :
    ∀ᶠ n in atTop, a n < b n := by
  unfold Located at ha hb
  filter_upwards [ha.eventually_lt hb lt] with n h
  exact_mod_cast lt_of_mul_lt_mul_left (lt_of_mul_lt_mul_left h (L.pos n).le)
    (by norm_num : (0:ℝ) ≤ 2)

theorem fitting (ha : Located L a v) :
    ∀ᶠ n in atTop, a n + step L n + X.depth n ≤ L.B n+1 := by
  obtain ⟨k,hk⟩ := exists_nat_gt v
  filter_upwards [order L ha (units L k) hk,fits_lag L X k] with n u r
  unfold Shear.Probe.room at r
  rw [Nat.add_mul,one_mul] at r
  omega

theorem apart (ha : Located L a v) (hb : Located L b v) (hv : 1 < v) (m : ℕ) :
    ∀ᶠ n in atTop, a n ≤ b n → step L n + 2^m*(b n - a n) ≤ b n := by
  have hs := anchor L
  unfold Located at ha hb hs
  have e : 1 + (↑((2:ℕ)^m):ℝ) * v < v + (↑((2:ℕ)^m):ℝ) * v := by linarith
  filter_upwards [(hs.add (hb.const_mul _)).eventually_lt (hb.add (ha.const_mul _)) e] with n h
  intro ab
  have u : step L n + 2^m*b n < b n + 2^m*a n := by
    apply Nat.cast_lt (α:=ℝ) |>.mp
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ L.a n * 2 by have := L.pos n; positivity)
    simp only [Nat.cast_add,Nat.cast_mul]
    linarith only [h]
  rw [Nat.mul_sub]
  have := Nat.mul_le_mul_left (2^m) ab
  omega

#print axioms anchor
#print axioms units
#print axioms order
#print axioms fitting
#print axioms apart
end Drift
end ObliqueWilson.Time.Staple.Radius

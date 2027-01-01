import ArmWeighted

/-! Integer rounding for the observation scale. The rounding
changes the weight by less than a factor of four. -/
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

def index (r i : ℕ) := i + i/r

def payment (r i : ℕ) := 4^(index r i) * profile p i

theorem old_index {r i k s a : ℕ} (hr : 1 ≤ r) (ki : k ≤ i)
    (e : s+a = index r i) : r*k+k ≤ r*s + (r*a+r) := by
  have m := congrArg (r * ·) e
  rw [index,Nat.mul_add,Nat.mul_add] at m
  have w := Nat.div_add_mod i r
  have v := Nat.mod_lt i hr
  have u := Nat.mul_le_mul_left r ki
  omega

theorem earlier {d k i s a r : ℕ} (hr : 1 ≤ r) (dk : d ≤ k) (ki : k ≤ i)
    (e : s+a = index r i) {c : ℝ} (w : 4^(r*a+r)*profile p d ≤ c) :
    4^(r*k+k) * profile p k ≤ 4^(r*s) * c := by
  calc
    _ ≤ 4^(r*s + (r*a+r)) * profile p d := mul_le_mul
      (pow_le_pow_right₀ (by norm_num) (old_index hr ki e)) (decreases p dk)
      (positive p k) (by positivity)
    _ ≤ _ := by rw [pow_add,mul_assoc]; exact mul_le_mul_of_nonneg_left w (by positivity)

theorem later {k i s a r : ℕ} (ik : i ≤ k) (ks : k ≤ s)
    (e : s+a = index r i) {c : ℝ} (w : payment p r i ≤ 4^a*c) :
    4^(r*k+k) * profile p k ≤ 4^(r*s) * c := by
  have z : 4^s * profile p i ≤ c := by
    rw [payment,← e,pow_add,mul_comm ((4:ℝ)^s),mul_assoc] at w
    exact le_of_mul_le_mul_left w (by positivity)
  calc
    _ ≤ 4^(r*s+s) * profile p i := mul_le_mul
      (pow_le_pow_right₀ (by norm_num) (Nat.add_le_add (Nat.mul_le_mul_left _ ks) ks))
      (decreases p ik) (positive p k) (by positivity)
    _ ≤ _ := by rw [pow_add,mul_assoc]; exact mul_le_mul_of_nonneg_left z (by positivity)

#print axioms old_index
#print axioms earlier
#print axioms later
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward

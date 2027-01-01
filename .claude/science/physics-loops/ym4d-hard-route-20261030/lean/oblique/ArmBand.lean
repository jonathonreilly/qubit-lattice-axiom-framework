import ArmSingle

/-! Vanishing on a specified energy band from upper
bounds at 1 and at the single time 2^i. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

variable {A : Axis} {P r i s : ℕ} (J : Rotation A P) {U Z : ℝ}
  (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

variable (h : Pass P J.B J.C r i s U Z)
  (ref : (p.u 1).V ≤ U) (far : (p.u (R i)).V ≤ Z)

include h ref far
theorem no_peak {k : ℕ} (b : k < s) :
    524288 * 4^(r*(k+1)+k) * profile p k ≤ 4^(r*s) * threshold P J.C := by
  rcases lt_or_ge k i with a|a
  · have u : profile p k ≤ U := by
      apply (decreases p (Nat.zero_le k)).trans
      simpa only [profile,scaled,R,pow_zero,one_pow,one_mul] using ref
    have m := Nat.add_le_add (Nat.mul_le_mul_left r (show k+1 ≤ i from a)) a.le
    exact (mul_le_mul (mul_le_mul_of_nonneg_left
      (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 4) m) (by norm_num : (0:ℝ) ≤ 524288))
        u (positive p _) (by positivity)).trans h.earlier
  have m := Nat.add_le_add (Nat.mul_le_mul_left r (show k+1 ≤ s from b)) b.le
  have u : profile p k ≤ R i ^ 6 * Z :=
    (decreases p a).trans (mul_le_mul_of_nonneg_left far (by positivity))
  have e := mul_le_mul (mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 4) m) (by norm_num : (0:ℝ) ≤ 524288))
      u (positive p _) (by positivity)
  rw [pow_add (4:ℝ) (r*s)] at e
  exact e.trans ((le_of_eq (by ring)).trans (mul_le_mul_of_nonneg_left
    h.later (by positivity : (0:ℝ) ≤ 4^(r*s))))

def edge (s : ℕ) : ℝ := 1 / (2 * R (s+1))

omit h ref far in
theorem edge_pos (s : ℕ) : 0 < edge s := by have := R_pos (s+1); unfold edge; positivity

include upper in
theorem clear : A.N (edge s) = 0 := by
  have a : W J (s+1) ≤ floorW J := by
    by_contra! big
    obtain ⟨k,b,t⟩ := trigger p J upper h big
    exact t.not_ge (no_peak p J h ref far b)
  apply vanish J
  have v := J.compare (s+1) _ (W_nonnegative J _) (majorant J _)
  apply le_of_sq_le_sq _ (budget_pos J).le
  exact v.trans (by have := (le_div_iff₀ J.const_pos).mp a; rwa [mul_comm])

#print axioms no_peak
#print axioms edge_pos
#print axioms clear
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward

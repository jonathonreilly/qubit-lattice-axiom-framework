import ArmBalance
import ArmPeak

/-! Without a spectral gap the normalized signed difference
between t and t⁶ must diverge along all dyadic t. -/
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

def contrast (i : ℕ) := R i^4 * (profile p i - profile p (6*i))

theorem balance {i a : ℕ} (h : a ≤ i) : R (2*i-a) * R a = R i^2 := by
  unfold R
  rw [← pow_add,Nat.sub_add_cancel (by omega),mul_comm 2 i,pow_mul]

theorem sixth_radius (i : ℕ) : R (6*i) = R i^6 := by
  unfold R
  rw [Nat.mul_comm,pow_mul]

variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)
  (rad : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

include J hd rad upper in
theorem divergence (low : ¬ Gap A) : Tendsto (contrast p) atTop atTop := by
  refine tendsto_atTop.2 fun C => ?_
  let c := thresholdCost J / 2
  have cp := half_pos (cost_pos J)
  change 0 < c at cp
  obtain ⟨a,ha⟩ := pow_unbounded_of_one_lt (max C (profile p 0) / c)
    (by norm_num : (1:ℝ) < 4)
  rw [← square_R,div_lt_iff₀ cp] at ha
  obtain ⟨v,w⟩ := max_le_iff.mp ha.le
  have ra := R_pos a
  have z : 1 ≤ R a := one_le_pow₀ (by norm_num)
  obtain ⟨d,hd'⟩ := oscillation p (show 0 < c / R a^2 by positivity)
  obtain ⟨m,hm⟩ := eventually_atTop.1 (peak p J hd rad upper low d)
  filter_upwards [eventually_ge_atTop a,eventually_ge_atTop m] with i ai mi
  let s := 2*i-a
  have y : s ≤ 6*i := by unfold s; omega
  obtain ⟨k,dk,ks,t⟩ := hm s (by unfold s; omega)
  by_contra! b
  have l : R i ≤ R k → R i^4 * (profile p k - profile p (6*i)) ≤ C := by
    intro e
    have u : i ≤ k := (pow_le_pow_iff_right₀ (by norm_num : (1:ℝ) < 2)).mp e
    exact (mul_le_mul_of_nonneg_left (sub_le_sub (decreases p u) (le_refl (profile p (6*i))))
      (by positivity : 0 ≤ R i^4)).trans b.le
  have g := middle (R_pos k) (R_pos s) z cp (balance ai) (R_mono ks.le)
    (hd' k dk (6*i)) l v
  have q := endpoint (R_pos k) (R_pos i) (R_pos s) z cp (balance ai) (R_mono ks.le)
    ((decreases p (Nat.zero_le k)).trans w)
  have h := t (6*i) y
  rw [finiteDrop,sixth_radius] at h
  unfold c at g q
  linarith only [g,q,h]

#print axioms balance
#print axioms sixth_radius
#print axioms divergence
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward

import ArmRefinement

/-! Failure of the direct Haar trial. At every fixed height its
second moment exceeds any fixed multiple of the reference on
sufficiently fine meshes under the stated hypotheses. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Raw
open ObliqueWilson.Local
variable (D : Region N)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
variable (L : Mesh)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (g : Tables p L (Circle.localBlock L)) (ok : Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V) (big : Diverging L)

include g ok live big

theorem failure (j : ℕ) (C : ℝ) : ∀ᶠ n in atTop, ∀ A : Slab (side L n),
    A.a = 5 → A.opposed → C * readings L n 0 <
      Q (L.β n) (stage (L.β n) (Information.both A) univ (placedStress L n j)) := by
  obtain ⟨δ,d,t⟩ := fixed L p g ok live j
  filter_upwards [t,room_all L j,big.eventually (eventually_gt_atTop (C / δ))] with n h k b
  intro A l o
  have u := inflate (L.β n) A l (placedStress L n j)
  rw [predict L k A l o le_rfl] at u
  apply lt_of_lt_of_le _ u
  have z : 0 ≤ factor (L.β n) (side L n) := by unfold factor; positivity
  have v := mul_lt_mul_of_pos_right ((div_lt_iff₀ d).mp b) h.1
  rw [mul_assoc] at v
  exact v.trans_le (mul_le_mul_of_nonneg_left h.2.le z)

theorem not_trial (r : ℕ) (C : ℝ) (j : ℕ) : ∀ᶠ n in atTop, ∀ A : Slab (side L n),
    A.a = 5 → A.opposed → ∀ v : Site (side L n) → Obs G (side L n),
    placedStress L n j - stage (L.β n) (Information.both A) univ (placedStress L n j) = ∑ x, v x →
    ¬ Distant.multiplier r j * Q (L.β n) (placedStress L n j - ∑ x, v x) ≤ C * readings L n 0 := by
  filter_upwards [failure L p g ok live big j C] with n h
  intro A l o v b
  rw [← b,sub_sub_cancel]
  have m : 1 ≤ Distant.multiplier r j := by
    unfold Distant.multiplier
    exact one_le_mul_of_one_le_of_one_le (one_le_pow₀ (by norm_num))
      (one_le_pow₀ (one_le_pow₀ (by norm_num)))
  exact (lt_of_lt_of_le (h A l o) (le_mul_of_one_le_left (nonneg _ _) m)).not_ge

#print axioms failure
#print axioms not_trial
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward

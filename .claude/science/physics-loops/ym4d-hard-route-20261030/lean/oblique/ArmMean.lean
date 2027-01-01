import ArmList

/-! A sufficient condition in terms of the spatial corrected score
and the actual projection losses. No nonzero reference value or
sign restriction on the field normalization is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)

/-- Each list uses one refinement and patch. The tolerances are
chosen before the refinement. The residuals and spatial correlations
refer to the same Wilson measure. -/
def PlaneMean : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∀ η : ℝ, 0 < η →
    ∃ᶠ n : ℕ in atTop, ∃ (s : ℕ) (K : ℝ),
      Budget (L.β n) (side L n) s K ∧ K ≤ η * spatialLag L n s 0 ∧
      signed (spatialLag L n s) m ≤ m * ε * spatialLag L n s 0

theorem cheap_of_plane (h : PlaneMean L) : Cheap L (Circle.localBlock L) := by
  intro ε ep
  apply (h (ε/4) (by positivity)).mono
  intro m hm
  have rm := R_pos m
  have t : 0 < 65 * R m ^ 8 := by positivity
  let δ := min (1/2:ℝ) ((ε/4)/(65 * R m^8))
  have d : 0 < δ := lt_min (by norm_num) (by positivity)
  have small : δ ≤ 1/2 := min_le_left _ _
  have rate : 65 * R m^8 * δ ≤ ε/4 :=
    (le_div_iff₀' t).mp (min_le_right _ _)
  apply ((hm (δ^2/81) (by positivity)).and_eventually (room_all L m)).mono
  rintro n ⟨⟨s,K,k,p,r⟩,u⟩
  have a : 0 ≤ spatialLag L n s 0 := by
    have v : 4 ≤ height L n 0 := by simpa [Probe.height] using u.1
    exact (positive_pair (L.β n) (N:=side L n) (B:=L.B n+1) rfl v
      (u.2 0 (Nat.zero_le _)) s).2
  have e := whole L k d.le (by linarith only [small] : δ ≤ 1)
    (by linarith only [p] : 81*K ≤ δ^2 * spatialLag L n s 0) (m:=m) u
  have b := transfer_list ep.le d.le small rate a e r
  have o : lag L (Circle.localBlock L) n 1 = L.Z n ^ 2 * bare L n 0 := by
    simpa only [pow_zero] using sample_eq L n 0
  rw [list_eq,o,mul_left_comm]
  exact mul_le_mul_of_nonneg_left b (sq_nonneg _)

#print axioms PlaneMean
#print axioms cheap_of_plane
end Arm
end ObliqueWilson.Time.Shear.Ward

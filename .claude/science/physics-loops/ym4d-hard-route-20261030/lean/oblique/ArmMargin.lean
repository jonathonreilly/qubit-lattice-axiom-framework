import ArmInterval

/-! Strict slack at the two sampled times gives a fixed grid
and a positive tolerance for all its entries. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


theorem accurate {i : ℕ} {Z : ℝ} (h : (p.u (R i)).V < Z) :
    ∀ᶠ j in atTop, extra i ≤ 2^j ∧ forecast j (extra i) (data (still p) origin j) < Z := by
  have t := (Recovery.vanishes p (extra i) 1).const_mul 2
  rw [mul_zero] at t
  have u : Tendsto (fun j : ℕ => (2:ℕ)^j) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide)
  filter_upwards [u.eventually_ge_atTop (extra i),
    t.eventually (gt_mem_nhds (sub_pos.mpr h))] with j a b
  have r := R_pos j
  have e := (abs_le.mp (heat_bound (still p) origin a)).1
  rw [offset,point_value p (R_pos _)] at e
  have m := mul_le_mul_of_nonneg_left (diff_bound (still p) origin j)
    (show 0 ≤ Recovery.cost j (extra i) 1 by unfold Recovery.cost; positivity)
  refine ⟨a,?_⟩
  unfold forecast
  linarith only [b,e,m]

theorem margin {j k : ℕ} {U Z : ℝ} (u : (p.u 1).V < U)
    (z : forecast j k (data (still p) origin j) < Z) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ f, close j (data (still p) origin j) f ε →
      f 0 + ε ≤ U ∧ forecast j k f + weight j k * ε ≤ Z := by
  have a := weight_nonneg j k
  let d := data (still p) origin j
  let ε := min ((U-(p.u 1).V)/2) ((Z-forecast j k d)/(2*(weight j k+1)))
  have n : 0 < ε := lt_min (half_pos (sub_pos.mpr u))
    (div_pos (sub_pos.mpr z) (by positivity))
  refine ⟨ε,n,?_⟩
  intro f h
  have v : ε ≤ (U-(p.u 1).V)/2 := min_le_left _ _
  have y : ε ≤ (Z-forecast j k d)/(2*(weight j k+1)) := min_le_right _ _
  rw [le_div_iff₀ (by positivity)] at y
  have l := (abs_le.mp (h 0 (Nat.zero_le _))).1
  rw [data,show LocalTime.time j 0 = 1 by simp [LocalTime.time],point_value p one_pos] at l
  have b : forecast j k f ≤ forecast j k d + weight j k * ε := error (reverse h) k
  constructor
  · linarith only [l,v]
  · linarith only [y,n,b]

#print axioms accurate
#print axioms margin
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward

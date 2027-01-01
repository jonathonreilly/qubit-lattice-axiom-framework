import ArmMargin

/-! The grid is fixed before the refinement. No alignment or
reflection of the block is used for this part. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


variable {L : Mesh} {X : Block L} (g : Tables p L X)

theorem reduce {P r i s : ℕ} {B C U Z u z : ℝ} (h : Pass P B C r i s U Z)
    (a : u ≤ U) (b : z ≤ Z) : Pass P B C r i s u z := by
  have t := R_pos i
  exact ⟨h.strength,h.initial,(mul_le_mul_of_nonneg_left a (by positivity)).trans h.earlier,
    (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left b
      (by positivity)) (by positivity)).trans h.later⟩

include g in
theorem attainable {P r i s : ℕ} {B C U Z : ℝ} (h : Pass P B C r i s U Z)
    (a : (p.u 1).V < U) (b : (p.u (R i)).V < Z) : Witness p L X P B C s := by
  obtain ⟨j,⟨fit,u⟩,w,d,t⟩ := ((accurate p b).and g).exists
  obtain ⟨ε,e,v⟩ := margin p a u
  have z : ∀ᶠ n in atTop, ∀ l ∈ range (2*width j+1),
      |data (still p) origin j l - w n * table L X n j l| ≤ ε := by
    refine (eventually_all_finset _).mpr ?_
    intro l hl
    have q := R_pos j
    have r := Metric.tendsto_nhds.mp (t l (Nat.le_of_lt_succ (mem_range.mp hl))) ε e
    filter_upwards [r] with n y
    rw [data,point_value p (by unfold LocalTime.time tick; positivity),abs_sub_comm,← Real.dist_eq]
    exact y.le
  obtain ⟨n,bn⟩ := z.exists
  have y : close j (data (still p) origin j) (fun l => w n * table L X n j l) ε :=
    fun l hl => bn l (mem_range.mpr (Nat.lt_succ_of_le hl))
  obtain ⟨y₁,y₂⟩ := v _ y
  exact ⟨j,n,w n,ε,d n,y,r,i,fit,reduce h y₁ y₂⟩

#print axioms reduce
#print axioms attainable
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward

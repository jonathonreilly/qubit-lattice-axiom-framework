import RadiusNoiseProbability

/-! Any prediction additive in these two links misses by a constant in local Wilson units on a fixed fraction of every outside event, independently of the volume and coupling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

theorem miss_meas (L : ℝ) {F : Field G N → ℝ} (m : Measurable F) :
    MeasurableSet (miss L F) := by
  have c : Continuous (Seam.source (N:=N)) := (clover N).continuous.comp (move_cont _)
  exact measurableSet_le measurable_const (measurable_const.mul ((c.measurable.sub m).abs))

variable (hn : 4 ≤ N) (bp : 0 ≤ β)
include hn bp

theorem conditional {F : Field G N → ℝ} (m : Measurable F) (free : Separate F)
    {K : Set (Field G N)} (mk : MeasurableSet K) (inv : Outside K) :
    (law G N β).real K ≤
      100000000000 * (law G N β).real (K ∩ miss (max 1 β) F) := by
  obtain ⟨d,dy,cal⟩ := Shear.Wall.chosen (max 1 β) (le_max_left _ _)
  have fit : 80 * β * d.y^2 ≤ 1 := by
    rw [← cal]
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (le_max_right _ _)
      (by norm_num)) (sq_nonneg _)
  apply covered β hn bp dy fit mk inv (mk.inter (miss_meas _ m)) Set.inter_subset_left
  intro U h
  obtain ⟨k,a⟩ := cover (le_max_left _ _) cal free hn U
  exact Set.mem_iUnion.mpr ⟨k,(inv _ _ U).mpr h,a⟩

theorem absolute {F : Field G N → ℝ} (m : Measurable F) (free : Separate F) :
    1 ≤ 100000000000 * (law G N β).real (miss (max 1 β) F) := by
  simpa only [probReal_univ,Set.univ_inter] using
    conditional β hn bp m free MeasurableSet.univ (by intro u t U; rfl)

theorem local_fluctuation :
    1 ≤ 100000000000 * (law G N β).real {U | 1/3840 ≤ max 1 β * |clover N U|} := by
  have r := absolute β hn bp (F:=fun _ => 0) measurable_const
    (by intro U u t; simp [delta])
  let A := {U : Field G N | 1/3840 ≤ max 1 β * |clover N U|}
  have e : miss (max 1 β) (fun _ => 0) =
      Fold.move (Tube.axisAt N 2) ⁻¹' A := by ext U; simp [miss,A,Seam.source,Tube.above]
  rw [e] at r
  have m : MeasurableSet A := measurableSet_le measurable_const
    (measurable_const.mul (clover N).continuous.measurable.abs)
  rw [← integral_indicator_one ((move_cont _).measurable m)] at r
  rw [← integral_indicator_one m,← translate_int (Tube.axisAt N 2) ct β]
  simpa only [Set.indicator,Set.mem_preimage,Pi.one_apply] using r

#print axioms miss_meas
#print axioms conditional
#print axioms absolute
#print axioms local_fluctuation
end Noise
end ObliqueWilson.Time.Staple.Radius

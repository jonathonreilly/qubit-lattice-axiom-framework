import RadiusInnerAverage

/-! Control the last two weighted rotations after integrating out the first three. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

def outerWeight (β : ℝ) (B : ℕ) (U : Field G N) (u t : SU) :=
  density β B (Tube.twist U 1 1 1 u t)

include per size
theorem inner_free (U : Field G N) (u t : SU) :
    spinAvg (fun k => spinAvg (fun j => spinAvg (fun i =>
      insertion (Tube.twist U i j k u t) * density β B (Tube.twist U i j k u t)))) =
      innerMean U u t * outerWeight β B U u t := by
  have h (i j k : SU) : density β B (Tube.twist U i j k u t) = outerWeight β B U u t :=
    congrArg (fun x => Real.exp (-β * x)) (initial_twists per size U i j k u t)
  simp_rw [h,avg_scale]
  rfl

include bp small
theorem outer_bound (U : Field G N) (u t : SU) :
    innerMean U u t * outerWeight β B U u t ≤
      innerMean U u t * density β B U + 1/32768 * density β B U := by
  have d : |outerWeight β B U u t - density β B U| ≤ 1/1024 * density β B U :=
    final_cost β per size bp small U u t
  have h := mul_le_mul (inner_bound (by omega : 4 ≤ N) U u t) d (abs_nonneg _) (by norm_num)
  rw [← abs_mul] at h
  linarith only [(abs_le.mp h).2]

theorem spin_cost (U : Field G N) :
    Tube.average (fun V => insertion V * density β B V) U ≤ -5/32768 * density β B U := by
  let f := fun t => spinAvg (fun u => innerMean U u t)
  have k : spinAvg f = -3/16384 := chosen (by omega) U
  have a (t : SU) : spinAvg (fun u => innerMean U u t * outerWeight β B U u t) ≤
      f t * density β B U + 1/32768 * density β B U := by
    refine (mean_le (fun u => outer_bound β per size bp small U u t)).trans_eq ?_
    rw [plus_const,avg_scale]
  unfold Tube.average
  simp_rw [inner_free β per size U]
  refine (mean_le a).trans_eq ?_
  rw [plus_const,avg_scale,k]
  ring

theorem residual_bound :
    (∫ U, insertion U * density β B U ∂base G N) ≤
       -5/32768 * total (density (N:=N) β B) := by
  have c := density_cont β per bp
  have j : Continuous (fun U => insertion U * density β B U) := insertion_cont.mul c
  have m : Mean (∫ U, insertion U * density β B U ∂base G N)
      (Tube.average (N:=N) (fun V => insertion V * density β B V)) := by
    unfold Tube.average
    iterate 5
      apply Mean.close
      intro
    exact Mean.rotate j _ _ _ _ _
  rw [← m.value,total,← integral_const_mul]
  exact integral_mono (m.cont.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    ((c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)).const_mul _)
    (spin_cost β per size bp small)


#print axioms inner_free
#print axioms outer_bound
#print axioms spin_cost
#print axioms residual_bound
end Seam
end ObliqueWilson.Time.Staple.Radius

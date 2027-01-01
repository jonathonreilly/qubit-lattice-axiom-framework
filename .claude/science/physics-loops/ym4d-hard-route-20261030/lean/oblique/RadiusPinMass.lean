import RadiusPinObserve

/-! Compare each two-link preimage with its target event, then sum over the pointwise cover. No independence or small-coupling assumption. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube
variable (hn : 5 ≤ N) (bp : 0 ≤ β)
include hn bp

theorem pre {S : Set (Field G N)} (ms : MeasurableSet S)
    {d : Step} (dy : 0 < d.y) (fit : 80 * β * d.y^2 ≤ 1) (k : Noise.Choice) :
    (law G N β).real (tryPair d k ⁻¹' S) ≤ 810000000 * (law G N β).real S + 19/1000 := by
  obtain ⟨i,j,s,t⟩ := k
  have e : tryPair (N:=N) d (i,j,s,t) =
      turn d j (-axisAt N 1) 0 t ∘ turn d i (axisAt N 1) 2 s :=
    funext fun U => as_moves U (spin d i s) (spin d j t)
  have a := preimage β d i (axisAt N 1) 2 bp dy fit (by omega) s (t:=100) (by norm_num)
    ((turn_cont d j (-axisAt N 1) 0 t).measurable ms) MeasurableSet.univ
    (Set.subset_univ _) (fun _ => rfl)
  have b := preimage β d j (-axisAt N 1) 0 bp dy fit (by omega) t (t:=100000) (by norm_num)
    ms MeasurableSet.univ (Set.subset_univ _) (fun _ => rfl)
  rw [e,Set.preimage_comp]
  rw [probReal_univ] at a b
  linarith only [a,b]

theorem probability (F : Obs G N) (h : tracks F 1) :
    1 ≤ 100000000000 * (law G N β).real (visible (max 1 β) F) := by
  obtain ⟨d,dy,cal⟩ := Shear.Wall.chosen (max 1 β) (le_max_left _ _)
  have fit : 80 * β * d.y^2 ≤ 1 := by
    rw [← cal]
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (le_max_right _ _)
      (by norm_num)) (sq_nonneg _)
  let S := visible (max 1 β) F
  have ms : MeasurableSet S :=
    measurableSet_le measurable_const (measurable_const.mul F.continuous.measurable.abs)
  have c : Set.univ ⊆ ⋃ k, tryPair d k ⁻¹' S :=
    fun U _ => Set.mem_iUnion.mpr (detect hn (le_max_left _ _) cal F h U)
  have a := (measureReal_mono (μ:=law G N β) c).trans
    ((measureReal_iUnion_fintype_le _).trans
      (sum_le_sum fun k _ => pre β hn bp ms dy fit k))
  rw [sum_const,card_univ,nsmul_eq_mul,show Fintype.card Noise.Choice = 36 by simp [Noise.Choice],
    probReal_univ] at a
  push_cast at a
  linarith only [a,measureReal_nonneg (μ:=law G N β) (s:=S)]

#print axioms pre
#print axioms probability
end Pin
end ObliqueWilson.Time.Staple.Radius

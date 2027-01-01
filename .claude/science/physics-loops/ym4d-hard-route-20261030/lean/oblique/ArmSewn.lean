import ArmEighth
import WilsonResponseVariance

/-! A face whose whole neighborhood is disjoint from the retained
set sees the same variation of the action after sewing. -/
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

def Free (S : Finset (Face N)) := ∀ p ∈ S, ∀ y ∈ nbr p.val.1, ¬ D.has y

theorem free_change {x : Site N} (off : ∀ y ∈ nbr x, ¬ D.has y) (U V T : Field G N)
    (h : agreeOff x V T) :
    action G V - action G (D.join U V) = action G T - action G (D.join U T) := by
  have k : agreeOff x (D.join U V) (D.join U T) := by
    intro y hy
    simp only [Region.join,sew,h y hy]
  rw [action,action,action,action,← sum_sub_distrib,← sum_sub_distrib]
  refine sum_congr rfl fun q _ => ?_
  by_cases a : q.val.1 ∈ Local.src x
  · have e (Y : Field G N) : energy G (D.join U Y) q = energy G Y q := by
      apply Local.read_face
      intro y hy
      exact if_neg (off y (mem_biUnion.mpr ⟨_,a,hy⟩))
    rw [e,e,sub_self,sub_self]
  rw [far_face x q a h,far_face x q a k]

def fullAction (N : ℕ) [NeZero N] := Response.source (N:=N) (fun _ => 1)

theorem full_value (V : Field G N) : fullAction N V = action G V := by
  simp [fullAction,apply_source,action]

def stitched (U : Field G N) : Obs G N :=
  ⟨fun V => fullAction N (D.join U V), (fullAction N).continuous.comp
    ((sew_cont D.d D.k).comp (continuous_const.prodMk continuous_id))⟩

def difference (U : Field G N) (b : ℝ) : Obs G N :=
  β • (fullAction N - stitched D U) - ContinuousMap.const _ b

theorem difference_value (U V : Field G N) (b : ℝ) :
    difference β D U b V = β*(action G V - action G (D.join U V)) - b := by
  simp [difference,stitched,full_value]

#print axioms free_change
#print axioms full_value
#print axioms difference_value
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward

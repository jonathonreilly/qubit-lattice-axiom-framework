import RadiusTailEvent

/-! If most of the sum is in one short interval, every individual weight fits the interval and large prediction errors persist inside it. -/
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

def tail (F : Obs G N) (b r : ℝ) :=
  (law G N β).real {U | r ≤ |F U - b|}

def inside (F P : Obs G N) (b r a : ℝ) :=
  {U | |F U-b| < r ∧ 1/3840 * |a| ≤ max 1 β * |F U - P U|}

variable (hn : 5 ≤ N) (bp : 0 ≤ β) (c : Site N → ℝ) (x : Site N) {b r : ℝ}
    (small : tail β (Columns.expand c (clover N)) b r < 1/200000000000)
include hn bp small

theorem weight_fit : 1/3840 * |c x| ≤ max 1 β * r := by
  by_contra! w
  have k := local_prob β hn bp c x (ContinuousMap.const _ b) (fun _ _ _ => rfl)
  have h : 1/100000000000 ≤ tail β (Columns.expand c (clover N)) b r := by
    apply k.trans
    refine measureReal_mono ?_
    intro U hu
    exact le_of_mul_le_mul_left (w.le.trans hu) (by positivity)
  linarith only [small,h]

theorem weight_inside :
    1/200000000000 ≤ (law G N β).real (inside β (Columns.expand c (clover N))
      (prediction β (x+axisAt N 1) (Columns.expand c (clover N))) b r (c x)) := by
  let F := Columns.expand c (clover N)
  let P := prediction β (x+axisAt N 1) F
  let A := {U | r ≤ |F U-b|}
  let E := inside β F P b r (c x)
  have k := local_prob β hn bp c x P (predicted_blind β _ F)
  have h : 1/100000000000 ≤ tail β F b r + (law G N β).real E := by
    apply k.trans
    apply le_trans _ (measureReal_union_le A E)
    refine measureReal_mono ?_
    intro U hu
    rcases le_or_gt r |F U-b| with a|a
    · exact Or.inl a
    exact Or.inr ⟨a,hu⟩
  change _ ≤ (law G N β).real E
  linarith only [small,h]

#print axioms weight_fit
#print axioms weight_inside
end Pin
end ObliqueWilson.Time.Staple.Radius

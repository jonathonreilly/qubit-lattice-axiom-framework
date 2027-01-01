import RadiusPinLocal

/-! Test the residual of the full four-dimensional sum one spatial step away. Only the coefficient of the chosen clover survives. -/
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
variable (c : Site N → ℝ) (x : Site N)

omit [NeZero N] in
theorem blind_change (h : blind (axisAt N 1) f) (U : Field G N) (p q : Bool → G.Carrier) :
    change U p q f = 0 := by
  have e (b) : f (twoLinks U (p true) (q b)) = f (twoLinks U (p false) (q b)) := by
    apply h
    intro y k
    funext j
    simp only [twoLinks,k,and_false,↓reduceIte]
  simp only [change,Noise.delta,e,sub_self]

theorem read_coeff (hn : 5 ≤ N) : tracks (tr (-x) (Columns.expand c (clover N))) (c x) := by
  intro U p q
  let a (y : Site N) := tr (-x+y) (clover N)
  have e : tr (-x) (Columns.expand c (clover N)) = ∑ y, c y • a y := by
    simp only [Columns.expand,map_sum,map_smul,← tr_add,a]
  rw [e]
  have d : change U p q (∑ y, c y • a y : Obs G N) = ∑ y, c y * change U p q (a y) := by
    simp only [change,Noise.delta,ContinuousMap.sum_apply,ContinuousMap.smul_apply,
      smul_eq_mul,mul_sub,sum_sub_distrib]
  rw [d,sum_eq_single x]
  · simp only [a,neg_add_cancel,tr_zero]
  · intro y _ ne
    have k : -x+y ≠ 0 := by
      intro v
      apply ne
      exact add_left_cancel (v.trans (neg_add_cancel x).symm)
    unfold a
    rw [remote U p q hn k,mul_zero]
  exact fun h => (h (mem_univ x)).elim

theorem local_cost (hn : 5 ≤ N) (bp : 0 ≤ β) :
    Noise.floorCost * (c x)^2 ≤
      (max 1 β)^2 * Q β (diff β (x+axisAt N 1) (Columns.expand c (clover N))) := by
  let F := Columns.expand c (clover N)
  let y := x + axisAt N 1
  have a : blind (axisAt N 1) (tr (-x) (prediction β y F)) := by
    simpa only [y,neg_add_cancel_left] using
      translated_blind (-x) y (predicted_blind β y F)
  have k : tracks (tr (-x) (diff β y F)) (c x) := by
    intro U p q
    have v := blind_change a U p q
    have e := read_coeff c x hn U p q
    change change U p q (tr (-x) (F - prediction β y F)) = _
    rw [map_sub]
    change change U p q (tr (-x) F) = _ at e
    simp only [change,Noise.delta,ContinuousMap.sub_apply] at e v ⊢
    linarith only [e,v]
  apply (coefficient_cost β hn bp k).trans_eq
  exact congrArg ((max 1 β)^2 * ·) (invariant β _ _ _)

#print axioms blind_change
#print axioms read_coeff
#print axioms local_cost
end Pin
end ObliqueWilson.Time.Staple.Radius

import WilsonPlaneProducts

/-! Conditional on both walls, future insertions do not depend
on any additional information in the past. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact
open Split
variable {N : ℕ} [NeZero N] (B : Slab N) (β : ℝ)

theorem agree_future (U V : Field G N) (y : Site N) (h : side true (B.depth.r y)) :
    B.around.join U V y = (Information.both B).join U V y := by
  change 3 ≤ B.depth.r y at h
  have a : B.depth.r y ≤ 3 ↔ B.depth.r y = 3 := by omega
  simp only [Slab.around,Information.both,Region.join,sew,wall,decide_eq_true_eq,a]

theorem compare_weight (U V : Field G N) :
    weight β (B.around.join U V) =
      piece B.depth β true ((Information.both B).join U V) * piece B.depth β false U := by
  rw [← pieces B.depth,localize B.depth β (agree_future B U V)]
  refine congrArg (fun z : ℝ => piece B.depth β true ((Information.both B).join U V) * z) ?_
  apply localize
  intro y hy
  have h : B.depth.r y ≤ 3 := hy
  simp [Slab.around,Region.join,sew,h]

theorem two_walls (f : Obs G N) (a : forward B f) :
    B.around.given ct β f = (Information.both B).given ct β f := by
  ext U
  let X := B.around.join U
  let Y := (Information.both B).join U
  have p : 0 < piece B.depth β false U := Real.exp_pos _
  change (∫ V, weight β (X V)*f (X V) ∂base G N) /
      (∫ V, weight β (X V) ∂base G N) = _
  have t (V) : f (X V) = f (Y V) := a _ _ (agree_future B U V)
  simp only [X,compare_weight,t,Y,mul_right_comm _ (piece B.depth β false U),
    integral_mul_const]
  rw [mul_div_mul_right _ _ p.ne',Cylinder.predicted B β f a]
  rfl

#print axioms compare_weight
#print axioms two_walls
end ObliqueWilson.Time.Smeared

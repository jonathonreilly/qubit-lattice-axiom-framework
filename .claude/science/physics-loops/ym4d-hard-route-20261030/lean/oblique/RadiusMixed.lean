import RadiusAdjoint

/-! An upper bound on a diagonal entry and the exact mixed
entry. All tests on the right involve only rotations of the
original multipliers. No likelihood ratio remains. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

def diagonal (h : Obs G N) :=
  Q β (Screen.jump β p i h) + 2 * Q β (moved β p i h)

theorem expand (h g : Obs G N) :
    Q β (h-g) = Q β h - 2*bil β h g + Q β g := by
  rw [Q,map_sub,Columns.sym β _ h,Columns.sym β _ g,map_sub,map_sub,Columns.sym β g h]
  unfold Q
  ring

theorem diagonal_bound (hn : 2 ≤ N) (h : Obs G N) :
    Q β (divAt β p i h) ≤ diagonal β p i h := by
  have c : 400*(256*Response.price β (Response.choose β)) ≤ 307200 :=
    (Response.calibrated β).2
  have d : Response.price β (Response.choose β) ≤ 3 := by linarith only [c]
  rw [divAt,diagonal,Screen.jump,expand,expand,dual,Columns.sym β _ h]
  linarith only [square_push β p i hn h,
    mul_le_mul_of_nonneg_right d (Columns.nonneg β (moved β p i h))]

variable (q : Face N) (k : Move)
variable (far : q.val.1 ∉ Local.nbr p.val.1) (back : p.val.1 ∉ Local.nbr q.val.1)
include far back

theorem commute (h : Obs G N) :
    Screen.jump β q k (divAt β p i h) = divAt β p i (Screen.jump β q k h) := by
  have e (U : Field G N) : rel β p i (rot β q k U) = rel β p i U := by
    apply rel_local
    exact fun x hx => (unchanged _ _ _ _ _ U x (by rintro rfl; exact far hx)).symm
  ext U
  simp only [Screen.jump,divAt,Screen.push,moved,ContinuousMap.sub_apply,
    ContinuousMap.mul_apply,ContinuousMap.coe_mk,e,commute_rot β q k p (Screen.reverse i) back]
  ring

theorem mixed (h g : Obs G N) :
    bil β (divAt β p i h) (divAt β q k g) =
      bil β (Screen.jump β q k h) (Screen.jump β p i g) := by
  rw [Columns.sym,adjoint,commute β p i q k far back,Columns.sym,adjoint]

#print axioms diagonal_bound
#print axioms commute
#print axioms mixed
end Spatial
end ObliqueWilson.Time.Staple.Radius

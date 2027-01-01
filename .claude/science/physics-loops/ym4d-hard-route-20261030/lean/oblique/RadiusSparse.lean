import RadiusSigns

/-! First differences with arbitrary exterior offsets. Mixed
terms vanish if either of two active functions omits the
other site. This condition need only hold in one direction. -/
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

variable (q : Face N) (k : Move)

omit [NeZero N] in
theorem misses (h : Response.outside q f) :
    Response.outside q (Screen.jump β p i f) := by
  intro U V e
  have m : f (rot β p i U) = f (rot β p i V) := by
    apply h
    intro x hx
    funext l
    exact congrArg (fun v : Fin 4 → Overlap.Two.SU =>
      moves (Response.choose β) p i.1.castSucc i.2 i.2 x l * v l) (e x hx)
  simp only [Screen.jump,moved,ContinuousMap.coe_mk,ContinuousMap.sub_apply,h U V e,m]

omit [NeZero N] in
theorem scale_jump (c : ℝ) (v : Obs G N) :
    Screen.jump β p i (c • v) = c • Screen.jump β p i v := by
  rw [Screen.jump,Screen.jump,smul_sub]
  rfl

theorem scale_diagonal (c : ℝ) (v : Obs G N) :
    diagonal β p i (c • v) = c^2 * diagonal β p i v := by
  rw [diagonal,diagonal,scale_jump,scaleQ,
    show moved β p i (c • v) = c • moved β p i v from rfl,scaleQ]
  ring

def piece (v : Obs G N) := (1/24:ℝ) • Screen.jump β p i v

omit [NeZero N] in
theorem vanish {v : Obs G N} (h : Response.outside p (v-f)) (u : Response.outside q f) :
    Screen.jump β q k (piece β p i v) = 0 := by
  rw [piece,offset β p i h,scale_jump,exterior β q k (misses β p i q u),smul_zero]

theorem pay {v : Obs G N} (d : diagonal β p i (Screen.jump β p i v) ≤
    24 * Q β (Screen.jump β p i v)) :
    Q β (Screen.jump β p i v) / 24 ≤
      2 * bil β (piece β p i v) (Screen.jump β p i v) - diagonal β p i (piece β p i v) := by
  rw [piece,Columns.sym,map_smul,smul_eq_mul,scale_diagonal]
  unfold Q at *
  linarith only [d]

#print axioms misses
#print axioms scale_diagonal
#print axioms vanish
#print axioms pay
end Spatial
end ObliqueWilson.Time.Staple.Radius

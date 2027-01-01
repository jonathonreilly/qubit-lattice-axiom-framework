import RadiusClipMoment

/-! Polarize the difference of two autocorrelations using the sum of the observables and a rescaled residual. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable (x y : Obs G N) (z : ℝ) (k : ℕ)

theorem V_expand :
    V β (x + z • y) k = V β x k + z^2 * V β y k -
      z * (Columns.cross β 2 x y k + Columns.cross β 2 y x k) := by
  unfold V Columns.cross
  rw [map_add,map_smul,map_add,map_smul,Columns.sym β _ (slide 2 _ x),
    Columns.sym β _ (slide 2 _ y),map_add,map_smul,map_add,map_smul]
  simp only [smul_eq_mul,Columns.sym β (slide 2 _ _)]
  ring

theorem V_difference :
    V β (x+y + z • (x-y)) k - V β (x+y + (-z) • (x-y)) k =
      4*z * (V β x k - V β y k) := by
  rw [V_expand,V_expand]
  have e (a b : Obs G N) : Columns.cross β 2 (x+y) (a-b) k =
      Columns.cross β 2 x a k + Columns.cross β 2 y a k -
        (Columns.cross β 2 x b k + Columns.cross β 2 y b k) := by
    unfold Columns.cross
    rw [map_sub,map_sub,Columns.sym β _ (slide 2 _ a),Columns.sym β _ (slide 2 _ b),
      map_add,map_add]
    simp only [Columns.sym β (slide 2 _ _)]
  have u : Columns.cross β 2 (x-y) (x+y) k =
      Columns.cross β 2 x x k - Columns.cross β 2 y x k +
        (Columns.cross β 2 x y k - Columns.cross β 2 y y k) := by
    unfold Columns.cross
    rw [map_add,map_add,Columns.sym β _ (slide 2 _ x),Columns.sym β _ (slide 2 _ y),
      map_sub,map_sub]
    simp only [Columns.sym β (slide 2 _ _)]
  rw [e,u]
  unfold V
  ring

theorem Q_both :
    Q β (x + z • y) + Q β (x + (-z) • y) = 2 * Q β x + 2*z^2 * Q β y := by
  have p (w : ℝ) : Q β (x + w • y) = Q β x + 2*w*bil β x y + w^2*Q β y := by
    unfold Q
    rw [map_add,map_smul,Columns.sym β _ x,Columns.sym β _ y,map_add,map_smul,map_add,map_smul]
    simp only [smul_eq_mul,Columns.sym β y x]
    ring
  rw [p,p]
  ring

#print axioms V_expand
#print axioms V_difference
#print axioms Q_both
end Board
end ObliqueWilson.Time.Staple.Radius

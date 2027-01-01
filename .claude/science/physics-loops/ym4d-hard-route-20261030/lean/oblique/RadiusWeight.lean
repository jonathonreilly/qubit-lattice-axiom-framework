import RadiusTilt

/-! An exact formula for the gain and a factor four for the
diagonal cost. These bounds apply at each tested site. -/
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

variable (A : Region N) (v : Obs G N)

def charge := bil β (damped β p i A v) (responseAt β p i A v)

theorem product (u v w : Obs G N) : bil β u (v*w) = bil β (w*u) v := by
  change (∫ U, (v*w) U * u U ∂law G N β) = ∫ U, v U * (w*u) U ∂law G N β
  simp only [ContinuousMap.mul_apply,mul_assoc]

theorem charge_eq :
    charge β p i A v = Q β (damped β p i A v) + Q β (moved β p i (damped β p i A v)) := by
  rw [charge,multiply β p i A v,map_add,product β _ (densityAt β p i A),
    shift_square β p i A _ (Spatial.reads β p i A v)]
  rfl

theorem charge_formula : charge β p i A v =
    ∫ U, (responseAt β p i A v U)^2 / (1+densityAt β p i A U) ∂law G N β := by
  change (∫ U, responseAt β p i A v U * damped β p i A v U ∂law G N β) = _
  simp only [damped,ContinuousMap.coe_mk,← mul_div_assoc,sq]

theorem benefit :
    bil β (damped β p i A v) (Screen.jump β p i v) = charge β p i A v :=
  (project_test _ _ ct β _ _ (Spatial.reads β p i A v)).symm

theorem debit : diagonal β p i (damped β p i A v) ≤ 4 * charge β p i A v := by
  let y := damped β p i A v
  let u := moved β p i y
  have h : Q β (y-u) + Q β (y+u) = 2*Q β y + 2*Q β u :=
    (Wave.square (law G N β)).para y u
  rw [charge_eq]
  change Q β (y-u)+2*Q β u ≤ 4*(Q β y+Q β u)
  linarith only [h,Columns.nonneg β (y+u),Columns.nonneg β y]

#print axioms charge_eq
#print axioms charge_formula
#print axioms benefit
#print axioms debit
end Spatial
end ObliqueWilson.Time.Staple.Radius

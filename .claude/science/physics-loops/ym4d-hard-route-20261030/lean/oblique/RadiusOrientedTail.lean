import RadiusOrientedEnergy

/-! Every nondegenerate orientation of two axes obeys the same exponential bound, including backward edges. -/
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

omit [NeZero N] in
theorem plain_square {a b : Fin 4} (h : a < b) (U : Field G N) :
    Line.defect (plaquette U a b true true) = energy G U (plaque h 0) := by
  simp only [Line.defect,plaquette,plaque,offset,Shear.edge,YangMills.Wilson.energy,zero_add,↓reduceIte]

variable (bp : 0 ≤ β) (side : β/2 ≤ 2^N) (per : N = 2*B)
include bp side per

theorem positive_square {a b : Fin 4} (h : a < b) :
    orientCost (N:=N) β a b true true ≤ Real.exp 3500 := by
  unfold orientCost
  simp_rw [plain_square h]
  exact face_exp β bp side per _

theorem square_bound {a b : Fin 4} (ne : a ≠ b) (s t : Bool) :
    ExpBound (N:=N) β (fun U => β/32 * Line.defect (plaquette U a b s t)) := by
  refine ⟨continuous_const.mul (continuous_const.sub (ct.comp (plaquette_cont _ _ _ _))),?_⟩
  have h (g : G.Carrier) : |β/32 * Line.defect g| = β/32 * Line.defect g :=
    abs_of_nonneg (mul_nonneg (by positivity) (Line.defect_bound g).1)
  simp_rw [h]
  change orientCost (N:=N) β a b s t ≤ _
  rw [orient_eq β ne]
  rcases ne.lt_or_gt with l|l
  · exact positive_square β bp side per l
  rw [reverse_cost]
  exact positive_square β bp side per l

#print axioms plain_square
#print axioms positive_square
#print axioms square_bound
end Board
end ObliqueWilson.Time.Staple.Radius

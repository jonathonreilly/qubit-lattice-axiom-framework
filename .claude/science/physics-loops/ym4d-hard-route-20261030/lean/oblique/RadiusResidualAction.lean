import RadiusSingleCost

/-! Write the density with the three vertical traces removed as a Wilson exponential. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

def panel (U : Field G N) := throughTime U 0 0 + throughTime U (axisAt N 0) 1 +
  throughTime U (axisAt N 1) 0

def coreAction (B : ℕ) (U : Field G N) :=
  action G (fixLinks B U) + coupling (selected B (marks N)) U + sheet U

def residual (B : ℕ) (U : Field G N) := coreAction B U + panel U

def density (β : ℝ) (B : ℕ) (U : Field G N) := Real.exp (-β * residual B U)

omit [NeZero N] in
theorem panel_bound (U : Field G N) : |panel U| ≤ 3 := by
  have b (x i) : |throughTime U x i| ≤ 1 := su_bound 2 (by decide) _
  unfold panel
  exact (abs_add_le _ _).trans ((add_le_add
    ((abs_add_le _ _).trans (add_le_add (b _ _) (b _ _))) (b _ _)).trans (by norm_num))

include per
theorem at_core (U : Field G N) :
    Real.exp (-β * coreAction B U) = compensated β B U := by
  rw [compensated,ratio β per]
  simp only [fixedDensity,weight,coreAction,mul_add,Real.exp_add]
  ring

theorem at_residual (U : Field G N) :
    density β B U = compensated β B U * Real.exp (-β * panel U) := by
  rw [density,residual,mul_add,Real.exp_add,at_core β per]

include bp in
theorem density_cont : Continuous (density (N:=N) β B) := by
  have c : Continuous (panel (N:=N)) :=
    ((through_cont 0 (by decide : (0:Fin 4) < 2)).add
      (through_cont (axisAt N 0) (by decide : (1:Fin 4) < 2))).add
      (through_cont (axisAt N 1) (by decide))
  rw [show density (N:=N) β B = fun U => compensated β B U * Real.exp (-β * panel U)
    from funext (at_residual β per)]
  exact (compensated_cont β per bp).mul (Real.continuous_exp.comp (continuous_const.mul c))

include size in
theorem core_change (hx : x ∈ origins N) (z : x 2 = 0) (l : a < 2) (e : singleAt x a U V) :
    coreAction B U + throughTime U x a = coreAction B V + throughTime V x a := by
  have s := single_reduced (-1) per size hx z l e
  have u (W : Field G N) : Real.exp (coreAction B W + throughTime W x a) =
      reduced (-1) B (marks N) W * Real.exp (- -1 * (sheet W + throughTime W x a)) := by
    rw [Real.exp_add,← show - -1 * coreAction B W = coreAction B W by ring,at_core (-1) per]
    simp only [compensated,neg_neg,one_mul,Real.exp_add,mul_assoc]
  exact Real.exp_injective (by rw [u,u,s])


#print axioms panel_bound
#print axioms at_core
#print axioms at_residual
#print axioms density_cont
#print axioms core_change
end Seam
end ObliqueWilson.Time.Staple.Radius

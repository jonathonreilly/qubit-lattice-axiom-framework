import RadiusGram

/-! The variance lost upon resampling one whole plane dominates
a quadratic test formed from the pin and that same plane.
No other planes are needed to compute gain or cost for a pinned trial. -/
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

namespace Trial

variable (w : Trial N) {j : ℕ}

theorem detects (hn : 2 ≤ N) (k : w.onPlane j) (f : Obs G N) :
    w.gain β f ^ 2 ≤ w.cost β * Sweep.innovation β j f := by
  let R := Strip.rest N j
  let y := R.given ct β f
  have hy : R.reads y := project_kept _ _ ct β f
  have a : bil β (w.sum β) (f-y) = w.gain β f := by
    rw [map_sub,w.hidden β k hy,sub_zero,w.action]
  have b : Q β (f-y) = Sweep.innovation β j f :=
    difference β _ y (project_test _ _ ct β f _ hy).symm
  have r : bil β (w.sum β) (f-y) ^ 2 ≤ Q β (w.sum β) * Q β (f-y) := Orbit.cs β _ _
  rw [a] at r
  rw [← b]
  exact r.trans (mul_le_mul_of_nonneg_right (w.bound β hn) (Columns.nonneg β _))

theorem lower (hn : 2 ≤ N) (k : w.onPlane j) (f : Obs G N) :
    2 * w.gain β f - w.cost β ≤ Sweep.innovation β j f := by
  let R := Strip.rest N j
  let y := R.given ct β f
  have hy : R.reads y := project_kept _ _ ct β f
  have a := Columns.two β (w.sum β) (f-y)
  rw [map_sub,w.hidden β k hy,sub_zero,w.action,
    show Q β (f-y) = Sweep.innovation β j f from
      difference β _ y (project_test _ _ ct β f _ hy).symm] at a
  linarith only [a,w.bound β hn]

theorem sign (hn : 2 ≤ N) : 0 ≤ w.cost β :=
  (Columns.nonneg β _).trans (w.bound β hn)

end Trial

#print axioms Trial.detects
#print axioms Trial.lower
#print axioms Trial.sign
end Spatial
end ObliqueWilson.Time.Staple.Radius

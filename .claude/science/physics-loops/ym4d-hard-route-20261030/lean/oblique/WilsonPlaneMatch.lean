import WilsonPlaneOffset

/-! The loss for the best test of the past difference is exactly
the loss for the translated positive-lag observable. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact
open Curvature
variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ)
variable {H a b : ℕ} (per : N = 2*H) (x : Ready H a) (y : Ready H b)

theorem at_zero : (Strip.one N 0).sub (ends N H) := by
  intro z h
  exact (at_ends z).mpr (Or.inl ((Strip.has _ _).mp h))

omit [NeZero N] in
theorem mirror_shift (a : ℕ) :
    rev (↑(5:ℕ) : ZMod N) (Time.point 5 + -Time.point a) = Time.point (5+a) := by
  funext j
  by_cases h : j=2
  · simp [rev,Time.point,h]
  simp [rev,Time.point,h]

include per x y in
theorem match_loss (l : L.a = 5) (m : L.b = 5+H) (op : L.opposed) :
    corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) -
      evidence β (best ct β N a b) a b =
    extra L β (contrastAt (Time.point (5+a)) (Time.point (5+b))) := by
  rw [attain,← ends_norm β per x y]
  change energyOf β ((ends N H).given ct β (difference ct N a b)) -
    energyOf β ((Strip.one N 0).given ct β (difference ct N a b)) = _
  rw [← two_norms β _ _ at_zero]
  have d : difference ct N a b = contrastAt (-Time.point a) (-Time.point b) := by ext U; rfl
  rw [d,shift_loss L β l m,flip L β l op,l,mirror_shift,mirror_shift]

#print axioms mirror_shift
#print axioms match_loss
end ObliqueWilson.Time.Cylinder

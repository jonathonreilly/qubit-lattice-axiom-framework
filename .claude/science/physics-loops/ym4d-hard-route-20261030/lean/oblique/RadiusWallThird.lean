import RadiusWallPositive

/-! Uniform nonvanishing of the original periodic SU(2) clover at lag three throughout every compact positive coupling interval. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

theorem third {l K : ℝ} (lp : 0 < l) (kp : 0 < K) :
    ∃ c : ℝ, 0 < c ∧ ∀ {N : ℕ} [NeZero N] {B : ℕ} {β : ℝ}, N = 2*B → 4 ≤ B →
      l ≤ β → β ≤ K → c ≤ V β (clover N) 3 := by
  obtain ⟨c,p,h⟩ := positive_cost lp kp.le
  have t : 0 < cap K := by unfold cap; positivity
  refine ⟨c^3 / (cap K ^ 4 * (4*K)^2),by positivity,?_⟩
  intro N nz B β per size bl bk
  have r := h per size bl bk
  rw [div_le_iff₀ (by positivity),mul_comm (V β _ _)]
  exact (pow_le_pow_left₀ p.le r _).trans
    (transfer β per size (lp.le.trans bl) bk (p.trans_le r))

theorem strictly_positive {B : ℕ} (per : N = 2*B) (size : 4 ≤ B) (bp : 0 < β) :
    0 < V β (clover N) 3 := by
  obtain ⟨c,p,h⟩ := third bp bp
  exact p.trans_le (h per size le_rfl le_rfl)

#print axioms third
#print axioms strictly_positive
end Surface
end ObliqueWilson.Time.Staple.Radius

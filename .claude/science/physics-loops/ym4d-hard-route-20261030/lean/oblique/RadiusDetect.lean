import RadiusCount

/-! The same variance deficit limits all trials, including
tests built from orders of spatial sites and tests allowing
an approximation error in the plane marginal. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

variable {a j : ℕ} {r δ : ℝ} {v : Obs G N}
namespace Quiet

variable (h : Quiet β a j r δ v) (hn : 2 ≤ N)
include h hn

theorem trial (w : Trial N) (u : w.onPlane j) :
    2*w.gain β v - w.cost β < r * (spread β a v - δ) :=
  (w.lower β hn u v).trans_lt h.2.2.2.2

theorem ordered (s : Schedule N j) :
    s.total β v < 6*r * (spread β a v - δ) := by
  rw [mul_assoc]
  exact (s.lower β hn v).trans_lt (mul_lt_mul_of_pos_left h.2.2.2.2 (by norm_num))

theorem modes {u : Obs G N} {D : Finset (Face N)} {F : Face N → Obs G N}
    (m : Modes β j u D F) (k : (wallsAt N a j).reads u) :
    (gapStep β)^2 / 48 * (∑ p ∈ D, Q β (F p)) <
      Q β (u-v) + r * (spread β a v - δ) := by
  obtain ⟨w,b,t⟩ := Spatial.approximate β (v:=v) hn m k
  linarith only [t,h.trial β hn w b.1]

end Quiet

#print axioms Quiet.trial
#print axioms Quiet.ordered
#print axioms Quiet.modes
end Spatial
end ObliqueWilson.Time.Staple.Radius

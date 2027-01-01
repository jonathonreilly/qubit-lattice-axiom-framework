import RadiusSlow

/-! Every prediction has at least the original variance over
the pin. It is close to the same endpoint question in the
Wilson norm. Interior predictions are spatial and gauge invariant. -/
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

variable {a b s i j : ℕ} {C δ r : ℝ}

def Quiet (a j : ℕ) (r δ : ℝ) (v : Obs G N) : Prop :=
  neutral j v ∧ spatialTest a j v ∧ (∀ U, |v U| ≤ 1) ∧
    δ < spread β a v ∧ innovation β j v < r * (spread β a v - δ)

namespace Slow

variable (h : Slow β a b s C δ f)
include h

theorem retains (hi : i ≤ s) :
    initial β a b f ≤ spread β a (readAt β a (b+i) f) ∧
    Q β (f - readAt β a (b+i) f) ≤ lost β a b f := by
  let v := readAt β a (b+i) f
  have c : readAt β a b v = readAt β a b f :=
    Sweep.nested β h.left h.start h.right h.reads (i:=0) (j:=i) (by omega) hi
  have l := Strip.ceiling β (wallsAt N a b) v
  change Q β (readAt β a b v) ≤ Q β v at l
  rw [c] at l
  have m : (wallsAt N a (b+i)).reads v := project_kept _ _ ct β f
  have d : Q β (f-v) = Q β f - Q β v :=
    difference β f v (project_test _ _ ct β f _ m).symm
  rw [initial,spread,Sweep.retain,spread,Sweep.retain]
  exact ⟨sub_le_sub l le_rfl,d.le.trans (sub_le_sub le_rfl l)⟩

theorem quiet (nn : 0 ≤ C) (rp : 0 ≤ r) (hi : i+3 ≤ s)
    (u : pieceLoss β a b f i < r * (initial β a b f - δ)) :
    Quiet β a (b+(i+1)) r δ (forecasts β a b f i) := by
  let v := forecasts β a b f i
  let j := b+(i+1)
  have := h.start
  have := h.right
  have z : neutral j v := neutral_mean β (by unfold j; omega) (by unfold j; omega)
    (by omega) h.reads
  have y : spatialTest a j v := temporal (by unfold j; omega) (by unfold j; omega)
    (project_kept _ _ ct β f) z
  have w := (h.retains β (i:=i+1) (by omega)).1
  have l : innovation β j v ≤ pieceLoss β a b f i := by
    rw [h.increment β (by omega)]
    exact Sweep.step β h.left h.start h.right h.reads (by omega)
  exact ⟨z,y,Information.Junction.given_abs ct β _ f h.limited,(h.high β nn).trans_le w,
    l.trans_lt (u.trans_le (mul_le_mul_of_nonneg_left (sub_le_sub w le_rfl) rp))⟩

end Slow

#print axioms Slow.retains
#print axioms Slow.quiet
end Spatial
end ObliqueWilson.Time.Staple.Radius

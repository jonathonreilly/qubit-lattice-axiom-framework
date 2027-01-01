import RadiusMixed

/-! An upper estimate for the entire quadratic form. The mixed
entries retain their signs and occur once per ordered pair. -/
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

structure Trial (N : ℕ) [NeZero N] where
  D : Finset (Face N)
  sep : Response.spaced D
  move : Face N → Move
  h : Face N → Obs G N

namespace Trial

variable (w : Trial N)

def component (p : Face N) := divAt β p (w.move p) (w.h p)
def sum := ∑ p ∈ w.D, w.component β p
def entry (p q : Face N) :=
  if p = q then diagonal β p (w.move p) (w.h p)
  else bil β (Screen.jump β q (w.move q) (w.h p)) (Screen.jump β p (w.move p) (w.h q))
def cost := ∑ p ∈ w.D, ∑ q ∈ w.D, w.entry β p q
def gain (f : Obs G N) := ∑ p ∈ w.D, bil β (w.h p) (Screen.jump β p (w.move p) f)

theorem bound (hn : 2 ≤ N) : Q β (w.sum β) ≤ w.cost β := by
  rw [Q,Trial.sum,bil_sum]
  simp only [map_sum]
  apply sum_le_sum
  intro p hp
  apply sum_le_sum
  intro q hq
  rw [entry]
  split
  next e =>
    subst q
    exact diagonal_bound β p _ hn _
  next ne =>
    exact (mixed β p _ q _ (w.sep _ hp _ hq (Ne.symm ne)) (w.sep _ hq _ hp ne) _ _).le

theorem action (f : Obs G N) : bil β (w.sum β) f = w.gain β f := by
  rw [Trial.sum,bil_sum]
  exact sum_congr rfl fun p _ => adjoint β p _ _ _

def onPlane (j : ℕ) := ∀ p ∈ w.D, (p.val.1 2).val = j
def pinned (a j : ℕ) := w.onPlane j ∧ ∀ p ∈ w.D, (Sweep.wallsAt N a j).reads (w.h p)

theorem hidden {j : ℕ} (a : w.onPlane j) {g : Obs G N} (k : (Strip.rest N j).reads g) :
    bil β (w.sum β) g = 0 := by
  rw [action,gain]
  apply sum_eq_zero
  intro p hp
  have b : ¬ (Strip.rest N j).has p.val.1 := by rw [Strip.off]; exact not_not.mpr (a p hp)
  have v : Response.outside p g := Response.outside_kept p _ _ k (Bool.eq_false_iff.mpr b)
  have u : moved β p (w.move p) g = g := by
    ext U
    exact (v U _ (unchanged _ _ _ _ _ U)).symm
  rw [Screen.jump,u,sub_self,map_zero]

end Trial

#print axioms Trial.bound
#print axioms Trial.action
#print axioms Trial.hidden
end Spatial
end ObliqueWilson.Time.Staple.Radius

import RadiusStatic

/-! The supply of rotation estimates costs C regardless of how it
is distributed over the moving planes. No regularity in time is required. -/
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

open Sweep
variable {a b s : ℕ} {C δ : ℝ}

theorem compare (left : 3 ≤ a) (start : a+2 ≤ b) (right : b+s+3 ≤ N)
    (nn : 0 ≤ C) (w : Supply β N a b s C δ) :
    Estimate β (wallsAt N a (b+s)) (wallsAt N a b) (planes N {a}) (C+1) δ := by
  intro x y h t bd
  obtain ⟨r,e,l⟩ := w
  have z := sum_le_sum (s:=range s) fun i m =>
    use_test β left start right h bd (l i (mem_range.mp m))
  rw [← sum_mul] at z
  have m := mul_le_mul_of_nonneg_left (z.trans (Sweep.telescope β left start right h)) nn
  rw [← mul_assoc] at m
  have v : Q β x - Q β (readAt β a b x) ≤ Q β (x-y) := Strip.optimal β _ x y t
  have u : spread β a (readAt β a b x) - δ ≤ C * (Q β x - Q β (readAt β a b x)) := by
    rcases le_total (spread β a (readAt β a b x) - δ) 0 with d|d
    · exact d.trans (mul_nonneg nn (sub_nonneg.mpr (Strip.ceiling β _ x)))
    exact (le_mul_of_one_le_left d e).trans m
  rw [spread,Sweep.retain] at u
  change Q β x - Q β (baseAt β a x) ≤ _
  linarith only [u,mul_le_mul_of_nonneg_left v (add_nonneg nn zero_le_one)]

variable {B d : ℕ} {τ : ℝ}

theorem interval (per : N = 2*B) (size : 12 ≤ B) (room : 2*(d+s) ≤ B)
    (nn : 0 ≤ C) (e : 4*δ < τ) (h : Supply β N 3 (3+(B+d)) s C δ) :
    Route β N B τ d (d+s) (Sweep.rateAt C) := by
  have z := Sweep.decisions β (Spatial.compare β (by omega) (by omega) (by omega) nn h) e
  have u := Triple.shift_pair (N:=N) (t:=3) (a:=0) (b:=B+d+s) (by omega) (by omega)
  have v := Triple.shift_pair (N:=N) (t:=3) (a:=0) (b:=B+d) (by omega) (by omega)
  have a := Triple.shift_one (N:=N) (t:=3) (a:=0) (by omega)
  rw [show 3 + (B+d+s) = 3+(B+d)+s by omega] at u
  apply Route.edge (k:=4*(C+1)) (by linarith only [nn])
  exact Radius.transport β (Triple.undo_carries u) (Triple.undo_carries v)
    (Triple.undo_carries a) z

#print axioms compare
#print axioms interval
end Spatial
end ObliqueWilson.Time.Staple.Radius

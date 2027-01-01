import RadiusDetect

/-! A comparison on each strip without a slowly changing forecast.
All other strips may be skipped. The count is taken on the
finite lattice and needs no independence. -/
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

variable {B s m d : ℕ} {C δ τ : ℝ}

def stalled (N : ℕ) [NeZero N] (B s : ℕ) (C δ : ℝ) (d : ℕ) : Prop :=
  ∃ f : Obs G N, Slow β 3 (3+(B+d*s)) s C δ f

open scoped Classical in
def good (N : ℕ) [NeZero N] (B s m : ℕ) (C δ : ℝ) :=
  (range m).filter (fun d => ¬ stalled β N B s C δ d)

theorem mem_good : d ∈ good β N B s m C δ ↔ d < m ∧ ¬ stalled β N B s C δ d := by
  simp only [good,mem_filter,mem_range]

theorem cross (per : N = 2*B) (size : 12 ≤ B) (room : 2*(d*s+s) ≤ B)
    (nn : 0 ≤ C) (e : 4*δ < τ) (h : ¬ stalled β N B s C δ d) :
    Route β N B τ (d*s) (d*s+s) (rateAt C) := by
  have t : Estimate β (wallsAt N 3 (3+(B+d*s)+s)) (wallsAt N 3 (3+(B+d*s)))
      (planes N {3}) (C+1) δ :=
    by_contra fun v => h (slow β (by omega) (by omega) (by omega) nn v)
  have u := Triple.shift_pair (N:=N) (t:=3) (a:=0) (b:=B+d*s+s) (by omega) (by omega)
  have v := Triple.shift_pair (N:=N) (t:=3) (a:=0) (b:=B+d*s) (by omega) (by omega)
  have a := Triple.shift_one (N:=N) (t:=3) (a:=0) (by omega)
  rw [show 3 + (B+d*s+s) = 3+(B+d*s)+s by omega] at u
  apply Route.edge (k:=4*(C+1)) (by linarith only [nn])
  exact Radius.transport β (Triple.undo_carries u) (Triple.undo_carries v)
    (Triple.undo_carries a) (Sweep.decisions β t e)

theorem skips (per : N = 2*B) (size : 12 ≤ B) (room : 2*(m*s) ≤ B)
    (nn : 0 ≤ C) (e : 4*δ < τ) :
    Route β N B τ 0 (m*s) (rateAt C ^ (good β N B s m C δ).card) := by
  classical
  induction m with
  | zero =>
    simp only [zero_mul,good,range_zero,filter_empty,card_empty,pow_zero]
    exact .skip _ _ le_rfl
  | succ m ih =>
    rw [Nat.succ_mul m s] at room ⊢
    have l := ih (by omega)
    have a : m ∉ good β N B s m C δ := fun h => (lt_irrefl m) ((mem_good β).mp h).1
    unfold good at a l ⊢
    rw [range_add_one,filter_insert]
    split
    next h =>
      rw [card_insert_of_notMem a,pow_succ]
      exact .chain l (cross β per size room nn e h)
    simpa only [mul_one] using Route.chain l (Route.skip _ _ (Nat.le_add_right _ s))

#print axioms mem_good
#print axioms cross
#print axioms skips
end Spatial
end ObliqueWilson.Time.Staple.Radius

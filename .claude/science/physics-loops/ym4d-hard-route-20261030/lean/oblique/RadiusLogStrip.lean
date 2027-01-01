import RadiusRawTables

/-! Sum the relative cost on an entire outward strip
by telescoping log variances. The two endpoints can be far
apart on the physical scale. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace CloverPath
open Sweep

variable {B t r y : ℕ} {C : ℝ}

theorem log_left (lo : 3 ≤ t) (wide : t+t+2 ≤ y) (hi : y+3 ≤ N)
    (p : ∀ i ≤ t, 0 < excessL β N t y i) :
    ∑ i ∈ range t, rateL β N t y i ≤
      Real.log (excessL β N t y 0) - Real.log (excessL β N t y t) := by
  let w := excessL β N t y
  rw [← sum_range_sub' (fun i => Real.log (w i)) t]
  apply sum_le_sum
  intro i a
  rw [mem_range] at a
  refine log_step (p (i+1) a) (p i a.le) ?_
  unfold w excessL
  rw [sub_sub_sub_cancel_right]
  exact peel β (by omega) (by omega) hi (by omega) (by omega) le_rfl (by omega) (by omega)

theorem all_excess (per : N = 2*B) (lo : 4 ≤ t) (room : 4*(t+t)+6 ≤ B)
    (pin : signal β N (t+t)/2 ≤ pinQ β N (t+t))
    (drop : 4 * signal β N (2*(t+t)) < signal β N (t+t))
    (l : 2*(t+t) ≤ y) (u : y ≤ B+t) (i : ℕ) (a : i ≤ t) :
    signal β N (t+t)/4 < excessL β N t y i := by
  have h := (upper β per lo room l u).2
  have k : pinQ β N (t+t) ≤ pairQ β N (t+i) y :=
    (either_pin β (N:=N) (t+t) y).1.trans
      (compare β (by omega) (by omega) (by omega) (by omega) (by omega) le_rfl)
  unfold excessL
  linarith only [k,pin,h,drop]

#print axioms log_left
#print axioms all_excess
end CloverPath
end ObliqueWilson.Time.Staple.Radius

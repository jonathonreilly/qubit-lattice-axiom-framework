import RadiusNoiseCell

/-! A translate of the closed three-slice cell by a displacement other than zero or one step in either direction omits time four. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

def away (u : ZMod N) := u ≠ 0 ∧ u ≠ 1 ∧ u ≠ -1

variable (hn : 8 ≤ N)
theorem misses {u : ZMod N} (h : away u) (x : Site N) (hx : (cell hn).closed.has x) :
    (cell hn).around.has (Pi.single 2 u + x) := by
  rw [Slab.in_closed] at hx
  rw [Slab.in_around,Pi.add_apply,Pi.single_eq_same]
  change 3 ≤ (x 2).val ∧ (x 2).val ≤ 5 at hx
  change (u + x 2).val ≤ 3 ∨ 5 ≤ (u + x 2).val
  by_contra c
  have k : (u + x 2).val = 4 := by omega
  have r : u + x 2 = 4 := by
    rw [← ZMod.natCast_zmod_val (u+x 2),k]
    norm_num
  have a := ZMod.natCast_zmod_val (x 2)
  rcases (show (x 2).val = 3 ∨ (x 2).val = 4 ∨ (x 2).val = 5 by omega) with v|v|v
  · apply h.2.1
    rw [v] at a
    push_cast at a
    linear_combination r + a
  · apply h.1
    rw [v] at a
    push_cast at a
    linear_combination r + a
  apply h.2.2
  rw [v] at a
  push_cast at a
  linear_combination r + a

theorem elsewhere {u : ZMod N} (h : away u) (a : (cell hn).closed.reads f) :
    (cell hn).around.reads (slide 2 u f) := by
  intro U V
  apply Band.same_kept (cell hn).depth a
  intro x hx
  exact if_pos (show (cell hn).around.k ((cell hn).depth.r (Pi.single 2 u+x)) = true
    from misses hn h x hx)

theorem forecast_closed : (cell hn).closed.reads (forecast β hn) := by
  refine (both (cell hn)).reads_mono _ ?_ (forecast_on β hn)
  intro x hx
  rw [at_both] at hx
  rw [Slab.in_closed]
  have := (cell hn).span
  omega

#print axioms misses
#print axioms elsewhere
#print axioms forecast_closed
end Noise
end ObliqueWilson.Time.Staple.Radius

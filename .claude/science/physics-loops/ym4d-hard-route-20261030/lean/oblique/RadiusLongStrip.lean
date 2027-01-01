import RadiusLogStrip

/-! With a bounded ratio on one dyadic interval, either
every distant pin gives a bounded sum across that interval or
the excess stays large along the return arc. -/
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

def Alternative (N : ℕ) [NeZero N] (B t : ℕ) (C : ℝ) : Prop :=
  (∀ y, 2*(t+t) ≤ y → y ≤ B+t →
    (∀ i ≤ t, signal β N (t+t)/4 < excessL β N t y i) ∧
      ∑ i ∈ range t, rateL β N t y i < Real.log (4*C)) ∨
  Far β N B (t+t) (signal β N (t+t)/2)

theorem alternative (per : N = 2*B) (lo : 4 ≤ t) (room : 4*(t+t)+6 ≤ B)
    (p : 0 < signal β N (t+t)) (a : signal β N t < C * signal β N (t+t))
    (drop : 4 * signal β N (2*(t+t)) < signal β N (t+t)) :
    Alternative β N B t C := by
  rcases le_or_gt (signal β N (t+t)/2) (pinQ β N (t+t)) with pin|pin
  · left
    intro y l u
    have k := all_excess β per lo room pin drop l u
    have h := fun i w => (show 0 < signal β N (t+t)/4 by linarith only [p]).trans (k i w)
    refine ⟨k,(log_left β (by omega) (by omega) (by omega) h).trans_lt ?_⟩
    have e : excessL β N t y 0 < C * signal β N (t+t) := by
      rw [excessL,Nat.add_zero]
      exact ((sub_le_self _ (Columns.nonneg β _)).trans (upper β per lo room l u).1).trans_lt a
    rw [← Real.log_div (h 0 (by omega)).ne' (h t le_rfl).ne']
    apply Real.log_lt_log (div_pos (h _ (Nat.zero_le _)) (h _ le_rfl))
    rw [div_lt_iff₀ (h _ le_rfl)]
    have cp := pos_of_mul_pos_left ((h 0 (by omega)).trans e) p.le
    linarith only [e,mul_lt_mul_of_pos_left (k t le_rfl) cp]
  right
  intro m fit
  apply right_sum β (by omega) (by omega) fit (half_pos p)
  rw [excessR,Nat.add_zero,pairQ,Triple.opposite β per (by omega) (by omega) Shear.odd]
  unfold signal at *
  linarith only [pin]

#print axioms alternative
end CloverPath
end ObliqueWilson.Time.Staple.Radius

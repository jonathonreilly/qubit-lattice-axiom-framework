import RadiusRelative

/-! A bound for every prefix of the return arc. It reaches
the last admissible plane of the Wilson slab. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace CloverPath
open Sweep

variable {B s a b t r j y i m : ℕ} {δ q ε : ℝ}

theorem right_sum (lo : 3 ≤ r) (gap : r+2 ≤ y) (room : y+m+3 ≤ N)
    (pos : 0 < δ) (h : δ < excessR β N r y 0) :
    (∀ i ≤ m, δ < excessR β N r y i) ∧
      ∑ i ∈ range m, rateR β N r y i < Real.log (4/δ) := by
  let w := excessR β N r y
  have high (i) (l : i ≤ m) : δ < w i := by
    refine h.trans_le (sub_le_sub ?_ le_rfl)
    exact compare β lo (by omega) (by omega) le_rfl (by omega) (by omega)
  refine ⟨high,?_⟩
  have e : (∑ i ∈ range m, rateR β N r y i) ≤
      ∑ i ∈ range m, (Real.log (w (i+1)) - Real.log (w i)) := by
    apply sum_le_sum
    intro i l
    rw [mem_range] at l
    refine log_step (pos.trans (high i l.le)) (pos.trans (high (i+1) l)) ?_
    unfold w excessR
    rw [sub_sub_sub_cancel_right]
    exact peel β lo (by omega) (by omega) le_rfl (by omega) (by omega) (by omega) (by omega)
  rw [sum_range_sub (fun i => Real.log (w i))] at e
  have bound : w m ≤ 4 := (sub_le_self _ (Columns.nonneg β _)).trans
    ((Strip.ceiling β _ _).trans (Shear.moment β N))
  refine e.trans_lt ?_
  rw [Real.log_div (by norm_num) pos.ne']
  have a : Real.log δ < Real.log (w 0) := Real.log_lt_log pos h
  linarith only [Real.log_le_log (pos.trans (high m le_rfl)) bound,a]

def Far (N : ℕ) [NeZero N] (B r : ℕ) (δ : ℝ) : Prop :=
  ∀ m, B+r+m+3 ≤ N →
    (∀ i ≤ m, δ < excessR β N r (B+r) i) ∧
      ∑ i ∈ range m, rateR β N r (B+r) i < Real.log (4/δ)

theorem far (per : N = 2*B) (pos : 0 < ε) (h : Flat β N B s t q δ)
    (single : ε * signal β N t < signal β N (t+s) - pinQ β N (t+s)) :
    Far β N B (t+s) (ε*δ) := by
  have a := h.lo
  have k := h.room
  intro m l
  refine right_sum β (by omega) (by omega) l (mul_pos pos h.reference) ?_
  rw [excessR,Nat.add_zero,pairQ,Triple.opposite β per (by omega) (by omega) Shear.odd]
  exact (mul_lt_mul_of_pos_left (height_bound β per h).1 pos).trans single

#print axioms right_sum
#print axioms far
end CloverPath
end ObliqueWilson.Time.Staple.Radius

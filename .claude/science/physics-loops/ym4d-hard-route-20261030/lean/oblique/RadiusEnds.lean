import RadiusPeel

/-! Accumulate the two costs in the directions appropriate
to the respective moving endpoint. The source is always the clover. -/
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

def leftCost (N : ℕ) [NeZero N] (t y s : ℕ) :=
  ∑ i ∈ range s, lossAt β N (t+i) y (t+i)
def rightCost (N : ℕ) [NeZero N] (t y s : ℕ) :=
  ∑ i ∈ range s, lossAt β N t (y+(i+1)) (y+(i+1))

theorem prepend (lo : 3 ≤ t) (width : t+s+2 ≤ y) (hi : y+3 ≤ N) :
    leftCost β N t y s ≤ pairQ β N t y - pairQ β N (t+s) y := by
  let v := fun i => pairQ β N (t+i) y
  have h : leftCost β N t y s ≤ ∑ i ∈ range s, (v i - v (i+1)) := by
    apply sum_le_sum
    intro i h
    rw [mem_range] at h
    exact peel β (by omega) (by omega) hi (by omega) (by omega) le_rfl (by omega) (by omega)
  rw [sum_range_sub'] at h
  exact h

theorem append (lo : 3 ≤ t) (width : t+2 ≤ y) (hi : y+s+3 ≤ N) :
    rightCost β N t y s ≤ pairQ β N t (y+s) - pairQ β N t y := by
  let v := fun i => pairQ β N t (y+i)
  have h : rightCost β N t y s ≤ ∑ i ∈ range s, (v (i+1) - v i) := by
    apply sum_le_sum
    intro i h
    rw [mem_range] at h
    exact peel β lo (by omega) (by omega) le_rfl (by omega) (by omega) (by omega) (by omega)
  rw [sum_range_sub] at h
  exact h

theorem upper (per : N = 2*B) (lo : 4 ≤ t) (room : 4*(t+s)+6 ≤ B)
    (lower : 2*(t+s) ≤ y) (higher : y ≤ B+t) :
    pairQ β N t y ≤ signal β N t ∧ pinQ β N y ≤ signal β N (2*(t+s)) := by
  constructor
  · exact shadow β per lo (by omega) Shear.odd (by
      intro i h
      simp only [mem_insert,mem_singleton] at h
      omega)
  · exact shadow β per (by omega) (by omega) Shear.odd (by
      intro i h
      rw [mem_singleton] at h
      omega)

#print axioms prepend
#print axioms append
#print axioms upper
end CloverPath
end ObliqueWilson.Time.Staple.Radius

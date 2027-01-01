import RadiusNear

/-! Normalizing each plane's loss by its own variance gives a
logarithmic budget even when a few steps are very expensive. -/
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

def excessL (N : ℕ) [NeZero N] (t y i : ℕ) := pairQ β N (t+i) y - pinQ β N y
def excessR (N : ℕ) [NeZero N] (t y i : ℕ) := pairQ β N t (y+i) - pinQ β N t
def rateL (N : ℕ) [NeZero N] (t y i : ℕ) :=
  lossAt β N (t+i) y (t+i) / excessL β N t y i
def rateR (N : ℕ) [NeZero N] (t y i : ℕ) :=
  lossAt β N t (y+(i+1)) (y+(i+1)) / excessR β N t y (i+1)

theorem log_step {x z d : ℝ} (px : 0 < x) (pz : 0 < z) (h : d ≤ z-x) :
    d/z ≤ Real.log z - Real.log x := by
  have e := Real.log_le_sub_one_of_pos (div_pos px pz)
  rw [Real.log_div px.ne' pz.ne'] at e
  have a := (div_le_iff₀ pz).mpr (show d+x ≤ 1*z by linarith only [h])
  rw [add_div] at a
  linarith only [a,e]

theorem left_sum (per : N = 2*B) (lo : 4 ≤ t) (room : 4*(t+s)+6 ≤ B)
    (pos : 0 < ε*δ) (h : Near β N B s t ε δ) (l : 2*(t+s) ≤ y) (u : y ≤ B+t) :
    (∀ i ≤ s, ε*δ < excessL β N t y i) ∧ ∑ i ∈ range s, rateL β N t y i < 4*ε := by
  have a : 0 < excessL β N t y s := pos.trans (h y l u s le_rfl).1
  refine ⟨fun i hi => (h y l u i hi).1,?_⟩
  have k := (div_lt_iff₀ a).mpr (h y l u s le_rfl).2
  unfold leftCost at k
  rw [sum_div] at k
  refine lt_of_le_of_lt (sum_le_sum ?_) k
  intro i b
  rw [mem_range] at b
  have c : excessL β N t y s ≤ excessL β N t y i :=
    sub_le_sub (compare β (by omega) (by omega) (by omega) (by omega) (by omega) le_rfl) le_rfl
  exact div_le_div_of_nonneg_left (sub_nonneg.mpr (Strip.ceiling β _ _)) a c

#print axioms log_step
#print axioms left_sum
end CloverPath
end ObliqueWilson.Time.Staple.Radius

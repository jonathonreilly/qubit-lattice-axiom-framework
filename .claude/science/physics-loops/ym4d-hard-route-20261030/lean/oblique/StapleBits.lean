import StapleSpectral
import StapleFinite

/-! Discrete layer cake with a uniform error of at most one
for both reconstruction and disagreement. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Binary

def bit (x : ℝ) (i : ℕ) : ℝ := if (i:ℝ)+1 ≤ x then 1 else 0

theorem count {x : ℝ} (p : 0 ≤ x) {n : ℕ} (h : x ≤ n) :
    (∑ i ∈ range n, bit x i) = (⌊x⌋₊:ℝ) := by
  have t : ⌊x⌋₊ ≤ n := by exact_mod_cast (Nat.floor_le p).trans h
  have e : (range n).filter (fun i : ℕ => (i:ℝ)+1 ≤ x) = range ⌊x⌋₊ := by
    ext i
    rw [mem_filter,mem_range,mem_range,← Nat.cast_one (R:=ℝ),← Nat.cast_add,
      ← Nat.le_floor_iff p]
    omega
  unfold bit
  rw [← sum_filter,e]
  simp

theorem approximation {x : ℝ} (p : 0 ≤ x) {n : ℕ} (h : x ≤ n) :
    |x - ∑ i ∈ range n, bit x i| ≤ 1 := by
  rw [count p h,abs_of_nonneg (sub_nonneg.mpr (Nat.floor_le p))]
  linarith only [Nat.lt_floor_add_one x]

theorem ordered {x y : ℝ} (p : 0 ≤ x) (e : x ≤ y) {n : ℕ} (h : y ≤ n) :
    (∑ i ∈ range n, |bit x i - bit y i|) ≤ y-x+1 := by
  have m (i) : |bit x i - bit y i| = bit y i - bit x i := by
    rw [abs_sub_comm]
    apply abs_of_nonneg
    unfold bit
    split_ifs <;> linarith
  simp_rw [m]
  rw [sum_sub_distrib,count (p.trans e) h,count p (e.trans h)]
  linarith only [Nat.floor_le (p.trans e),Nat.lt_floor_add_one x]

theorem disagreement {x y : ℝ} {n : ℕ} (p : 0 ≤ x) (h : x ≤ n) (q : 0 ≤ y) (k : y ≤ n) :
    (∑ i ∈ range n, |bit x i - bit y i|) ≤ |x-y|+1 := by
  rcases le_total x y with a|a
  · rw [abs_sub_comm,abs_of_nonneg (sub_nonneg.mpr a)]
    exact ordered p a k
  rw [abs_of_nonneg (sub_nonneg.mpr a)]
  simp_rw [abs_sub_comm (bit x _)]
  exact ordered q a h

theorem predict {x : ℝ} {n : ℕ} (p : 0 ≤ x) (h : x ≤ n) (y : ℕ → ℝ) :
    |x - ∑ i ∈ range n, y i| ≤ 1 + ∑ i ∈ range n, |bit x i - y i| := by
  refine (abs_sub_le _ (∑ i ∈ range n, bit x i) _).trans (add_le_add (approximation p h) ?_)
  rw [← sum_sub_distrib]
  exact abs_sum_le_sum_abs _ _

#print axioms disagreement
#print axioms predict
end Binary
end ObliqueWilson.Time.Staple

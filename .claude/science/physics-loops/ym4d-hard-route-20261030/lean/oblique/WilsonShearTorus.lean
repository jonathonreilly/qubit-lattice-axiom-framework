import WilsonShearSlice

/-! An operator bound on the entire even Wilson torus,
uniform in the bare coupling. The separated estimate permits
smearing over all three spatial directions at once. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B) (bp : 0 ≤ β)

include per bp
theorem spacetime (c : Site N → ℝ) :
    β^2 * Q β (expand c (clover N)) ≤ 10749563136 * norm2 c := by
  have h (t) (_ : t ∈ univ) : β^2 * Q β (expand (part 2 c t) (clover N)) ≤
      335923848 * norm2 (part 2 c t) := by
    apply Ward.slice β per bp
    intro x hx
    by_contra n
    exact hx (if_neg n)
  have k := mul_le_mul_of_nonneg_left
    (Shear.split β per (j:=2) (Or.inr rfl) c) (sq_nonneg β)
  have a := sum_le_sum h
  rw [← mul_sum,← mul_sum,part_norm] at a
  linarith only [k,a]

variable {c : Site N → ℝ} (hc : Ward.spatial c)
include hc

omit per bp in
theorem on_slice : expand c (clover N) ∈ oddSlab := by
  have h := odd_sum (j:=2) (Or.inr rfl) hc
  rwa [self] at h

theorem slice_sum :
    β^2 * (∑ d ∈ range B,
      |cross β 2 (expand c (clover N)) (expand c (clover N)) (2*d)|) ≤
      5374781568 * norm2 c := by
  have h := summed β per (odd_sum (j:=2) (Or.inr rfl) hc)
  have a : 0 ≤ chi β B 2 (expand c (clover N)) := div_nonneg (nonneg β _) (Nat.cast_nonneg B)
  have p := mul_le_mul_of_nonneg_left h (sq_nonneg β)
  linarith only [p,mul_nonneg (sq_nonneg β) a,Ward.slice β per bp hc]

theorem slice_distance {t : ℕ} (ht : 8 ≤ t) (fit : t ≤ B) :
    ((t:ℝ)-7) * β^2 * |V β (expand c (clover N)) t| ≤ 2687390784 * norm2 c := by
  have a : 0 ≤ chi β B 2 (expand c (clover N)) := div_nonneg (nonneg β _) (Nat.cast_nonneg B)
  have k := mul_le_mul_of_nonneg_left (distance β per (on_slice hc) ht fit) (sq_nonneg β)
  linarith only [k,mul_nonneg (sq_nonneg β) a,Ward.slice β per bp hc]

theorem inverse_four {t : ℕ} (ht : 14 ≤ t) (fit : t ≤ B) (mass : (t:ℝ)^3 * norm2 c ≤ 1) :
    (t:ℝ)^4 * β^2 * |V β (expand c (clover N)) t| ≤ 5374781568 := by
  have h := slice_distance β per bp hc (show 8 ≤ t by omega) fit
  have p : 14 ≤ (t:ℝ) := by exact_mod_cast ht
  have a := mul_le_mul_of_nonneg_right (show (t:ℝ) ≤ 2*((t:ℝ)-7) by linarith)
    (mul_nonneg (sq_nonneg β) (abs_nonneg (V β (expand c (clover N)) t)))
  have k : (t:ℝ) * β^2 * |V β (expand c (clover N)) t| ≤ 5374781568 * norm2 c := by
    linarith only [a,h]
  linarith only [mul_le_mul_of_nonneg_left k (by positivity : 0 ≤ (t:ℝ)^3),mass]

#print axioms spacetime
#print axioms slice_sum
#print axioms slice_distance
#print axioms inverse_four
end ObliqueWilson.Time.Shear

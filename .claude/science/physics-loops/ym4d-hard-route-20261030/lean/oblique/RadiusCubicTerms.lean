import RadiusCubicSign

/-! Expand the normalized compensated polynomial into four normalized boundary pairings. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable (bp : 0 ≤ β) (small : β ≤ 1/100000000000000000000)

def termValue (β : ℝ) (B : ℕ) (N : ℕ) [NeZero N] (k : ℕ) :=
  TraceApprox.coeff (-β) k * pairing β B (marks N) (test k)

include per size bp
theorem four_terms :
    (∫ U, truncated β B U ∂base G N) / Split.Z G N β =
      ∑ k ∈ range 4, termValue β B N k := by
  let D := reduced β B (marks N)
  let H := fun (k : ℕ) (U : Field G N) => D U * (test k U * source U)
  have d : Continuous D := (reduced_rp β per bp _).c
  have c (k : ℕ) (h : k ∈ range 4) : Continuous (H k) :=
    d.mul ((test_price per size (by have := mem_range.mp h; omega : k ≤ 3)).upper.c.mul
      (source_upper per size).c)
  have e (U) : truncated β B U = ∑ k ∈ range 4, TraceApprox.coeff (-β) k * H k U := by
    simp only [truncated,cubic,mul_sum]
    apply sum_congr rfl
    intro k _
    unfold H D test seed
    ring
  simp_rw [e]
  rw [integral_finsetSum _ (fun k h =>
    ((c k h).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)).const_mul _),
    Finset.sum_div]
  apply sum_congr rfl
  intro k _
  rw [integral_const_mul,termValue,pairing,mul_div_assoc]
  rfl

include small
theorem large_term :
    ∃ k ≤ 3, 1/131072 * β^3 ≤ |termValue β B N k| := by
  have h := truncated_sign β per size bp small
  rw [four_terms β per size bp] at h
  by_contra! n
  have k : ∑ i ∈ range 4, |termValue β B N i| < ∑ _ ∈ range 4, 1/131072 * β^3 := by
    exact sum_lt_sum_of_nonempty (by simp)
      (fun i w => n i (by have := mem_range.mp w; omega))
  rw [sum_const,card_range,nsmul_eq_mul,Nat.cast_ofNat] at k
  have l := (neg_le_abs _).trans_lt ((abs_sum_le_sum_abs _ _).trans_lt k)
  linarith only [l,h]


#print axioms four_terms
#print axioms large_term
end Seam
end ObliqueWilson.Time.Staple.Radius

import RadiusContactDiverges

/-! Reindex the residual at one site by the offsets in a fixed box, and count the repeated squared weights on the full torus. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

variable (c : Site N → ℝ)

theorem box_sum (i : Site N) :
    diff β i (Columns.expand c (clover N)) =
      ∑ v ∈ box N, c (i-v) • diff β i (tr (i-v) (clover N)) := by
  simp only [Columns.expand,map_sum,map_smul]
  rw [← Equiv.sum_comp (Equiv.subLeft i)
    (fun x => c x • diff β i (tr x (clover N)))]
  symm
  apply sum_subset (subset_univ _)
  intro v _ hv
  change c (i-v) • diff β i (tr (i-v) (clover N)) = 0
  rw [diff_vanish β i _ (at_base (i-v) i ?_),smul_zero]
  intro w hw e
  exact hv ((add_left_cancel (e.trans (sub_add_cancel i v).symm) : w = v) ▸ hw)

theorem box_all : (∑ i, ∑ v ∈ box N, c (i-v)^2) ≤ 81 * norm2 c := by
  have e (v : Site N) : ∑ i, c (i-v)^2 = norm2 c := by
    simp only [sub_eq_add_neg]
    exact Equiv.sum_comp (Equiv.addRight (-v)) (fun i => (c i)^2)
  rw [sum_comm]
  simp only [e,sum_const,nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast box_card (N:=N))
    (sum_nonneg fun _ _ => sq_nonneg _)

theorem box_estimate (g : Site N → Obs G N) :
    Q β (∑ v ∈ box N, g v) ≤ 81 * ∑ v ∈ box N, Q β (g v) := by
  have v := sum_le_sum (s:=box N) (fun x _ =>
    sum_le_sum (s:=box N) (fun y _ => Columns.two β (g x) (g y)))
  simp only [← mul_sum,sum_add_distrib,sum_const,nsmul_eq_mul] at v
  apply le_trans _ (mul_le_mul_of_nonneg_right
    (show ((box N).card:ℝ) ≤ 81 by exact_mod_cast box_card (N:=N))
    (sum_nonneg fun x _ => nonneg β (g x)))
  rw [Q,bil_sum]
  simp_rw [map_sum]
  linarith only [v]

#print axioms box_sum
#print axioms box_all
#print axioms box_estimate
end Pin
end ObliqueWilson.Time.Staple.Radius

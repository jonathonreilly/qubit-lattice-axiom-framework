import RadiusPinOverlap

/-! Finite overlap bound for a sum of vectors. Count the displacement set, using the translation permutation of the full torus in each summand. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

variable (R : Site N → Obs G N) (D : Finset (Site N))
    (h : ∀ x y, y-x ∉ D → bil β (R x) (R y) = 0)
include h

theorem row_count (x : Site N) :
    bil β (R x) (∑ y, R y) = ∑ v ∈ D, bil β (R x) (R (x+v)) := by
  rw [map_sum,← Equiv.sum_comp (Equiv.addLeft x) (fun y => bil β (R x) (R y))]
  exact (sum_subset (subset_univ D)
    (fun v _ e => h _ _ (by simpa using e))).symm

theorem total_count :
    Q β (∑ y, R y) ≤ (D.card:ℝ) * ∑ x, Q β (R x) := by
  rw [Q,bil_sum]
  simp_rw [row_count β R D h]
  rw [sum_comm]
  have w (v : Site N) : ∑ x, bil β (R x) (R (x+v)) ≤ ∑ x, Q β (R x) := by
    have a := sum_le_sum (s:=univ) fun x _ => Columns.two β (R x) (R (x+v))
    rw [← mul_sum,sum_add_distrib,
      show ∑ x, Q β (R (x+v)) = ∑ x, Q β (R x) from
        Equiv.sum_comp (Equiv.addRight v) (fun x => Q β (R x))] at a
    linarith only [a]
  exact (sum_le_sum (s:=D) fun v _ => w v).trans_eq (by rw [sum_const,nsmul_eq_mul])

theorem energy_count (F : Obs G N) (own : ∀ x, bil β (R x) F = Q β (R x))
    {C : ℝ} (pos : 0 < C) (bd : D.card ≤ C) :
    (∑ x, Q β (R x)) ≤ C * Q β F := by
  have a := (total_count β R D h).trans (mul_le_mul_of_nonneg_right bd
    (sum_nonneg fun x _ => nonneg β (R x)))
  have b := Columns.two β (∑ x, R x) (C • F)
  rw [scaleQ,map_smul,smul_eq_mul,bil_sum] at b
  simp only [own] at b
  apply le_of_mul_le_mul_left _ pos
  linarith only [a,b]

#print axioms row_count
#print axioms total_count
#print axioms energy_count
end Pin
end ObliqueWilson.Time.Staple.Radius

import RadiusProposal

/-! The weighted cost drops even with zero weight on the fixed links. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

variable {w c : Site N → ℝ} {p : ℝ}

theorem descent (wp : ∀ i, 0 ≤ w i) (cp : ∀ i, 0 ≤ c i) (i : Site N)
    (pp : 0 ≤ p) (weak : 16000*|β| * p ≤ 1) (close : ∀ j ∈ nbr i, w j ≤ p*w i) :
    Local.cost w (refresh β i c) ≤ Local.cost w c - w i * c i / 2 := by
  have e (j : Site N) : w j * refresh β i c j =
      w j * c j - (if j = i then w i * c i else 0) +
      (if j ∈ nbr i then w j * (320*|β| * c i) else 0) := by
    by_cases h : i = j
    · subst j
      simp [refresh,mul_ite]
    · simp [refresh,h,Ne.symm h,mul_add,mul_ite]
  unfold Local.cost
  simp_rw [e]
  rw [sum_add_distrib,sum_sub_distrib,sum_ite_eq' _ i,if_pos (mem_univ i),← sum_filter]
  have h := sum_le_sum (s := nbr i) fun j hj =>
    mul_le_mul_of_nonneg_right (close j hj) (show 0 ≤ 320*|β| * c i from mul_nonneg (by positivity) (cp i))
  rw [sum_const,nsmul_eq_mul] at h
  have a : ((nbr i).card:ℝ) ≤ 25 := by exact_mod_cast count_nbr i
  have b := mul_le_mul_of_nonneg_right a (show 0 ≤ p*w i*(320*|β| * c i) from
    mul_nonneg (mul_nonneg pp (wp i)) (mul_nonneg (by positivity) (cp i)))
  have d := mul_le_mul_of_nonneg_right weak (mul_nonneg (wp i) (cp i))
  rw [show univ.filter (fun j => j ∈ nbr i) = nbr i by ext; simp]
  linarith only [h,b,d]

#print axioms descent
end ReturnPath
end ObliqueWilson.Time.Staple.Radius

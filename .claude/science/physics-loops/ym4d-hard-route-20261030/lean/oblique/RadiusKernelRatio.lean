import RadiusFixedRatio

/-! Only the number of removed coordinates enters this partition function comparison. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

theorem kernel_bound (B : ℕ) (s : Slots N) (U : Field G N) :
    |coupling (selected B s) U| ≤ (s.card:ℝ) := by
  have e (i : Face N × Fin 4) (V : Field G N) : |X B i V| ≤ 1 := by
    unfold X
    split
    · exact Response.bound _ _
    norm_num
  have h (i : Face N × Fin 4) : selected B s i U * selected B s i (J U) =
      if i ∈ s then X B i U * X B i (J U) else 0 := by
    by_cases a : i ∈ s <;> simp [selected,a]
  unfold coupling
  simp_rw [h]
  rw [← sum_filter]
  have y : ∀ d : DecidablePred (fun i : Face N × Fin 4 => i ∈ s),
      @Finset.filter _ _ d univ = s := by intro d; ext; simp
  rw [y]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  have k := sum_le_sum (s:=s) fun i _ =>
    mul_le_mul (e i U) (e i (J U)) (abs_nonneg _) zero_le_one
  simpa only [abs_mul,one_mul,sum_const,nsmul_eq_mul,mul_one] using k

include per
theorem ratio (s : Slots N) (U : Field G N) :
    reduced β B s U =
      Real.exp (-β * coupling (selected B s) U) * fixedDensity β B U := by
  rw [← restored β per s,Seam.extend,← mul_assoc,← Real.exp_add,neg_mul,neg_add_cancel,
    Real.exp_zero,one_mul]

include size in
theorem reduced_mass (bp : 0 ≤ β) (s : Slots N) (small : β * s.card ≤ 1) :
    total (reduced β B s) ≤ 3 * Split.Z G N β := by
  have a := reduced_rp β per bp s
  have b := extend_rp β _ (selected_upper per s) a bp
  rw [restored β per s] at b
  rw [← full_mass β per size,total,total,← integral_const_mul]
  refine integral_mono (a.c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    ((b.c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)).const_mul 3) ?_
  intro U
  rw [ratio β per]
  apply mul_le_mul_of_nonneg_right _ (show 0 ≤ fixedDensity β B U from (Real.exp_pos _).le)
  have t : |-β * coupling (selected B s) U| ≤ 1 := by
    rw [abs_mul,abs_neg,abs_of_nonneg bp]
    exact (mul_le_mul_of_nonneg_left (kernel_bound B s U) bp).trans small
  linarith only [(abs_le.mp (Real.abs_exp_sub_one_le t)).2,t]

#print axioms kernel_bound
#print axioms ratio
#print axioms reduced_mass
end Seam
end ObliqueWilson.Time.Staple.Radius

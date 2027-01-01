import Thermal.Travel

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
/-! The common mass at one swap cancels. Its fraction is at least
exp(-b) when the action increase is at most b. -/

def unpaired (x : ℝ) := 1 - Real.exp (-max x 0)

theorem unpaired_cont : Continuous unpaired := by
  unfold unpaired
  fun_prop

theorem unpaired_range (x : ℝ) : 0 ≤ unpaired x ∧ unpaired x ≤ 1 :=
  ⟨sub_nonneg.mpr (Real.exp_le_one_iff.mpr (neg_nonpos.mpr (le_max_right ..))),
    sub_le_self _ (Real.exp_pos _).le⟩

theorem unpaired_match (x : ℝ) :
    Real.exp (-x) * (1 - unpaired (-x)) = 1 - unpaired x := by
  simp only [unpaired,sub_sub_cancel,← Real.exp_add]
  congr 1
  rcases le_total 0 x with h|h
  · rw [max_eq_left h,max_eq_right (by linarith : -x ≤ 0)]
    ring
  rw [max_eq_right h,max_eq_left (by linarith : 0 ≤ -x)]
  ring

theorem unpaired_prod {d : ℕ} {b : ℝ} (D : Fin d → ℝ)
    (hs : ∑ i, max (D i) 0 ≤ d*b) :
    ∏ i, unpaired (D i) ≤ Real.exp (-(d * Real.exp (-b))) := by
  have h (i : Fin d) : Real.exp (-b) * (b - max (D i) 0 + 1) ≤
      Real.exp (-max (D i) 0) := by
    refine (mul_le_mul_of_nonneg_left (Real.add_one_le_exp (b - max (D i) 0))
      (Real.exp_pos (-b)).le).trans_eq ?_
    rw [← Real.exp_add]
    ring_nf
  have hsum := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  rw [← Finset.mul_sum,Finset.sum_add_distrib,Finset.sum_sub_distrib] at hsum
  simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul] at hsum
  refine le_trans (Finset.prod_le_prod (fun i _ => (unpaired_range (D i)).1)
    (g := fun i => Real.exp (-Real.exp (-max (D i) 0))) (fun i _ => ?_)) ?_
  · unfold unpaired
    linarith only [Real.add_one_le_exp (-Real.exp (-max (D i) 0))]
  rw [← Real.exp_sum,Finset.sum_neg_distrib,Real.exp_le_exp]
  linarith only [hsum,mul_le_mul_of_nonneg_left hs (Real.exp_pos (-b)).le]

#print axioms unpaired_cont
#print axioms unpaired_range
#print axioms unpaired_match
#print axioms unpaired_prod
end
end GapChain.Thermal

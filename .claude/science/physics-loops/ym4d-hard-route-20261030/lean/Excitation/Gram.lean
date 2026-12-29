import Mathlib

/-! A norm estimate on linear combinations with summable off-diagonal
matrix entries. Indices and coefficients are arbitrary. -/

open scoped InnerProductSpace

namespace Excitation
noncomputable section

def weight (k : ℤ) : ℝ := ((k:ℝ)^2)⁻¹
def cost : ℝ := ∑' k : ℤ, weight k

theorem weight_nonneg (k : ℤ) : 0 ≤ weight k := inv_nonneg.mpr (sq_nonneg _)

theorem weight_flip (k j : ℤ) : weight (k-j) = weight (j-k) := by
  simp only [weight,Int.cast_sub,sub_sq_comm (k:ℝ) (j:ℝ)]

theorem cost_nonneg : 0 ≤ cost := tsum_nonneg weight_nonneg

theorem row (s : Finset ℤ) (k : ℤ) : ∑ i ∈ s, weight (i-k) ≤ cost := by
  have hi : Function.Injective (fun i : ℤ => i-k) := by
    intro i j he
    dsimp only at he
    omega
  have h : Summable weight := by
    change Summable (fun n : ℤ => ((n:ℝ)^2)⁻¹)
    simpa only [one_div] using Real.summable_one_div_int_pow.mpr (show 1 < 2 by decide)
  rw [← Finset.sum_image hi.injOn]
  exact h.sum_le_tsum _ (fun i _ => weight_nonneg i)

def energy (s : Finset ℤ) (c : ℤ → ℂ) : ℝ := ∑ i ∈ s, ‖c i‖ ^ 2

theorem schur (s : Finset ℤ) (c : ℤ → ℂ) :
    ∑ i ∈ s, ∑ j ∈ s, ‖c i‖ * ‖c j‖ * weight (j-i) ≤ cost * energy s c := by
  let F (i j : ℤ) := ‖c i‖^2 * weight (j-i)
  have hf : ∑ i ∈ s, ∑ j ∈ s, F i j ≤ cost * energy s c := by
    rw [energy,mul_comm,Finset.sum_mul]
    apply Finset.sum_le_sum
    intro i _
    unfold F
    rw [← Finset.mul_sum]
    exact mul_le_mul_of_nonneg_left (row s i) (sq_nonneg _)
  calc
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, (F i j + F j i) / 2 := by
      refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
      unfold F
      rw [weight_flip i j, ← add_mul, mul_div_right_comm]
      exact mul_le_mul_of_nonneg_right (by nlinarith [sq_nonneg (‖c i‖-‖c j‖)]) (weight_nonneg _)
    _ ≤ _ := by
      simp only [← Finset.sum_div,Finset.sum_add_distrib]
      rw [Finset.sum_comm (f := fun i j => F j i)]
      linarith

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def combo (y : ℤ → E) (s : Finset ℤ) (c : ℤ → ℂ) : E := ∑ i ∈ s, c i • y i

theorem deviation (s : Finset ℤ) (c : ℤ → ℂ) (g : ℤ → ℤ → ℝ) {b d : ℝ}
    (hb : 0 ≤ b) (hd : ∀ i, g i i = d * ‖c i‖^2)
    (h : ∀ i j, i ≠ j → |g i j| ≤ b * (‖c i‖ * ‖c j‖ * weight (j-i))) :
    |(∑ i ∈ s, ∑ j ∈ s, g i j) - d * energy s c| ≤ b * cost * energy s c := by
  let e (i j : ℤ) := if i = j then d * ‖c i‖^2 else 0
  have hdiag : d * energy s c = ∑ i ∈ s, ∑ j ∈ s, e i j := by
    rw [energy,Finset.mul_sum]
    exact Finset.sum_congr rfl fun i hi => by simp [e,hi]
  rw [hdiag,← Finset.sum_sub_distrib]
  simp only [← Finset.sum_sub_distrib]
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
  have endbound := mul_le_mul_of_nonneg_left (schur s c) hb
  rw [← mul_assoc b] at endbound
  refine le_trans ?_ endbound
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun j _ => ?_
  by_cases he : i = j
  · subst j
    simpa [e,hd] using mul_nonneg hb (mul_nonneg (mul_nonneg (norm_nonneg (c i))
      (norm_nonneg (c i))) (weight_nonneg (i-i)))
  · simpa only [e,if_neg he,sub_zero] using h i j he

theorem gram (y : ℤ → E) {b d : ℝ} (hb : 0 ≤ b)
    (hd : ∀ i, ‖y i‖^2 = d)
    (h : ∀ i j, i ≠ j → ‖⟪y i,y j⟫_ℂ‖ ≤ b * weight (j-i))
    (s : Finset ℤ) (c : ℤ → ℂ) :
    |‖combo y s c‖^2 - d * energy s c| ≤ b * cost * energy s c := by
  let g (i j : ℤ) := (⟪c i • y i,c j • y j⟫_ℂ).re
  have heq : ‖combo y s c‖^2 = ∑ i ∈ s, ∑ j ∈ s, g i j := by
    rw [← inner_self_eq_norm_sq (𝕜 := ℂ)]
    change (⟪combo y s c,combo y s c⟫_ℂ).re = _
    simp only [combo,sum_inner,inner_sum,Complex.re_sum,g]
    exact Finset.sum_comm
  rw [heq]
  refine deviation s c g hb (fun i => ?_) (fun i j he => ?_)
  · unfold g
    exact (inner_self_eq_norm_sq (𝕜 := ℂ) _).trans (by rw [norm_smul,mul_pow,hd,mul_comm])
  · unfold g
    apply le_trans (Complex.abs_re_le_norm _)
    rw [inner_smul_left,inner_smul_right,norm_mul,norm_mul,Complex.norm_conj]
    calc
      _ ≤ ‖c i‖ * (‖c j‖ * (b * weight (j-i))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (h i j he)
          (norm_nonneg _)) (norm_nonneg _)
      _ = _ := by ring

#print axioms weight_nonneg
#print axioms weight_flip
#print axioms cost_nonneg
#print axioms row
#print axioms schur
#print axioms deviation
#print axioms gram
end
end Excitation

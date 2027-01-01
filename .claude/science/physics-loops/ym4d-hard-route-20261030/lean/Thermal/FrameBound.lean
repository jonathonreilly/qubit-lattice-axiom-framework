import Thermal.Traces

/-! A quantitative dimension bound for five SU(2) matrices. Regard
each one as a vector of four complex entries of squared norm two. -/

namespace GapChain.Thermal
open Wilson Finset
open scoped Matrix ComplexConjugate
noncomputable section

theorem trace_square {I : Type*} [Fintype I] (A : Matrix I I ℂ) :
    (A * Aᴴ).trace.re = ∑ i, ∑ j, ‖A i j‖^2 := by
  simp only [Matrix.trace,Matrix.diag_apply,Matrix.mul_apply,Matrix.conjTranspose_apply,
    Complex.re_sum,Complex.star_def,Complex.mul_conj,Complex.ofReal_re,Complex.sq_norm]

theorem trace_lower {I : Type*} [Fintype I] (A : Matrix I I ℂ) :
    A.trace.re ^ 2 ≤ Fintype.card I * (A * Aᴴ).trace.re := by
  rw [trace_square,Matrix.trace,Complex.re_sum]
  have h : (∑ i, (A i i).re)^2 ≤ ((univ : Finset I).card : ℝ) * ∑ i, (A i i).re^2 :=
    sq_sum_le_card_mul_sum_sq
  rw [card_univ] at h
  refine h.trans (mul_le_mul_of_nonneg_left (sum_le_sum fun i _ => ?_) (Nat.cast_nonneg _))
  refine le_trans ?_ (single_le_sum (f := fun j => ‖A i j‖^2) (fun j _ => sq_nonneg _)
    (mem_univ i))
  rw [Complex.sq_norm,Complex.normSq_apply]
  linarith only [sq_nonneg (A i i).im]

theorem frame_bound (g : Fin 5 → SU2) :
    25 ≤ ∑ i, ∑ j, ‖tr2 (g i * (g j)⁻¹)‖^2 := by
  let A : Matrix (Fin 5) (Fin 2 × Fin 2) ℂ := fun i k => (g i).val k.1 k.2
  have he (i j) : (A * Aᴴ) i j = tr2 (g i * (g j)⁻¹) := by
    change _ = ((g i).val * (g j).valᴴ).trace
    rw [Matrix.mul_apply,Fintype.sum_prod_type]
    simp only [Matrix.conjTranspose_apply]
    simp [A,Matrix.mul_apply,Matrix.trace]
  have ht : (A * Aᴴ).trace = 10 := by
    have h : tr2 1 = 2 := by
      change (1 : Matrix (Fin 2) (Fin 2) ℂ).trace = 2
      norm_num
    simp only [Matrix.trace,Matrix.diag_apply,he,mul_inv_cancel,h]
    norm_num
  have hc : ((Aᴴ * A) * (Aᴴ * A)ᴴ).trace = ((A * Aᴴ) * (A * Aᴴ)ᴴ).trace := by
    simp only [Matrix.conjTranspose_mul,Matrix.conjTranspose_conjTranspose]
    rw [← Matrix.mul_assoc,Matrix.trace_mul_comm _ A]
    simp only [Matrix.mul_assoc]
  have h := trace_lower (Aᴴ * A)
  rw [Matrix.trace_mul_comm Aᴴ A,ht,hc,trace_square] at h
  simp only [he] at h
  norm_num at h
  linarith only [h]

def offTrace (g : Fin 5 → SU2) (i j : Fin 5) :=
  if i = j then (0:ℂ) else tr2 (g i * (g j)⁻¹)

theorem off_diagonal (g : Fin 5 → SU2) : 5 ≤ ∑ i, ∑ j, ‖offTrace g i j‖^2 := by
  have h (i j : Fin 5) :
      ‖tr2 (g i * (g j)⁻¹)‖^2 = ‖offTrace g i j‖^2 + if i = j then 4 else 0 := by
    by_cases hi : i = j
    · have he : tr2 1 = 2 := by
        change (1 : Matrix (Fin 2) (Fin 2) ℂ).trace = 2
        norm_num
      norm_num [offTrace,hi,he]
    · simp [offTrace,hi]
  have hh := frame_bound g
  simp only [h,sum_add_distrib,sum_ite_eq,mem_univ,if_true,sum_const,card_univ,
    Fintype.card_fin,nsmul_eq_mul] at hh
  norm_num at hh
  linarith only [hh]

#print axioms trace_square
#print axioms trace_lower
#print axioms frame_bound
#print axioms off_diagonal
end
end GapChain.Thermal

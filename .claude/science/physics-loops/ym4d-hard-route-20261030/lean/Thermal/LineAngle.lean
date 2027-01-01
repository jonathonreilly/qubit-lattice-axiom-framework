import Thermal.Alternating

namespace GapChain.Thermal
open Wilson
noncomputable section

open scoped Matrix ComplexConjugate

theorem trace_sum_inv (u : SU2) :
    u.val.trace = (↑(2 * halfTrace u : ℝ) : ℂ) ∧
    u.val + (u⁻¹).val = (↑(2 * halfTrace u : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
  let a := u.val
  have hd : a.det = 1 := u.property.2
  have hm : (a.trace • (1 : Matrix (Fin 2) (Fin 2) ℂ) - a) * a = 1 := by
    rw [Matrix.det_fin_two] at hd
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply,Fin.sum_univ_two,Matrix.trace] <;> first | ring1 | linear_combination hd
  have hu : a + (u⁻¹).val = a.trace • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
    have hi : a * (u⁻¹).val = 1 := congrArg Subtype.val (mul_inv_cancel u)
    have he := congrArg (fun x => x * (u⁻¹).val) hm
    rw [Matrix.mul_assoc,hi,mul_one,one_mul] at he
    rw [← he,add_sub_cancel]
  have h : conj a.trace = a.trace := by
    have he := congrArg Matrix.trace hu
    rw [Matrix.trace_add,Matrix.trace_smul,Matrix.trace_one] at he
    change a.trace + aᴴ.trace = _ at he
    rw [Matrix.trace_conjTranspose] at he
    simp only [Fintype.card_fin,Nat.cast_ofNat,smul_eq_mul,Complex.star_def] at he
    linear_combination he
  have hr : (↑(2 * halfTrace u : ℝ) : ℂ) = a.trace := by
    change (↑(2 * (a.trace.re/2) : ℝ) : ℂ) = _
    rw [mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0)]
    apply Complex.ext
    · rfl
    have ht := congrArg Complex.im h
    rw [Complex.conj_im] at ht
    rw [Complex.ofReal_im]
    linarith
  exact ⟨hr.symm,by rw [hr]; exact hu⟩

theorem trace_midpoint (u a : SU2) :
    halfTrace (u*a) + halfTrace (u⁻¹*a) = 2 * halfTrace u * halfTrace a := by
  change (u.val * a.val).trace.re / 2 + ((u⁻¹).val * a.val).trace.re / 2 = _
  rw [← add_div,← Complex.add_re,← Matrix.trace_add,← add_mul,(trace_sum_inv u).2,
    smul_mul_assoc,one_mul,Matrix.trace_smul,smul_eq_mul,Complex.mul_re,
    Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]
  unfold halfTrace
  ring

#print axioms trace_sum_inv
#print axioms trace_midpoint
end
end GapChain.Thermal

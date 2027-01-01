import Thermal.LineAngle

namespace GapChain.Thermal
open Wilson
noncomputable section

open scoped Matrix ComplexConjugate

theorem unit_plus (u : SU2) :
    (1+u.val)ᴴ * (1+u.val) = (↑(2+2*halfTrace u : ℝ):ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
    (1+u.val).det = (↑(2+2*halfTrace u : ℝ):ℂ) := by
  have hd : u.val.det = 1 := u.property.2
  constructor
  · rw [Matrix.conjTranspose_add,Matrix.conjTranspose_one,add_mul,one_mul,mul_add,mul_one,
      show u.valᴴ * u.val = 1 from u.property.1.1]
    rw [show (1+u.val)+(u.valᴴ+1) = (1+1)+(u.val+(u⁻¹).val) by
      change (1+u.val)+(u.valᴴ+1) = (1+1)+(u.val+u.valᴴ)
      abel,(trace_sum_inv u).2,Complex.ofReal_add,Complex.ofReal_ofNat,add_smul,two_smul]
  · have ht := (trace_sum_inv u).1
    simp only [Matrix.trace,Fin.sum_univ_two,Matrix.diag_apply] at ht
    rw [Matrix.det_fin_two] at hd
    simp [Matrix.det_fin_two]
    push_cast at ht
    linear_combination hd + ht

theorem normalized_unit (u : SU2) {r : ℝ} (hr : 0 < r) (he : r^2 = 2 + 2*halfTrace u) :
    ((r:ℂ)⁻¹ • (1+u.val)) ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
  obtain ⟨hm,hd⟩ := unit_plus u
  have hn : (r:ℂ) ≠ 0 := by exact_mod_cast hr.ne'
  rw [Matrix.mem_specialUnitaryGroup_iff]
  constructor
  · rw [Unitary.mem_iff]
    have ha : star ((r:ℂ)⁻¹ • (1 + u.val)) * ((r:ℂ)⁻¹ • (1 + u.val)) = 1 := by
      rw [star_smul,star_inv₀,Complex.star_def,Complex.conj_ofReal,
        smul_mul_assoc,mul_smul_comm,Matrix.star_eq_conjTranspose,hm,← he,
        Complex.ofReal_pow,smul_smul,smul_smul]
      rw [show (r:ℂ)⁻¹ * (r:ℂ)⁻¹ * (r:ℂ)^2 = 1 by field_simp,one_smul]
    exact ⟨ha,mul_eq_one_comm.mp ha⟩
  · rw [Matrix.det_smul,Fintype.card_fin,hd,← he,Complex.ofReal_pow,inv_pow,inv_mul_cancel₀
      (pow_ne_zero _ hn)]

#print axioms unit_plus
#print axioms normalized_unit
end
end GapChain.Thermal

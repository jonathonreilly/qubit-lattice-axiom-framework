import Thermal.DyadicTurn

namespace GapChain.Thermal
open Wilson
noncomputable section

open scoped Matrix

def sideTurn : SU2 :=
  ⟨!![0, 1; -1, 0],by
    rw [Matrix.mem_specialUnitaryGroup_iff]
    constructor
    · rw [Unitary.mem_iff]
      constructor <;> ext i j <;> fin_cases i <;> fin_cases j <;>
        simp [Matrix.mul_apply,Matrix.star_eq_conjTranspose,Fin.sum_univ_two]
    · norm_num [Matrix.det_fin_two]⟩

theorem turn_pair_positive (u : SU2) :
    ∃ a b : SU2, 0 ≤ halfTrace a ∧ 0 ≤ halfTrace b ∧ a*b = u := by
  have hz : halfTrace sideTurn = 0 := by simp [sideTurn,halfTrace,Matrix.trace,Fin.sum_univ_two]
  by_cases h : 0 ≤ halfTrace (sideTurn⁻¹*u)
  · exact ⟨sideTurn,_,hz.ge,h,mul_inv_cancel_left _ _⟩
  have he := trace_midpoint sideTurn u
  rw [hz] at he
  exact ⟨sideTurn⁻¹,sideTurn*u,by rw [halfTrace_inv,hz],by linarith,inv_mul_cancel_left _ _⟩

theorem turn_difference (u v : SU2) :
    halfTrace (u*v) + halfTrace (u⁻¹*v) ≥ 2 * halfTrace v - 2 * (1 - halfTrace u) := by
  rw [trace_midpoint]
  linarith only [mul_nonneg (sub_nonneg.mpr (halfTrace_le_one u))
    (sub_nonneg.mpr (halfTrace_le_one v))]

#print axioms turn_pair_positive
#print axioms turn_difference
end
end GapChain.Thermal

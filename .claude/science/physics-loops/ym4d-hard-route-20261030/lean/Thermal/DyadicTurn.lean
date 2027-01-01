import Thermal.LineRoot

namespace GapChain.Thermal
open Wilson
noncomputable section

open scoped Matrix

def turnSize (g : SU2) := (1 - halfTrace g)/(1 + halfTrace g)

theorem half_turn (u : SU2) (hu : 0 ≤ halfTrace u) :
    ∃ g : SU2, g^2 = u ∧ 0 ≤ halfTrace g ∧ 4 * turnSize g ≤ turnSize u := by
  let r := Real.sqrt (2 + 2*halfTrace u)
  have hr : 0 < r := by unfold r; positivity
  have he : r^2 = 2 + 2*halfTrace u := Real.sq_sqrt (by positivity)
  let g : SU2 := ⟨_,normalized_unit u hr he⟩
  have hm : g⁻¹ * u = g := by
    apply Subtype.ext
    change ((r:ℂ)⁻¹ • (1+u.val))ᴴ * u.val = (r:ℂ)⁻¹ • (1+u.val)
    rw [Matrix.conjTranspose_smul,star_inv₀,Complex.star_def,Complex.conj_ofReal,smul_mul_assoc,
      Matrix.conjTranspose_add,Matrix.conjTranspose_one,add_mul,one_mul,
      show u.valᴴ*u.val = 1 from u.property.1.1,add_comm]
  have ht : 2*halfTrace g = r := by
    have ht := (trace_sum_inv g).1
    change ((r:ℂ)⁻¹ • (1+u.val)).trace = _ at ht
    rw [Matrix.trace_smul,Matrix.trace_add,Matrix.trace_one,(trace_sum_inv u).1,
      Fintype.card_fin,smul_eq_mul] at ht
    have hs : r⁻¹ * (2 + 2*halfTrace u) = 2*halfTrace g := by exact_mod_cast ht
    rw [← he, sq, inv_mul_cancel_left₀ hr.ne'] at hs
    exact hs.symm
  have hl : 1 ≤ r := by nlinarith
  have hh : r ≤ 2 := by nlinarith [halfTrace_le_one u]
  refine ⟨g,?_,by linarith,?_⟩
  · rw [sq]
    exact ((inv_mul_eq_iff_eq_mul).mp hm).symm
  · have hq : 0 ≤ halfTrace g := by linarith
    have hz : 1+halfTrace u = 2*halfTrace g^2 := by nlinarith
    have hp := halfTrace_le_one g
    rw [turnSize,turnSize,← mul_div_assoc,div_le_div_iff₀ (by positivity) (by positivity)]
    rw [show halfTrace u = 2*halfTrace g^2-1 by linarith]
    linarith only [mul_nonneg (sq_nonneg (1-halfTrace g)) (show 0 ≤ 1+3*halfTrace g by positivity)]

theorem many_turns (u : SU2) (hu : 0 ≤ halfTrace u) (p : ℕ) :
    ∃ g : SU2, g^(2^p) = u ∧ 0 ≤ halfTrace g ∧ (4:ℝ)^p * turnSize g ≤ turnSize u := by
  induction p generalizing u with
  | zero => exact ⟨u,by simp,hu,by simp⟩
  | succ p ih =>
    obtain ⟨h,hh,ht,he⟩ := half_turn u hu
    obtain ⟨g,hg,hp,hb⟩ := ih h ht
    refine ⟨g,?_,hp,?_⟩
    · rw [pow_succ 2 p,pow_mul,hg,hh]
    · rw [pow_succ]
      linarith only [he,hb]

theorem small_root (u : SU2) (hu : 0 ≤ halfTrace u) (p : ℕ) :
    ∃ g : SU2, g^(2^p) = u ∧ ((2:ℝ)^p)^2 * (1-halfTrace g) ≤ 2 := by
  obtain ⟨g,hg,hs,h⟩ := many_turns u hu p
  refine ⟨g,hg,?_⟩
  have hb : turnSize u ≤ 1 := (div_le_iff₀ (by positivity)).mpr (by linarith)
  have hw := h.trans hb
  rw [turnSize,← mul_div_assoc,div_le_iff₀ (by positivity)] at hw
  rw [← pow_mul,mul_comm p,pow_mul,show (2:ℝ)^2 = 4 by norm_num]
  linarith only [hw,halfTrace_le_one g]

#print axioms half_turn
#print axioms many_turns
#print axioms small_root
end
end GapChain.Thermal

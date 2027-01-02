import Thermal.TwoTurns

namespace GapChain.Thermal
open Wilson
noncomputable section
/-- The midpoint relation for a constant plus a linear functional on SU(2). -/
def RotateAffine (F : SU2 → ℝ) : Prop :=
  ∃ c : ℝ, ∀ u v : SU2, F (u*v) + F (u⁻¹*v) = 2*c + 2*halfTrace u * (F v - c)

theorem rotate_doubling {F : SU2 → ℝ} (h : RotateAffine F)
    (x : SU2) {M : ℝ}
    (hp : |F x - F 1| ≤ M) (hn : |F x⁻¹ - F 1| ≤ M) :
    |F (x^2) - F 1| ≤ 4*M := by
  obtain ⟨c,h⟩ := h
  have h₁ := h x x
  have h₂ := h x 1
  rw [inv_mul_cancel] at h₁
  rw [mul_one,mul_one] at h₂
  have he : F (x^2) - F 1 = (2*halfTrace x+1)*(F x - F 1) + (F x⁻¹ - F 1) := by
    rw [sq]
    linarith only [h₁,h₂]
  have hx := halfTrace_le_one (centerMinus*x)
  rw [halfTrace_centerMinus] at hx
  have ha : |2*halfTrace x + 1| ≤ 3 := abs_le.mpr ⟨by linarith,by linarith [halfTrace_le_one x]⟩
  rw [he]
  refine (abs_add_le ..).trans ?_
  rw [abs_mul]
  linarith only [hn,mul_le_mul ha hp (abs_nonneg _) (by norm_num)]

/-- Both signs of the same small rotation suffice at each scale. -/
theorem rotate_positive {F : SU2 → ℝ} (h : RotateAffine F)
    {p : ℕ} {M : ℝ} (_hm : 0 ≤ M)
    (hh : ∀ x, ((2:ℝ)^p)^2 * (1-halfTrace x) ≤ 2 → |F x - F 1| ≤ M)
    (v : SU2) (hv : 0 ≤ halfTrace v) : |F v - F 1| ≤ 4^p*M := by
  have aux (j : ℕ) (x : SU2) (hx : ((2:ℝ)^p)^2 * (1-halfTrace x) ≤ 2) :
      |F (x^(2^j)) - F 1| ≤ 4^j*M := by
    induction j generalizing x with
    | zero => simpa using hh x hx
    | succ j ih =>
      rw [pow_succ 2,pow_mul,pow_succ' (4:ℝ),mul_assoc]
      apply rotate_doubling h _ (ih x hx)
      rw [← inv_pow]
      exact ih x⁻¹ (by rwa [halfTrace_inv])
  obtain ⟨x,hx,he⟩ := small_root v hv p
  rw [← hx]
  exact aux p x he

theorem rotate_global {F : SU2 → ℝ} (h : RotateAffine F)
    {p : ℕ} {M : ℝ} (_hm : 0 ≤ M)
    (hh : ∀ x, ((2:ℝ)^p)^2 * (1-halfTrace x) ≤ 2 → |F x - F 1| ≤ M)
    (v : SU2) : |F v - F 1| ≤ 3*4^p*M := by
  have hp := rotate_positive h _hm hh
  rcases le_total 0 (halfTrace v) with hv | hv
  · exact (hp v hv).trans (by linarith [show 0 ≤ 4^p*M by positivity])
  have ha : halfTrace sideTurn = 0 := by simp [sideTurn,halfTrace,Matrix.trace,Fin.sum_univ_two]
  have h₁ := abs_le.mp (hp sideTurn ha.ge)
  have h₂ := abs_le.mp (hp sideTurn⁻¹ (by rw [halfTrace_inv,ha]))
  have h₃ := abs_le.mp (hp (centerMinus*v) (by rw [halfTrace_centerMinus]; linarith))
  obtain ⟨c,h⟩ := h
  have he := h sideTurn 1
  rw [ha,mul_one,mul_one] at he
  have hf := h centerMinus v
  have ht : halfTrace centerMinus = -1 := by
    simpa only [mul_one,show halfTrace 1 = 1 from by
      change (1 : Matrix (Fin 2) (Fin 2) ℂ).trace.re / 2 = 1
      norm_num] using halfTrace_centerMinus 1
  rw [ht,flip_inv] at hf
  exact abs_le.mpr ⟨by linarith,by linarith⟩

#print axioms rotate_doubling
#print axioms rotate_positive
#print axioms rotate_global
end
end GapChain.Thermal

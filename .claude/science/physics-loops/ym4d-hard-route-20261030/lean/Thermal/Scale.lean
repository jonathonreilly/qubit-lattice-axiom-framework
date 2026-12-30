import Thermal.Contacts

namespace GapChain.Thermal
open ShortSteps
noncomputable section

def Fits (B S q : ℕ) : Prop :=
  B * lengthAt q q ≤ S ∧ S < 16 * (B * lengthAt q q)

theorem diagonal (q : ℕ) : lengthAt q q = 24 * 16^q := by
  rw [length_eq, ← two_mul, pow_mul]
  rfl

theorem fit_large {B S Q : ℕ} (hB : 0 < B) (hS : B * lengthAt Q Q ≤ S) :
    ∃ q, Q ≤ q ∧ Fits B S q := by
  have hp : 0 < B*24 := by positivity
  rw [diagonal, ← Nat.mul_assoc, Nat.mul_comm] at hS
  have hl := (Nat.le_div_iff_mul_le hp).mpr hS
  have he : 1 ≤ S/(B*24) := (Nat.one_le_pow _ _ (by decide : 0 < 16)).trans hl
  obtain ⟨q,hq,hq'⟩ := exists_nat_pow_near he (by decide : 1 < (16:ℕ))
  have hge : Q ≤ q := by
    by_contra! hlt
    exact hq'.not_ge ((Nat.pow_le_pow_right (by decide : 0 < 16)
      (show q+1 ≤ Q by omega)).trans hl)
  refine ⟨q,hge,?_⟩
  unfold Fits
  rw [diagonal]
  constructor
  · convert (Nat.le_div_iff_mul_le hp).mp hq using 1
    ring
  · convert (Nat.div_lt_iff_lt_mul hp).mp hq' using 1
    ring

theorem log_size {B L d q : ℕ} (hB : 0 < B) (hL : 0 < L)
    (h : Fits B (L^d) q) (hl : Real.log (B*24) + 3 ≤ q) :
    d * Real.log L ≤ 4 * (q:ℝ) := by
  have h₁ : (L:ℝ)^d < 16 * (B * (24 * 16^q : ℝ)) := by
    have h₂ := h.2
    rw [diagonal] at h₂
    exact_mod_cast h₂
  have he : Real.log 16 ≤ 3 := by
    rw [show (16:ℝ) = 2^4 by norm_num, Real.log_pow]
    push_cast
    linarith [Real.log_two_lt_d9]
  have hlog := Real.log_lt_log (by positivity) h₁
  rw [show (16:ℝ) * (B * (24 * 16^q : ℝ)) = 16 * (B*24) * 16^q by ring,
    Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow] at hlog
  linarith only [hlog,he,hl,mul_le_mul_of_nonneg_left he (Nat.cast_nonneg q)]

theorem extend_size {B S q : ℕ} (hB : 0 < B) (h : Fits B S q) (r : ℕ) :
    lengthAt (q+r) (q+r) ≤ 16^r * S := by
  have hh : lengthAt q q ≤ S := (Nat.le_mul_of_pos_left _ hB).trans h.1
  refine le_trans ?_ (Nat.mul_le_mul_left (16^r) hh)
  rw [diagonal, diagonal, pow_add]
  exact le_of_eq (by ring)

#print axioms diagonal
#print axioms fit_large
#print axioms log_size
#print axioms extend_size
end
end GapChain.Thermal

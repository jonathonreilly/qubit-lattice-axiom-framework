/-
Row 1934 (gap-wrap-fable). The abstract core of library/gap-wrap-fable.md, Section 3:
Lemma SUP, the split of Theorem W, and the arithmetic of Corollary W-cub.
Mathlib only. No `sorry`, no `native_decide`, no new axiom.
The statements about the account (REP, POS, LOC, BD) are NOT formalised here.
-/
import Mathlib

open MeasureTheory Real

namespace YM4DWrap

variable {α : Type*} [MeasurableSpace α]

/-- Lemma SUP, lower half. -/
theorem sup_lower (ν : Measure α) (a b : α → ℝ) (ε : ℝ)
    (hb : ∀ᵐ x ∂ν, |b x| ≤ ε)
    (h0 : Integrable (fun x => exp (a x)) ν)
    (h1 : Integrable (fun x => exp (a x + b x)) ν) :
    exp (-ε) * ∫ x, exp (a x) ∂ν ≤ ∫ x, exp (a x + b x) ∂ν := by
  rw [← integral_const_mul]
  apply integral_mono_ae (h0.const_mul _) h1
  filter_upwards [hb] with x hx
  have h2 : -ε ≤ b x := (abs_le.mp hx).1
  have h3 : exp (-ε) * exp (a x) = exp (-ε + a x) := (exp_add _ _).symm
  show exp (-ε) * exp (a x) ≤ exp (a x + b x)
  rw [h3]
  exact exp_le_exp.mpr (by linarith)

/-- Lemma SUP, upper half. -/
theorem sup_upper (ν : Measure α) (a b : α → ℝ) (ε : ℝ)
    (hb : ∀ᵐ x ∂ν, |b x| ≤ ε)
    (h0 : Integrable (fun x => exp (a x)) ν)
    (h1 : Integrable (fun x => exp (a x + b x)) ν) :
    ∫ x, exp (a x + b x) ∂ν ≤ exp ε * ∫ x, exp (a x) ∂ν := by
  rw [← integral_const_mul]
  apply integral_mono_ae h1 (h0.const_mul _)
  filter_upwards [hb] with x hx
  have h2 : b x ≤ ε := (abs_le.mp hx).2
  have h3 : exp ε * exp (a x) = exp (ε + a x) := (exp_add _ _).symm
  show exp (a x + b x) ≤ exp ε * exp (a x)
  rw [h3]
  exact exp_le_exp.mpr (by linarith)

/-- Sum over a finite set of labels: Theorem W (a). -/
theorem sum_bounds {ι : Type*} (NW : Finset ι) (mu mu0 : ι → ℝ) (ε : ℝ)
    (hlo : ∀ S ∈ NW, exp (-ε) * mu0 S ≤ mu S)
    (hhi : ∀ S ∈ NW, mu S ≤ exp ε * mu0 S) :
    exp (-ε) * (∑ S ∈ NW, mu0 S) ≤ ∑ S ∈ NW, mu S ∧
    ∑ S ∈ NW, mu S ≤ exp ε * (∑ S ∈ NW, mu0 S) := by
  constructor
  · rw [Finset.mul_sum]; exact Finset.sum_le_sum hlo
  · rw [Finset.mul_sum]; exact Finset.sum_le_sum hhi

/-- Theorem W (b): with `ZNW > 0`, `ZWR ≥ 0` and the kept mass `m` within `exp (±ε)` of `ZNW`,
`|log Z - log m - h| ≤ ε` for `Z = ZNW + ZWR`, `h = log (1 + ZWR / ZNW)`. -/
theorem split (ZNW ZWR m ε : ℝ) (hNW : 0 < ZNW) (hWR : 0 ≤ ZWR)
    (hlo : exp (-ε) * ZNW ≤ m) (hhi : m ≤ exp ε * ZNW) :
    0 < m ∧ |log (ZNW + ZWR) - log m - log (1 + ZWR / ZNW)| ≤ ε := by
  have hm : 0 < m := lt_of_lt_of_le (mul_pos (exp_pos _) hNW) hlo
  refine ⟨hm, ?_⟩
  have hq : 0 < 1 + ZWR / ZNW := by
    have : 0 ≤ ZWR / ZNW := div_nonneg hWR hNW.le
    linarith
  have hZ : ZNW + ZWR = ZNW * (1 + ZWR / ZNW) := by field_simp
  have h1 : log (ZNW + ZWR) = log ZNW + log (1 + ZWR / ZNW) := by
    rw [hZ, log_mul hNW.ne' hq.ne']
  have h2 : -ε + log ZNW ≤ log m := by
    have := log_le_log (mul_pos (exp_pos _) hNW) hlo
    rwa [log_mul (exp_pos _).ne' hNW.ne', log_exp] at this
  have h3 : log m ≤ ε + log ZNW := by
    have := log_le_log hm hhi
    rwa [log_mul (exp_pos _).ne' hNW.ne', log_exp] at this
  rw [h1, abs_le]
  constructor <;> linarith

/-- The history term is non-negative. -/
theorem h_nonneg (ZNW ZWR : ℝ) (hNW : 0 < ZNW) (hWR : 0 ≤ ZWR) :
    0 ≤ log (1 + ZWR / ZNW) := by
  apply log_nonneg
  have : 0 ≤ ZWR / ZNW := div_nonneg hWR hNW.le
  linarith

/-- Corollary W-cub: the defect of the two Wilson partition functions is bounded by the defect of
the kept masses plus `Q (εs + h) + εb`. Only an upper bound on the small torus and a lower bound
on the large torus are used. `Q` stands for `q ^ 4`. -/
theorem cub (Q FZs FZb Fms Fmb εs εb h : ℝ) (hQ : 0 ≤ Q)
    (hs : FZs ≤ Fms + εs + h) (hb : Fmb - εb ≤ FZb) :
    Q * FZs - FZb ≤ Q * Fms - Fmb + Q * (εs + h) + εb := by
  have := mul_le_mul_of_nonneg_left hs hQ
  nlinarith

/-- (EB-cub*) and the two bounds give (CUB-SEED). -/
theorem cubSeed (q Q FZs FZb Fms Fmb εs εb h : ℝ) (hQ : 0 ≤ Q)
    (hs : FZs ≤ Fms + εs + h) (hb : Fmb - εb ≤ FZb)
    (hEB : Q * Fms - Fmb ≤ (q - 1) / 81 - Q * (εs + h) - εb) :
    Q * FZs - FZb ≤ (q - 1) / 81 := by
  have := cub Q FZs FZb Fms Fmb εs εb h hQ hs hb
  linarith

end YM4DWrap

#print axioms YM4DWrap.sup_lower
#print axioms YM4DWrap.sup_upper
#print axioms YM4DWrap.sum_bounds
#print axioms YM4DWrap.split
#print axioms YM4DWrap.h_nonneg
#print axioms YM4DWrap.cub
#print axioms YM4DWrap.cubSeed

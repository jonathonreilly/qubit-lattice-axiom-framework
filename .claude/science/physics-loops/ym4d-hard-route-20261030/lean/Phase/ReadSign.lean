import Sign

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

/-- The (i,j) entry is the moment of h(x)^i x^j. The new row
uses only old moments up to order 4i+j. -/
def row (M : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, j => M j
  | i+1, j => row M i (j+1) + (row M i (j+2) - row M i (j+4)) / 2

def iterateRow (M : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0 => M
  | n+1 => fun j => row (iterateRow M n) j 0

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsProbabilityMeasure μ]

theorem row_eq {f : X → ℝ} (hf : Continuous f) {M : ℕ → ℝ}
    (hM : ∀ j : ℕ, M j = ∫ x, f x ^ j ∂μ) (i j : ℕ) :
    row M i j = ∫ x, liftSign (f x) ^ i * f x ^ j ∂μ := by
  induction i generalizing j with
  | zero => simp [row,hM]
  | succ i ih =>
    let g (j : ℕ) (x : X) := liftSign (f x)^i * f x^j
    have hc (k : ℕ) : Continuous (g k) := by unfold g liftSign; fun_prop
    have hi (k) : Integrable (g k) μ :=
      (hc k).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    have he (x : X) : liftSign (f x)^(i+1) * f x^j =
        g (j+1) x + (g (j+2) x - g (j+4) x) / 2 := by
      unfold g liftSign
      ring
    rw [row,ih,ih,ih]
    simp_rw [he]
    have hh : Integrable (fun x => (g (j+2) x - g (j+4) x) / 2) μ :=
      ((hi (j+2)).sub (hi (j+4))).div_const _
    rw [integral_add (hi _) hh,integral_div,integral_sub (hi _) (hi _)]

theorem iterate_eq {f : X → ℝ} (hf : Continuous f) {M : ℕ → ℝ}
    (hM : ∀ j : ℕ, M j = ∫ x, f x ^ j ∂μ) (n j : ℕ) :
    iterateRow M n j = ∫ x, approxSign (f x) n ^ j ∂μ := by
  induction n generalizing j with
  | zero => exact hM j
  | succ n ih =>
    simpa only [iterateRow,approxSign,pow_zero,mul_one] using
      row_eq (approx_cont hf n) ih j 0

theorem read_sign {f : X → ℝ} (hf : Continuous f) {M : ℕ → ℝ}
    (hM : ∀ j : ℕ, M j = ∫ x, f x ^ j ∂μ) {b : ℝ} :
    μ.real {x | 0 < f x} ≤ b ↔
      ∀ a : ℝ, 0 < a → ∀ n : ℕ, iterateRow (fun j => a^j * M j) (n+1) 1 ≤ b := by
  have eq (a : ℝ) (n : ℕ) :
      iterateRow (fun j => a^j * M j) n 1 = ∫ x, approxSign (a * f x) n ∂μ := by
    have e (j : ℕ) : a^j * M j = ∫ x, (a * f x)^j ∂μ := by
      simp only [mul_pow,hM,integral_const_mul]
    simpa only [pow_one] using iterate_eq (hf.const_mul a) e n 1
  constructor
  · intro hu a ha n
    rw [eq]
    have hs := (isOpen_lt (continuous_const (y := (0:ℝ))) hf).measurableSet
    refine le_trans ?_ hu
    rw [← integral_indicator_one hs]
    apply integral_mono
      ((approx_cont (hf.const_mul a) (n+1)).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _))
      ((integrable_const _).indicator hs)
    intro x
    by_cases hx : 0 < f x
    · rw [Set.indicator_of_mem (show x ∈ {y | 0 < f y} from hx)]
      exact lift_le _
    · rw [Set.indicator_of_notMem (show x ∉ {y | 0 < f y} from hx)]
      exact approx_nonpos (mul_nonpos_of_nonneg_of_nonpos ha.le (le_of_not_gt hx)) _
  · intro ht
    have ne : ∀ᵐ _ ∂μ, True := Eventually.of_forall fun _ => trivial
    obtain ⟨x,_,hx⟩ := isCompact_univ.exists_isMaxOn
      ⟨ne.exists.choose,Set.mem_univ _⟩ hf.abs.continuousOn
    let a := (1/2) / (|f x|+1)
    have ha : 0 < a := by unfold a; positivity
    have he (y) : |a * f y| ≤ 1/2 := by
      rw [abs_mul,abs_of_pos ha]
      apply le_trans (mul_le_mul_of_nonneg_left
        (show |f y| ≤ |f x|+1 by linarith [show |f y| ≤ |f x| from hx (Set.mem_univ y)]) ha.le)
      exact (div_mul_cancel₀ _ (show |f x|+1 ≠ 0 by positivity)).le
    have hl := integral_sign (μ := μ) (hf.const_mul a) he
    simp only [mul_pos_iff_of_pos_left ha] at hl
    apply le_of_tendsto hl
    filter_upwards [eventually_ge_atTop 1] with n hn
    obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show n ≠ 0 by omega)
    rw [← eq]
    exact ht a ha k

#print axioms row_eq
#print axioms iterate_eq
#print axioms read_sign
end
end Phase

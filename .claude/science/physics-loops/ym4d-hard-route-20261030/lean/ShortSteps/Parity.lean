import Mathlib

namespace GapChain.ShortSteps
noncomputable section

/- A comparison model. At each site a minus sign costs twelve units
of action. Condition the uniform signs to have even parity. -/

def evenBase (β : ℝ) := (1 + Real.exp (-12*β))/2
def oddBase (β : ℝ) := (1 - Real.exp (-12*β))/2
def relative (β : ℝ) := oddBase β / evenBase β
def parityZ (β : ℝ) (V : ℕ) := evenBase β ^ V + oddBase β ^ V

theorem even_pos (β : ℝ) : 0 < evenBase β := by unfold evenBase; positivity

theorem odd_nonneg {β : ℝ} (h : 0 ≤ β) : 0 ≤ oddBase β := by
  unfold oddBase
  exact div_nonneg (sub_nonneg.mpr (Real.exp_le_one_iff.mpr (by linarith))) (by norm_num)

theorem relative_lt {β : ℝ} (h : 0 ≤ β) : 0 ≤ relative β ∧ relative β < 1 := by
  refine ⟨div_nonneg (odd_nonneg h) (even_pos _).le, (div_lt_one (even_pos _)).mpr ?_⟩
  unfold oddBase evenBase
  linarith [Real.exp_pos (-12*β)]

theorem parity_eq (β : ℝ) (V : ℕ) :
    parityZ β V = evenBase β ^ V * (1 + relative β ^ V) := by
  unfold parityZ relative
  rw [div_pow, mul_add, mul_one, mul_div_cancel₀ _ (pow_pos (even_pos β) V).ne']

def coeff (V k : ℕ) : ℝ := (1 + (-1:ℝ)^k) * (V.choose k) / 2^V

theorem coeff_nonneg (V k : ℕ) : 0 ≤ coeff V k := by
  have h : -1 ≤ (-1:ℝ)^k := by
    simpa using neg_abs_le ((-1:ℝ)^k)
  unfold coeff
  exact div_nonneg (mul_nonneg (by linarith) (Nat.cast_nonneg _)) (by positivity)

/-- An actual finite Laplace sum with nonnegative coefficients. -/
theorem parity_laplace (β : ℝ) (V : ℕ) :
    parityZ β V = ∑ k ∈ Finset.range (V+1), coeff V k * Real.exp (k*(-12*β)) := by
  unfold parityZ evenBase oddBase
  rw [div_pow, div_pow, ← add_div, sub_eq_add_neg, add_comm 1, add_comm 1,
    add_pow, add_pow, ← Finset.sum_add_distrib, Finset.sum_div]
  refine Finset.sum_congr rfl fun k _ => ?_
  unfold coeff
  rw [Real.exp_nat_mul, neg_pow, one_pow]
  ring

theorem parity_probability {V : ℕ} (hV : 0 < V) :
    ∑ k ∈ Finset.range (V+1), coeff V k = 1 := by
  have h := parity_laplace 0 V
  simpa [parityZ,evenBase,oddBase,zero_pow hV.ne'] using h.symm

theorem even_lower (β : ℝ) : Real.exp (-6*β) ≤ evenBase β := by
  have h : Real.exp (-12*β) = Real.exp (-6*β)^2 := by
    rw [← Real.exp_nat_mul]
    push_cast
    ring_nf
  unfold evenBase
  rw [h]
  nlinarith [sq_nonneg (Real.exp (-6*β)-1)]

theorem parity_lower {β : ℝ} (hb : 0 ≤ β) (V : ℕ) :
    Real.exp (-6*β*V) ≤ parityZ β V := by
  rw [mul_comm (-6*β), Real.exp_nat_mul]
  exact (pow_le_pow_left₀ (Real.exp_pos _).le (even_lower β) V).trans
    (le_add_of_nonneg_right (pow_nonneg (odd_nonneg hb) V))

theorem two_sites (β : ℝ) : parityZ β 2 ≤ Real.exp (-6*β+36*β^2)^2 := by
  have h : parityZ β 2 = Real.exp (-12*β) * Real.cosh (12*β) := by
    unfold parityZ evenBase oddBase
    rw [Real.cosh_eq, neg_mul, Real.exp_neg]
    field_simp
    ring
  rw [h, ← Real.exp_nat_mul]
  refine (mul_le_mul_of_nonneg_left (Real.cosh_le_exp_half_sq _) (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add]
  push_cast
  exact le_of_eq (congrArg Real.exp (by ring))

/-- The same quadratic envelope as for Wilson, at every V ≥ 2. -/
theorem parity_upper {β : ℝ} (hb : 0 ≤ β) {V : ℕ} (hv : 2 ≤ V) :
    parityZ β V ≤ Real.exp ((-6*β+36*β^2)*V) := by
  let d := Real.exp (-6*β+36*β^2)
  have ht : evenBase β^2 + oddBase β^2 ≤ d^2 := two_sites β
  have hd : 0 ≤ d := (Real.exp_pos _).le
  have he : evenBase β ≤ d := by nlinarith [sq_nonneg (oddBase β)]
  have ho : oddBase β ≤ d := by nlinarith [sq_nonneg (evenBase β)]
  rw [mul_comm, Real.exp_nat_mul]
  change parityZ β V ≤ d^V
  obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le hv
  unfold parityZ
  rw [pow_add, pow_add, pow_add]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right ht (pow_nonneg hd m))
  rw [add_mul]
  exact add_le_add
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (even_pos _).le he _) (sq_nonneg _))
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (odd_nonneg hb) ho _) (sq_nonneg _))

#print axioms even_pos
#print axioms odd_nonneg
#print axioms relative_lt
#print axioms parity_eq
#print axioms coeff_nonneg
#print axioms parity_laplace
#print axioms parity_probability
#print axioms even_lower
#print axioms parity_lower
#print axioms two_sites
#print axioms parity_upper
end
end GapChain.ShortSteps

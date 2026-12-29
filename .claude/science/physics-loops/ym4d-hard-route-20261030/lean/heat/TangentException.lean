import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-!
# Exceptional spectrum of the tangent test

After diagonalizing P and testing traceless matrix units, the sum and
difference of the diagonals satisfy two different systems. Here we
deduce the two-minus alternative directly, without a determinant argument.
-/

noncomputable section
namespace TangentException

variable {I : Type*} [Fintype I]

/-- The coefficient r-1 belongs with the sum of the differences.
The coefficient r+1 belongs with the difference of the sums. -/
theorem separate (r : ℂ) (A B : ℝ) (unit : ‖r‖ = 1)
    (test : (r - 1) * A + (r + 1) * B = 0) :
    (r ≠ 1 → A = 0) ∧ (r ≠ -1 → B = 0) := by
  have e : r * ((A + B : ℝ) : ℂ) = ((A - B : ℝ) : ℂ) := by
    push_cast
    linear_combination test
  have h := congrArg (fun z : ℂ => ‖z‖) e
  simp only [norm_mul, unit, one_mul, Complex.norm_real, Real.norm_eq_abs] at h
  have sq := congrArg (fun t : ℝ => t ^ 2) h
  simp only [sq_abs] at sq
  have ab : A * B = 0 := by linarith only [sq]
  rcases mul_eq_zero.mp ab with a | b
  · refine ⟨fun _ => a, fun ne => ?_⟩
    rw [a, Complex.ofReal_zero, mul_zero, zero_add] at test
    exact_mod_cast (mul_eq_zero.mp test).resolve_left (mt eq_neg_of_add_eq_zero_left ne)
  · refine ⟨fun ne => ?_, fun _ => b⟩
    rw [b, Complex.ofReal_zero, mul_zero, add_zero] at test
    exact_mod_cast (mul_eq_zero.mp test).resolve_left (sub_ne_zero.mpr ne)

omit [Fintype I] in
/-- Two different values of the diagonal sum force a two-class
spectrum. Values r, s with r = s must satisfy r squared = -1. -/
theorem classes (p : I → ℂ) (b : I → ℝ)
    (equal : ∀ i j, p i * p j ≠ -1 → b i = b j)
    (i j : I) (diff : b i ≠ b j) :
    p i * p j = -1 ∧
    (∀ k, (b k = b i → p k = p i) ∧ (b k ≠ b i → p k = p j)) ∧
    (p i ≠ p j → ∀ k, b k = b i ∨ b k = b j) := by
  have cross (k l : I) (h : b k ≠ b l) : p k * p l = -1 :=
    Classical.byContradiction fun h' => h (equal k l h')
  have base := cross i j diff
  have nz₁ : p i ≠ 0 := by intro h; rw [h, zero_mul] at base; norm_num at base
  have nz₂ : p j ≠ 0 := by intro h; rw [h, mul_zero] at base; norm_num at base
  have same (k : I) (h : b k ≠ b j) : p k = p i :=
    mul_right_cancel₀ nz₂ ((cross k j h).trans base.symm)
  have other (k : I) (h : b k ≠ b i) : p k = p j :=
    mul_left_cancel₀ nz₁ ((cross i k (Ne.symm h)).trans base.symm)
  refine ⟨base, fun k => ⟨fun h => same k (h.symm ▸ diff), other k⟩, ?_⟩
  intro ne k
  by_cases h : b k = b i
  · exact .inl h
  · exact .inr (Classical.byContradiction fun h' => ne ((same k h').symm.trans (other k h)))

omit [Fintype I] in
/-- An off-diagonal component that survives the matrix-unit tests
makes the spectrum scalar. Each third index tests both orientations. -/
theorem scalar (p : I → ℂ) (i k t : I) (ti : t ≠ i) (tk : t ≠ k)
    (X Y R S : ℂ) (hx : X ≠ 0) (hy : Y ≠ 0)
    (diagK : p k * X + R = 0) (diagI : p i * Y + S = 0)
    (third : ∀ j, j ≠ i → j ≠ k → p j * X + R = 0 ∧ p j * Y + S = 0) :
    ∀ j, p j = p k := by
  have eqK (j : I) (hi : j ≠ i) (hk : j ≠ k) : p j = p k :=
    mul_right_cancel₀ hx (add_right_cancel ((third j hi hk).1.trans diagK.symm))
  have eqI : p t = p i :=
    mul_right_cancel₀ hy (add_right_cancel ((third t ti tk).2.trans diagI.symm))
  intro j
  by_cases hi : j = i
  · rw [hi, ← eqI, eqK t ti tk]
  by_cases hk : j = k
  · rw [hk]
  exact eqK j hi hk

/-- Each real diagonal difference at i is nonzero only on a real eigenvalue.
The first system uses the factor p i * p j - 1, the second uses p i * p j + 1. -/
theorem dichotomy (p : I → ℂ) (a b : I → ℝ)
    (dim : 3 ≤ Fintype.card I) (ta : ∑ i, a i = 0) (tb : ∑ i, b i = 0)
    (realOnly : ∀ i, a i ≠ 0 → p i = 1 ∨ p i = -1)
    (opposite : ∀ i j, p i * p j ≠ 1 → a i + a j = 0)
    (equal : ∀ i j, p i * p j ≠ -1 → b i = b j) :
    (∀ i, a i = 0) ∨ (∀ i, b i = 0) ∨
      ∃ i j, i ≠ j ∧ p i = -1 ∧ p j = -1 := by
  classical
  have hdim : (3 : ℝ) ≤ (Fintype.card I : ℝ) := by exact_mod_cast dim
  by_cases zero : ∀ i, a i = 0
  · exact .inl zero
  right
  push Not at zero
  obtain ⟨i, hi⟩ := zero
  have signs (j : I) : p j = 1 ∨ p j = -1 := by
    by_contra hj
    have aj : a j = 0 := by
      by_contra h
      exact hj (realOnly j h)
    have hprod : p i * p j ≠ 1 := by
      intro h
      rcases realOnly i hi with hp | hp
      · exact hj (.inl (by simpa [hp] using h))
      · rw [hp, neg_one_mul] at h
        exact hj (.inr (by simpa using congrArg (fun z : ℂ => -z) h))
    exact hi (by simpa [aj] using opposite i j hprod)
  by_cases minus : ∃ k, p k = -1
  · right
    obtain ⟨k, hk⟩ := minus
    by_contra noPair
    have others (j : I) (hj : j ≠ k) : a j = -a k := by
      have plus : p j = 1 := (signs j).resolve_right fun h =>
        noPair ⟨j, k, hj, h, hk⟩
      have h := opposite j k (by norm_num [plus, hk])
      linarith only [h]
    have f : a = fun j => -a k + if j = k then 2 * a k else 0 := by
      funext j
      by_cases h : j = k
      · simp [h]
        ring
      · simp [h, others j h]
    have sum : (∑ j, a j) = (∑ _j : I, -a k) + 2 * a k := by
      conv => lhs; rw [f]
      simp [Finset.sum_add_distrib]
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ta] at sum
    have hk0 : a k = 0 := by
      have hz : ((Fintype.card I : ℝ) - 2) * a k = 0 := by linarith only [sum]
      exact (mul_eq_zero.mp hz).resolve_left (by linarith only [hdim])
    by_cases h : i = k
    · exact hi (h.symm ▸ hk0)
    · exact hi (by rw [others i h, hk0, neg_zero])
  · left
    have plus (j : I) : p j = 1 :=
      (signs j).resolve_right fun h => minus ⟨j, h⟩
    intro j
    have const (k : I) : b k = b j := equal k j (by norm_num [plus])
    have sum : (∑ k, b k) = ∑ _k : I, b j := Finset.sum_congr rfl fun k _ => const k
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, tb] at sum
    exact (mul_eq_zero.mp sum.symm).resolve_left (by linarith only [hdim])

open scoped ComplexConjugate

private theorem roots (r : ℂ) (unit : ‖r‖ = 1)
    (sg : ℝ) (hs : r ^ 2 + 1 = (sg : ℂ) * r) : 2 * r.re = sg := by
  have hu : r * conj r = 1 := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, unit]
    norm_num
  have hr : r ≠ 0 := by rintro rfl; simp at unit
  apply Complex.ofReal_inj.mp
  rw [← Complex.add_conj]
  apply mul_right_cancel₀ hr
  linear_combination hs + hu

/-- In dimension five, k eigenvalues r have positive real part and m
eigenvalues are -conj r. Outside the two-minus set, determinant one
forces the block sizes and cosine. -/
theorem spectrum_five (k m : ℕ) (r : ℂ) (hk : 0 < k) (hm : 0 < m)
    (dim : k + m = 5) (unit : ‖r‖ = 1) (pos : 0 < r.re)
    (det : r ^ k * (-conj r) ^ m = 1) (exc : 2 ≤ m → r ≠ 1) :
    k = 4 ∧ m = 1 ∧ r.re = 1/2 := by
  have hu : r * conj r = 1 := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, unit]
    norm_num
  have hr : r ≠ 0 := by rintro rfl; simp at unit
  have e : r ^ k = (-r) ^ m := by
    calc
      _ = r ^ k * ((-conj r) * (-r)) ^ m := by rw [neg_mul_neg, mul_comm (conj r), hu]; simp
      _ = _ := by rw [mul_pow, ← mul_assoc, det, one_mul]
  have dims : k = 1 ∧ m = 4 ∨ k = 2 ∧ m = 3 ∨ k = 3 ∧ m = 2 ∨ k = 4 ∧ m = 1 := by
    omega
  rcases dims with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · have fac : (r - 1) * (r ^ 2 + r + 1) = 0 := by
      apply mul_left_cancel₀ hr
      linear_combination -e
    have quad := (mul_eq_zero.mp fac).resolve_left (sub_ne_zero.mpr (exc (by decide)))
    have re := roots r unit (-1) (by push_cast; linear_combination quad)
    linarith only [pos, re]
  · have bad : r = -1 := by
      apply mul_left_cancel₀ (pow_ne_zero 2 hr)
      linear_combination e
    rw [bad, Complex.neg_re, Complex.one_re] at pos
    linarith
  · apply False.elim
    apply exc (by decide)
    apply mul_left_cancel₀ (pow_ne_zero 2 hr)
    linear_combination e
  · have fac : (r + 1) * (r ^ 2 - r + 1) = 0 := by
      apply mul_left_cancel₀ hr
      linear_combination e
    have ne : r + 1 ≠ 0 := by
      intro h
      have h' := congrArg Complex.re h
      simp only [Complex.add_re, Complex.one_re, Complex.zero_re] at h'
      linarith
    have quad := (mul_eq_zero.mp fac).resolve_left ne
    have re := roots r unit 1 (by push_cast; linear_combination quad)
    exact ⟨rfl, rfl, by linarith only [re]⟩

/-- Take x = y = i diag(A I_k, B I_m). The Wilson pairing and
the squared norm are both written without their common divisor 5. -/
theorem pairing_five (k m : ℕ) (r : ℂ) (A B : ℝ) (hk : 0 < k) (hm : 0 < m)
    (dim : k + m = 5) (unit : ‖r‖ = 1) (pos : 0 < r.re)
    (det : r ^ k * (-conj r) ^ m = 1) (exc : 2 ≤ m → r ≠ 1)
    (tr : k * A + m * B = 0) :
    r.re * (m * B ^ 2 - k * A ^ 2) = (3/10 : ℝ) * (k * A ^ 2 + m * B ^ 2) := by
  obtain ⟨rfl, rfl, re⟩ := spectrum_five k m r hk hm dim unit pos det exc
  rw [re]
  norm_num at tr ⊢
  linear_combination (B - 4*A) / 5 * tr

#print axioms separate
#print axioms classes
#print axioms scalar
#print axioms dichotomy
#print axioms spectrum_five
#print axioms pairing_five

end TangentException

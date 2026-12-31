import WilsonSliceSuppression

/-! Elementary choices of scale and exponent for the finite bound. -/
noncomputable section
open Filter
namespace ObliqueWilson.Time.Transfer

theorem fit_numbers {t : ℝ} (a : 1 < t) (d : ℕ) :
    ∀ᶠ n : ℕ in atTop, d ≤ n ∧ (n:ℝ) ≤ ((n:ℝ)-d+1)*t := by
  obtain ⟨k,hk⟩ := exists_nat_gt (((d:ℝ)-1)*t/(t-1))
  filter_upwards [eventually_ge_atTop k,eventually_ge_atTop d] with n h l
  have e := (div_lt_iff₀ (by linarith : 0 < t-1)).mp
    (hk.trans_le (Nat.cast_le.mpr h))
  exact ⟨l,by linarith only [e]⟩

theorem eventually_linear (a : ℕ) : ∀ᶠ m : ℕ in atTop, a*m ≤ 2^m := by
  have sq (m : ℕ) (h : 4 ≤ m) : m*m ≤ 2^m := by
    induction m,h using Nat.le_induction with
    | base => decide
    | succ m h ih =>
      rw [pow_succ]
      nlinarith
  filter_upwards [eventually_ge_atTop 4,eventually_ge_atTop a] with m h p
  exact (Nat.mul_le_mul_right m p).trans (sq m h)

theorem rates {t : ℝ} (a : 1 < t) (d : ℕ) :
    ∀ᶠ m : ℕ in atTop, ((2:ℝ)^m)^d ≤ t^(2^m : ℕ) := by
  obtain ⟨r,hr⟩ := pow_unbounded_of_one_lt ((2:ℝ)^d) a
  filter_upwards [eventually_linear r] with m h
  rw [← pow_mul,Nat.mul_comm,pow_mul]
  exact (pow_le_pow_left₀ (by positivity) hr.le m).trans
    (by rw [← pow_mul]; exact pow_le_pow_right₀ a.le h)

theorem choose_t (M : ℝ) (p : 0 < M) {ε : ℝ} (e : 0 < ε) :
    ∃ t : ℝ, 1 < t ∧ (t^2-1)*M ≤ ε := by
  let δ := min 1 (ε/(3*M))
  have a : 0 < δ := by unfold δ; positivity
  have b : δ ≤ 1 := min_le_left _ _
  have c : δ*(3*M) ≤ ε := (le_div_iff₀ (by positivity)).mp (min_le_right _ _)
  exact ⟨1+δ,by linarith only [a],by
    linarith only [c,mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left b a.le) p.le]⟩

theorem absorb {p n : ℕ} {z w B ε F : ℝ}
    (pos : 0 < z) (u : w^2 * B^(n+1) ≤ z^p)
    (size : constant n 1 ≤ z*ε)
    (a : z^(p+1) * F ≤ constant n B) :
    w^2 * F ≤ ε := by
  have e : constant n B = constant n 1 * B^(n+1) := by
    simp only [constant,mul_pow,one_pow,pow_succ]
    ring
  have b : 0 ≤ constant n 1 := by unfold constant; positivity
  apply le_of_mul_le_mul_left _ (show 0 < z^(p+1) by positivity)
  rw [e,pow_succ] at a
  rw [pow_succ]
  linarith only [mul_le_mul_of_nonneg_left a (sq_nonneg w),
    mul_le_mul_of_nonneg_left u b,mul_le_mul_of_nonneg_left size (pow_nonneg pos.le p)]

theorem enough_scale (n : ℕ) {ε : ℝ} (e : 0 < ε) :
    ∀ᶠ m : ℕ in atTop, constant n 1 ≤ (2:ℝ)^m * ε := by
  have a : Tendsto (fun m : ℕ => (2:ℝ)^m) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  filter_upwards [a.eventually (eventually_ge_atTop (constant n 1/ε))] with m h
  exact (div_le_iff₀ e).mp h

#print axioms fit_numbers
#print axioms rates
#print axioms choose_t
#print axioms absorb
#print axioms enough_scale
end ObliqueWilson.Time.Transfer

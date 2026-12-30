import Parity

namespace GapChain.ShortSteps
noncomputable section

theorem relative_deriv (β : ℝ) :
    HasDerivAt relative (6*(1-relative β ^ 2)) β := by
  have he := (((hasDerivAt_id' β).const_mul (-12)).exp)
  have h₁ := ((he.const_add 1).div_const 2)
  have h₂ := ((he.const_sub 1).div_const 2)
  have h := h₂.div h₁ (even_pos β).ne'
  change HasDerivAt relative _ β at h
  have hp : 0 < 1+Real.exp (-12*β) := by positivity
  convert h using 1
  unfold relative evenBase oddBase
  field_simp
  ring

theorem tail_factor {x : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1) (m : ℕ) :
    ((m:ℝ)+1)*x^m*(1-x) ≤ 1-x^(m+1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Nat.cast_succ, pow_succ x (m+1)]
    have hm := pow_le_pow_of_le_one hx hx' (Nat.le_succ m)
    change x^(m+1) ≤ x^m at hm
    have h := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hm
      (by positivity : 0 ≤ (m:ℝ)+1)) (sub_nonneg.mpr hx')
    linarith only [h,ih]

def contrast (V : ℕ) (β : ℝ) : ℝ :=
  2*Real.log (1+relative β^V) - Real.log (1+(relative β^V)^2)

theorem contrast_eq (V : ℕ) {β : ℝ} (hb : 0 ≤ β) :
    contrast V β = 2*Real.log (parityZ β V) - Real.log (parityZ β (2*V)) := by
  have hp : 0 < evenBase β := even_pos _
  have hq := (relative_lt hb).1
  rw [parity_eq, parity_eq, Nat.mul_comm 2 V, pow_mul, pow_mul,
    Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_pow (evenBase β ^ V) 2]
  unfold contrast
  push_cast
  ring

/-- Even the log ratio's derivative is bounded independently of the
volume, throughout the whole positive real coupling axis. -/
theorem contrast_deriv {β : ℝ} (hb : 0 ≤ β) {V : ℕ} (hV : 0 < V) :
    ∃ d, HasDerivAt (contrast V) d β ∧ 0 ≤ d ∧ d ≤ 24 := by
  obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hV.ne'
  let x := relative β
  have h₀ : 0 ≤ x := (relative_lt hb).1
  have h₁ : x ≤ 1 := (relative_lt hb).2.le
  let y := x^(m+1)
  have hy : 0 ≤ y := pow_nonneg h₀ _
  have hy' : y ≤ 1 := pow_le_one₀ h₀ h₁
  let d := ((m:ℝ)+1)*x^m*(6*(1-x^2))
  have hd : HasDerivAt (fun b => relative b ^ (m+1)) d β := by
    have ht := (relative_deriv β).pow (m+1)
    simp only [Nat.add_sub_cancel,Nat.cast_add,Nat.cast_one] at ht
    exact ht
  have h₁d : 0 ≤ d := by
    unfold d
    have : 0 ≤ 1-x^2 := sub_nonneg.mpr (pow_le_one₀ h₀ h₁)
    positivity
  have h₂d : d ≤ 12 := by
    have ht := (tail_factor h₀ h₁ m).trans (sub_le_self _ hy)
    have hf : 0 ≤ ((m:ℝ)+1)*x^m := by positivity
    unfold d
    linarith only [ht,mul_nonneg hf (sq_nonneg (1-x))]
  refine ⟨_, (((hd.const_add 1).log (by exact (show 0 < 1+y by positivity).ne')).const_mul 2).sub
    (((hd.pow 2).const_add 1).log (by exact (show 0 < 1+y^2 by positivity).ne')), ?_, ?_⟩
  · change 0 ≤ 2*(d/(1+y)) - (↑(2:ℕ)*y^(2-1:ℕ)*d)/(1+y^2)
    push_cast
    norm_num
    field_simp
    nlinarith only [mul_nonneg h₁d (sub_nonneg.mpr hy')]
  · change 2*(d/(1+y)) - (↑(2:ℕ)*y^(2-1:ℕ)*d)/(1+y^2) ≤ 24
    refine (sub_le_self _ (by positivity)).trans ?_
    have ht : d/(1+y) ≤ 12 := (div_le_iff₀ (by positivity)).mpr (by linarith)
    linarith

#print axioms relative_deriv
#print axioms tail_factor
#print axioms contrast_eq
#print axioms contrast_deriv
end
end GapChain.ShortSteps

import GapChain.CubicDefect

/-!
# A seed gives the cubic defect at the same coupling (row 1942, Lemma SC)

`phiQ_le_of_seed`: if the thermal sum of the cube of side `2a` at time `a` is at most
`1/(120 q³)`, then `phiQ q (2a) ≤ (q − 1)/81`. This is the hypothesis of
`TorusData.seed_of_phiQ` and, for Wilson, the inequality (CUB-SEED) of `CubicSeed.lean`
at one coupling. It is the converse direction of Theorem CP / Corollary CS of row 1930.

Inputs: the abstract `TorusData` (axis exchange `cross`, the spectral form of the trace),
`BoxSpectrum.thermal_add` and Lemma E′ in the form `TorusData.log_enlarge_side`
(row 699, Codex gpt-6-astra; row 1930). The transfer-operator input for Wilson comes from
the construction of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of
their text.
-/

set_option autoImplicit false
noncomputable section

namespace GapChain

/-- If `log (1 + θ) ≤ B ≤ 1/15` and `θ ≥ 0`, then `θ ≤ (15/14) B`. -/
theorem thermal_le_of_log {θ B : ℝ} (hθ : 0 ≤ θ) (hlog : Real.log (1 + θ) ≤ B)
    (hB : B ≤ 1 / 15) : θ ≤ 15 / 14 * B := by
  have hpos : 0 < 1 + θ := by linarith
  set ℓ := Real.log (1 + θ) with hℓ
  have hℓ0 : 0 ≤ ℓ := Real.log_nonneg (by linarith)
  have h1 : 1 - ℓ ≤ Real.exp (-ℓ) := by linarith [Real.add_one_le_exp (-ℓ)]
  have h2 : Real.exp (-ℓ) = (1 + θ)⁻¹ := by rw [Real.exp_neg, hℓ, Real.exp_log hpos]
  rw [h2] at h1
  have h3 : (1 - ℓ) * (1 + θ) ≤ 1 := by
    have := mul_le_mul_of_nonneg_right h1 hpos.le
    rwa [inv_mul_cancel₀ hpos.ne'] at this
  have h4 : 0 ≤ θ * (1 / 15 - ℓ) := mul_nonneg hθ (by linarith)
  nlinarith only [h3, h4, hlog, hθ]

namespace BoxSpectrum

variable (B : BoxSpectrum)

/-- Stretching the time by `q` costs at most `q log (1 + thermal)`. -/
theorem stretch_le (q n : ℕ) :
    (q : ℝ) * Real.log (B.weight n) - Real.log (B.weight (q * n)) ≤
      q * Real.log (1 + B.thermal n) := by
  have e1 := B.log_weight n
  have e2 := B.log_weight (q * n)
  have hlow : 0 ≤ Real.log (1 + B.thermal (q * n)) :=
    Real.log_nonneg (by linarith [B.thermal_nonneg (q * n)])
  have hcast : ((q * n : ℕ) : ℝ) = (q : ℝ) * n := by push_cast; ring
  rw [hcast] at e2
  rw [e1, e2]
  nlinarith only [hlow]

/-- The excited trace at time `2a` is at most the square of the one at time `a`. -/
theorem thermal_two_mul {a : ℕ} (ha : 3 ≤ a) : B.thermal (2 * a) ≤ B.thermal a ^ 2 := by
  have h := B.thermal_add ha ha
  rw [two_mul, sq]
  exact h

/-- `log (1 + thermal (2a)) ≤ ((15/14) b)²` when `log (1 + thermal a) ≤ b ≤ 1/15`. -/
theorem log_thermal_two_mul_le {a : ℕ} (ha : 3 ≤ a) {b : ℝ}
    (hlog : Real.log (1 + B.thermal a) ≤ b) (hb : b ≤ 1 / 15) :
    Real.log (1 + B.thermal (2 * a)) ≤ 225 / 196 * b ^ 2 := by
  have hθ := B.thermal_nonneg a
  have hθ2 := B.thermal_nonneg (2 * a)
  have h1 : B.thermal a ≤ 15 / 14 * b := thermal_le_of_log hθ hlog hb
  have h2 := B.thermal_two_mul ha
  have h3 : Real.log (1 + B.thermal (2 * a)) ≤ B.thermal (2 * a) := by
    have := Real.log_le_sub_one_of_pos (by linarith : 0 < 1 + B.thermal (2 * a))
    linarith
  have h4 : B.thermal a ^ 2 ≤ (15 / 14 * b) ^ 2 := by nlinarith only [h1, hθ]
  nlinarith only [h2, h3, h4]

end BoxSpectrum

namespace TorusData

variable (T : TorusData)

/-- Lemma SC of row 1942. -/
theorem phiQ_le_of_seed {q a : ℕ} (hq : 2 ≤ q) (ha : 3 ≤ a)
    (hs : (T.spectrum (cube (2 * a))).thermal a ≤ 1 / (120 * (q : ℝ) ^ 3)) :
    T.phiQ q (2 * a) ≤ ((q : ℝ) - 1) / 81 := by
  let n := 2 * a
  have hn : 3 ≤ n := by omega
  have han : a < n := by omega
  let b := q * n
  have hnb : n ≤ b := Nat.le_mul_of_pos_left n (by omega)
  have hb : 3 ≤ b := hn.trans hnb
  let R₀ := cube n
  let R₁ : Box := ⟨b, n, n⟩
  let R₂ : Box := ⟨b, b, n⟩
  let R₃ := cube b
  have v0 : R₀.Valid := ⟨hn, hn, hn⟩
  have v1 : R₁.Valid := ⟨hb, hn, hn⟩
  have v2 : R₂.Valid := ⟨hb, hb, hn⟩
  -- the real numbers
  set Q : ℝ := (q : ℝ) with hQ
  have hQ2 : (2 : ℝ) ≤ Q := by
    rw [hQ]
    exact_mod_cast hq
  have hQ0 : (0 : ℝ) ≤ Q := by linarith
  set s : ℝ := (T.spectrum R₀).thermal a with hsdef
  have hs0 : 0 ≤ s := (T.spectrum R₀).thermal_nonneg a
  have hQ3pos : (0 : ℝ) < Q ^ 3 := by positivity
  have hz : Q ^ 3 * s ≤ 1 / 120 := by
    have h := mul_le_mul_of_nonneg_left hs hQ3pos.le
    have e : Q ^ 3 * (1 / (120 * Q ^ 3)) = 1 / 120 := by field_simp
    rw [e] at h
    exact h
  have hQ1 : Q ≤ Q ^ 3 := by nlinarith only [hQ2, mul_nonneg hQ0 hQ0]
  have hQ23 : Q ^ 2 ≤ Q ^ 3 := by nlinarith only [hQ2, mul_nonneg hQ0 hQ0]
  have h13 : (1 : ℝ) ≤ Q ^ 3 := by nlinarith only [hQ2, hQ1]
  -- logs of 1 + thermal at time a
  let Bk (R : Box) : ℝ := Real.log (1 + (T.spectrum R).thermal a)
  have hBk0 (R : Box) : 0 ≤ Bk R :=
    Real.log_nonneg (by linarith [(T.spectrum R).thermal_nonneg a])
  have hratio : ((b : ℕ) : ℝ) / (((n : ℕ) : ℝ) - a) = 2 * Q := by
    have haR : (0 : ℝ) < a := by exact_mod_cast (show 0 < a by omega)
    have e1 : ((n : ℕ) : ℝ) = 2 * a := by simp only [n, Nat.cast_mul, Nat.cast_ofNat]
    have e2 : ((b : ℕ) : ℝ) = Q * (2 * a) := by
      simp only [b, n, Nat.cast_mul, Nat.cast_ofNat, hQ]
    rw [e1, e2]
    field_simp
    ring
  have step (R : Box) (hR : R.Valid) (i : Axis) :
      Bk (R.replace i b) ≤ 2 * Q * Bk (R.replace i n) := by
    have h := T.log_enlarge_side R hR i ha han hnb
    rw [hratio] at h
    exact h
  have hB0 : Bk R₀ ≤ s := by
    have := Real.log_le_sub_one_of_pos (by linarith : 0 < 1 + s)
    change Real.log (1 + s) ≤ s
    linarith
  have hB1 : Bk R₁ ≤ 2 * Q * s :=
    (step R₀ v0 .x).trans (mul_le_mul_of_nonneg_left hB0 (by linarith))
  have hB2 : Bk R₂ ≤ 4 * Q ^ 2 * s := by
    have h := (step R₁ v1 .y).trans (mul_le_mul_of_nonneg_left hB1 (by linarith))
    calc Bk R₂ ≤ 2 * Q * (2 * Q * s) := h
      _ = 4 * Q ^ 2 * s := by ring
  have hB3 : Bk R₃ ≤ 8 * Q ^ 3 * s := by
    have h := (step R₂ v2 .z).trans (mul_le_mul_of_nonneg_left hB2 (by linarith))
    calc Bk R₃ ≤ 2 * Q * (4 * Q ^ 2 * s) := h
      _ = 8 * Q ^ 3 * s := by ring
  -- smallness of the four bounds
  have hQs : Q * s ≤ Q ^ 3 * s := mul_le_mul_of_nonneg_right hQ1 hs0
  have hQ2s : Q ^ 2 * s ≤ Q ^ 3 * s := mul_le_mul_of_nonneg_right hQ23 hs0
  have h1s : s ≤ Q ^ 3 * s := by nlinarith only [h13, hs0]
  have hsm0 : s ≤ 1 / 15 := by linarith
  have hsm1 : 2 * Q * s ≤ 1 / 15 := by nlinarith only [hQs, hz]
  have hsm2 : 4 * Q ^ 2 * s ≤ 1 / 15 := by nlinarith only [hQ2s, hz]
  have hsm3 : 8 * Q ^ 3 * s ≤ 1 / 15 := by nlinarith only [hz]
  -- logs of 1 + thermal at time n = 2a
  let Ak (R : Box) : ℝ := Real.log (1 + (T.spectrum R).thermal n)
  have hA0 : Ak R₀ ≤ 225 / 196 * s ^ 2 :=
    (T.spectrum R₀).log_thermal_two_mul_le ha hB0 hsm0
  have hA1 : Ak R₁ ≤ 225 / 196 * (2 * Q * s) ^ 2 :=
    (T.spectrum R₁).log_thermal_two_mul_le ha hB1 hsm1
  have hA2 : Ak R₂ ≤ 225 / 196 * (4 * Q ^ 2 * s) ^ 2 :=
    (T.spectrum R₂).log_thermal_two_mul_le ha hB2 hsm2
  have hA3 : Ak R₃ ≤ 225 / 196 * (8 * Q ^ 3 * s) ^ 2 :=
    (T.spectrum R₃).log_thermal_two_mul_le ha hB3 hsm3
  -- the telescoping sum
  have c01 : (T.spectrum R₁).weight n = (T.spectrum R₀).weight b := T.cross R₀ v0 .x n b hn hb
  have c12 : (T.spectrum R₂).weight n = (T.spectrum R₁).weight b := T.cross R₁ v1 .y n b hn hb
  have c23 : (T.spectrum R₃).weight n = (T.spectrum R₂).weight b := T.cross R₂ v2 .z n b hn hb
  have s0 := (T.spectrum R₀).stretch_le q n
  have s1 := (T.spectrum R₁).stretch_le q n
  have s2 := (T.spectrum R₂).stretch_le q n
  have s3 := (T.spectrum R₃).stretch_le q n
  rw [c01] at s1
  rw [c12] at s2
  rw [c23] at s3
  set x0 := Real.log ((T.spectrum R₀).weight n) with hx0
  set y0 := Real.log ((T.spectrum R₀).weight b) with hy0
  set y1 := Real.log ((T.spectrum R₁).weight b) with hy1
  set y2 := Real.log ((T.spectrum R₂).weight b) with hy2
  set y3 := Real.log ((T.spectrum R₃).weight b) with hy3
  change Q * x0 - y0 ≤ Q * Ak R₀ at s0
  change Q * y0 - y1 ≤ Q * Ak R₁ at s1
  change Q * y1 - y2 ≤ Q * Ak R₂ at s2
  change Q * y2 - y3 ≤ Q * Ak R₃ at s3
  have t1 : Q * (Q * x0 - y0) ≤ Q * (Q * Ak R₀) := mul_le_mul_of_nonneg_left s0 hQ0
  have t2 : Q * (Q * (Q * x0 - y0)) ≤ Q * (Q * (Q * Ak R₀)) := mul_le_mul_of_nonneg_left t1 hQ0
  have t3 : Q * (Q * (Q * (Q * x0 - y0))) ≤ Q * (Q * (Q * (Q * Ak R₀))) :=
    mul_le_mul_of_nonneg_left t2 hQ0
  have r1 : Q * (Q * y0 - y1) ≤ Q * (Q * Ak R₁) := mul_le_mul_of_nonneg_left s1 hQ0
  have r2 : Q * (Q * (Q * y0 - y1)) ≤ Q * (Q * (Q * Ak R₁)) := mul_le_mul_of_nonneg_left r1 hQ0
  have p1 : Q * (Q * y1 - y2) ≤ Q * (Q * Ak R₂) := mul_le_mul_of_nonneg_left s2 hQ0
  have hsum : Q ^ 4 * x0 - y3 ≤
      Q ^ 4 * Ak R₀ + Q ^ 3 * Ak R₁ + Q ^ 2 * Ak R₂ + Q * Ak R₃ := by
    nlinarith only [t3, r2, p1, s3]
  -- the four terms
  have hQ4 : (0 : ℝ) ≤ Q ^ 4 := by positivity
  have hQ3 : (0 : ℝ) ≤ Q ^ 3 := by positivity
  have hQsq : (0 : ℝ) ≤ Q ^ 2 := by positivity
  have m0 := mul_le_mul_of_nonneg_left hA0 hQ4
  have m1 := mul_le_mul_of_nonneg_left hA1 hQ3
  have m2 := mul_le_mul_of_nonneg_left hA2 hQsq
  have m3 := mul_le_mul_of_nonneg_left hA3 hQ0
  -- polynomial bound: everything is at most 84 Q (Q³ s)²
  set z : ℝ := Q ^ 3 * s with hzdef
  have hz0 : 0 ≤ z := mul_nonneg hQ3 hs0
  have hw : (0 : ℝ) ≤ s ^ 2 := by positivity
  have h8 : (8 : ℝ) ≤ Q ^ 3 := by nlinarith only [hQ2, mul_nonneg hQ0 hQ0]
  have h4 : (4 : ℝ) ≤ Q ^ 2 := by nlinarith only [hQ2]
  have k0 : Q ^ 4 * (225 / 196 * s ^ 2) ≤ 225 / 1568 * (Q * z ^ 2) := by
    have h := mul_le_mul_of_nonneg_left h8 (mul_nonneg hQ4 hw)
    have e : Q * z ^ 2 = Q ^ 4 * s ^ 2 * Q ^ 3 := by rw [hzdef]; ring
    rw [e]
    nlinarith only [h]
  have k1 : Q ^ 3 * (225 / 196 * (2 * Q * s) ^ 2) ≤ 225 / 196 * (Q * z ^ 2) := by
    have h := mul_le_mul_of_nonneg_left h4 (mul_nonneg (mul_nonneg hQ4 hQ0) hw)
    have e : Q * z ^ 2 = Q ^ 4 * Q * s ^ 2 * Q ^ 2 := by rw [hzdef]; ring
    rw [e]
    nlinarith only [h]
  have k2 : Q ^ 2 * (225 / 196 * (4 * Q ^ 2 * s) ^ 2) ≤ 225 / 196 * 8 * (Q * z ^ 2) := by
    have h := mul_le_mul_of_nonneg_left hQ2 (mul_nonneg (mul_nonneg hQ4 hQsq) hw)
    have e : Q * z ^ 2 = Q ^ 4 * Q ^ 2 * s ^ 2 * Q := by rw [hzdef]; ring
    rw [e]
    nlinarith only [h]
  have k3 : Q * (225 / 196 * (8 * Q ^ 3 * s) ^ 2) = 225 / 196 * 64 * (Q * z ^ 2) := by
    rw [hzdef]; ring
  have hz2 : z ^ 2 ≤ 1 / 14400 := by nlinarith only [hz, hz0]
  have hQz : Q * z ^ 2 ≤ Q * (1 / 14400) := mul_le_mul_of_nonneg_left hz2 hQ0
  have hphi : T.phiQ q (2 * a) = Q ^ 4 * x0 - y3 := rfl
  rw [hphi]
  nlinarith only [hsum, m0, m1, m2, m3, k0, k1, k2, k3, hQz, hQ2]

end TorusData
end GapChain

#print axioms GapChain.thermal_le_of_log
#print axioms GapChain.BoxSpectrum.stretch_le
#print axioms GapChain.BoxSpectrum.thermal_two_mul
#print axioms GapChain.BoxSpectrum.log_thermal_two_mul_le
#print axioms GapChain.TorusData.phiQ_le_of_seed

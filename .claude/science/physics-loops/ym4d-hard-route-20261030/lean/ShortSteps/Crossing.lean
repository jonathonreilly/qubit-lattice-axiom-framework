import GapChain.TheoremS

/-! A fractional step for the directional trace test. The starting point is
A1 and A2 in Appendix A of the one-coupling note. All times are integers. -/

namespace GapChain.ShortSteps
noncomputable section

/-- The reciprocal purity on a single time direction. -/
def passes (B : BoxSpectrum) (n : ℕ) (r : ℝ) : Prop :=
  B.weight n ^ 2 ≤ (1 + r) * B.weight (2*n)

theorem normalized (B : BoxSpectrum) (n : ℕ) (r : ℝ) :
    passes B n r ↔
      (1 + B.thermal n)^2 ≤ (1+r) * (1+B.thermal (2*n)) := by
  unfold passes BoxSpectrum.weight
  rw [mul_pow, mul_comm 2 n, pow_mul, mul_left_comm (1+r)]
  exact mul_le_mul_iff_right₀ (by positivity [B.top_pos])

/-- Invert the two-level estimate without roots or division. The
antitone bound is needed to discard the upper branch of the quadratic. -/
theorem invert {B : BoxSpectrum} {n : ℕ} (hn : 3 ≤ n) {r u : ℝ}
    (hp : passes B n r) (hr : 0 ≤ r) (hu : 0 ≤ u) (hsmall : u < 1)
    (hru : r * (1+u^2) ≤ 2*u) : B.thermal n ≤ u := by
  let x := B.thermal n
  have hx : 0 ≤ x := B.thermal_nonneg n
  have hp' := (normalized B n r).mp hp
  have h1 : x ≤ r := by
    suffices 1+x ≤ 1+r by linarith
    apply le_of_mul_le_mul_right _ (show 0 < 1+x by linarith)
    rw [← sq]
    exact hp'.trans (mul_le_mul_of_nonneg_left (add_le_add_right
      (B.thermal_antitone hn (show n ≤ 2*n by omega)) 1) (by linarith))
  have h2 : 2*x ≤ r * (1+x^2) := by
    have hh : B.thermal (2*n) ≤ x^2 := by
      rw [two_mul, sq]
      exact B.thermal_add hn hn
    have ht := hp'.trans (mul_le_mul_of_nonneg_left (add_le_add_right hh 1)
      (by linarith : 0 ≤ 1+r))
    change (1+x)^2 ≤ _ at ht
    linarith
  have hr1 : r < 1 := by
    by_contra! hn'
    nlinarith [mul_le_mul_of_nonneg_right hn' (show 0 ≤ 1+u^2 by positivity),
      sq_pos_of_pos (sub_pos.mpr hsmall)]
  change x ≤ u
  by_contra! h
  have hxu : x*u < 1 := by nlinarith
  have hpos := mul_pos (sub_pos.mpr h) (sub_pos.mpr hxu)
  linarith only [mul_le_mul_of_nonneg_right h2 (show 0 ≤ 1+u^2 by positivity),
    mul_le_mul_of_nonneg_right hru (show 0 ≤ 1+x^2 by positivity), hpos]

/-- Exchange the growing side with time in the two partition functions.
The large-time denominator is bounded below by its top term. -/
theorem cross (T : TorusData) (R : Box) (hv : R.Valid) (i : Axis)
    {n h : ℕ} (hn : 3 ≤ n) (hh : 2*n ≤ h) :
    (n:ℝ) * (2 * Real.log ((T.spectrum (R.replace i h)).weight n) -
      Real.log ((T.spectrum (R.replace i h)).weight (2*n))) ≤
    (h:ℝ) * Real.log (1 + (T.spectrum (R.replace i (2*n))).thermal n) := by
  have hb : 3 ≤ 2*n := by omega
  have hh' : 3 ≤ h := by omega
  have hb₀ : (0:ℝ) < ↑(2*n : ℕ) := by exact_mod_cast (by omega : 0 < 2*n)
  have hh₀ : (0:ℝ) < h := by exact_mod_cast (by omega : 0 < h)
  have htop := (div_le_div_iff₀ hh₀ hb₀).mp
    ((T.pair R hv i).normalized_antitone hn hb hh' hh)
  change Real.log ((T.spectrum (R.replace i n)).weight h) * _ ≤
    Real.log ((T.spectrum (R.replace i n)).weight (2*n)) * _ at htop
  rw [T.cross R hv i h n hh' hn, T.cross R hv i (2*n) n hb hn,
    (T.spectrum (R.replace i (2*n))).log_weight n] at htop
  rw [T.cross R hv i (2*n) h hb hh', BoxSpectrum.log_weight _ h]
  push_cast at htop
  have hpos := Real.log_nonneg (le_add_of_nonneg_right
    ((T.spectrum (R.replace i (2*n))).thermal_nonneg h) : (1:ℝ) ≤ _)
  linarith only [htop, mul_nonneg (Nat.cast_nonneg (α := ℝ) n) hpos]

/-- Concavity of the logarithm between 1 and 1+y, proved with two
tangent lines to avoid any numeric logarithm estimates. -/
theorem log_line {c y : ℝ} (hc : 0 ≤ c) (hc' : c ≤ 1) (hy : 0 ≤ y) :
    c * Real.log (1+y) ≤ Real.log (1+c*y) := by
  have hz : 0 < 1+c*y := by positivity
  have h := Real.log_le_sub_one_of_pos (div_pos (by linarith : 0 < 1+y) hz)
  have g := Real.log_le_sub_one_of_pos (inv_pos.mpr hz)
  rw [Real.log_div (by linarith) hz.ne'] at h
  rw [Real.log_inv] at g
  have he : c*((1+y)/(1+c*y)-1) + (1-c)*((1+c*y)⁻¹-1) = 0 := by
    field_simp
    ring
  linarith only [he, mul_le_mul_of_nonneg_left h hc,
    mul_le_mul_of_nonneg_left g (sub_nonneg.mpr hc')]

def extra : ℝ := 201/500

/-- Upper bound for the excess of the new ratio over one. -/
def cost (y : ℝ) : ℝ := 2 + y + extra * (1+y)^2

theorem compare (T : TorusData) (R : Box) (hv : R.Valid) (i : Axis)
    {n h : ℕ} (hn : 3 ≤ n) (hh : 2*n ≤ h) (hr : 500*h ≤ 1201*n)
    {y : ℝ} (hy : (T.spectrum (R.replace i (2*n))).thermal n ≤ y) :
    passes (T.spectrum (R.replace i h)) n (cost y * y) := by
  let B := T.spectrum (R.replace i h)
  have hn₀ : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hr' : (h:ℝ) ≤ n * (2 + extra) := by
    have ht : 500*(h:ℝ) ≤ 1201*n := by exact_mod_cast hr
    unfold extra
    linarith
  have hy₀ : 0 ≤ y := ((T.spectrum (R.replace i (2*n))).thermal_nonneg n).trans hy
  have he : 0 ≤ extra := by unfold extra; norm_num
  have eg : 1 + cost y * y = (1+y)^2 * (1+extra*y) := by unfold cost; ring
  have hbase := cross T R hv i hn hh
  have hb := hbase.trans (mul_le_mul_of_nonneg_left
    (Real.log_le_log (by linarith [(T.spectrum (R.replace i (2*n))).thermal_nonneg n])
      (add_le_add_right hy 1)) (Nat.cast_nonneg h))
  have hl := hb.trans (mul_le_mul_of_nonneg_right hr'
    (Real.log_nonneg (by linarith : 1 ≤ 1+y)))
  change B.weight n ^ 2 ≤ (1 + cost y * y) * B.weight (2*n)
  rw [eg]
  apply (Real.log_le_log_iff (pow_pos (B.weight_pos n) 2)
    (mul_pos (by positivity) (B.weight_pos (2*n)))).mp
  rw [Real.log_pow, Real.log_mul (by positivity) (B.weight_pos (2*n)).ne',
    Real.log_mul (by positivity) (by positivity), Real.log_pow]
  push_cast
  apply le_of_mul_le_mul_left _ hn₀
  change (n:ℝ) * (2 * Real.log (B.weight n) - Real.log (B.weight (2*n))) ≤ _ at hl
  linarith only [hl, mul_le_mul_of_nonneg_left
    (log_line he (by unfold extra; norm_num) hy₀) hn₀.le]

#print axioms normalized
#print axioms invert
#print axioms cross
#print axioms log_line
#print axioms compare
end
end GapChain.ShortSteps

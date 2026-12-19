import GapChain.TheoremS

/-!
# The cubic free-energy defect with any integer factor (row 1930, Theorem CP, Corollary CS)

Theorem D (b) of row 697 (Claude Fable 5.2) is the case q = 2 (`TorusData.log_seed_le_phi`).
Lemma E′ is row 699 (Codex gpt-6-astra). The transfer-operator input is the abstract
`TorusData`; for Wilson it comes from the construction of Ethan Sussman and Levent Alpoge,
with Claude and Codex as authors of their text (GL8).

`phiQ q n = q⁴ log W(n⁴) − log W((qn)⁴)` reads two cubic tori. It bounds the full thermal
sum of the cube of side `q n` at time `n`, and then, by E′, of the cube of side `2 q n`.
-/

set_option autoImplicit false
noncomputable section

namespace GapChain

namespace BoxSpectrum

variable (B : BoxSpectrum)

/-- Submultiplicativity of the trace at a multiple of the period. -/
theorem log_weight_mul {a : ℕ} (ha : 3 ≤ a) {q : ℕ} (hq : 1 ≤ q) :
    Real.log (B.weight (q * a)) ≤ q * Real.log (B.weight a) := by
  induction q, hq using Nat.le_induction with
  | base => simp
  | succ k hk ih =>
    have h3 : 3 ≤ k * a := ha.trans (Nat.le_mul_of_pos_left a hk)
    have h := Real.log_le_log (B.weight_pos _) (B.weight_add h3 ha)
    rw [Real.log_mul (B.weight_pos _).ne' (B.weight_pos _).ne'] at h
    rw [Nat.succ_mul]
    push_cast
    linarith only [h, ih]

end BoxSpectrum

namespace TorusData

variable (T : TorusData)

/-- Multiplying one spatial period by q costs at most a factor q in log W. -/
theorem log_space_mul (R : Box) (hR : R.Valid) (i : Axis) {a b : ℕ} (ha : 3 ≤ a) (hb : 3 ≤ b)
    {q : ℕ} (hq : 1 ≤ q) :
    Real.log ((T.spectrum (R.replace i (q * b))).weight a) ≤
      q * Real.log ((T.spectrum (R.replace i b)).weight a) := by
  rw [T.cross R hR i a (q * b) ha (hb.trans (Nat.le_mul_of_pos_left b hq)), T.cross R hR i a b ha hb]
  exact (T.spectrum (R.replace i a)).log_weight_mul hb hq

/-- The defect of the two cubic tori of sides n and q n. -/
def phiQ (q n : ℕ) : ℝ :=
  (q : ℝ) ^ 4 * Real.log ((T.spectrum (cube n)).weight n) -
    Real.log ((T.spectrum (cube (q * n))).weight (q * n))

/-- Theorem CP (b): the defect bounds the thermal sum of the cube of side q n at time n. -/
theorem thermal_le_phiQ {q n : ℕ} (hq : 1 ≤ q) (hn : 3 ≤ n) :
    ((q : ℝ) - 1) * Real.log (1 + (T.spectrum (cube (q * n))).thermal n) ≤ T.phiQ q n := by
  let b := q * n
  have hb : 3 ≤ b := hn.trans (Nat.le_mul_of_pos_left n hq)
  let R₀ := cube n
  let R₁ : Box := ⟨b, n, n⟩
  let R₂ : Box := ⟨b, b, n⟩
  let B := T.spectrum (cube b)
  have hq0 : (0 : ℝ) ≤ q := Nat.cast_nonneg q
  have hx : Real.log ((T.spectrum R₁).weight n) ≤ q * Real.log ((T.spectrum R₀).weight n) :=
    T.log_space_mul R₀ ⟨hn, hn, hn⟩ .x hn hn hq
  have hy : Real.log ((T.spectrum R₂).weight n) ≤ q * Real.log ((T.spectrum R₁).weight n) :=
    T.log_space_mul R₁ ⟨hb, hn, hn⟩ .y hn hn hq
  have hz : Real.log (B.weight n) ≤ q * Real.log ((T.spectrum R₂).weight n) :=
    T.log_space_mul R₂ ⟨hb, hb, hn⟩ .z hn hn hq
  have hmono := Real.log_le_log (by linarith [B.thermal_nonneg b] : 0 < 1 + B.thermal b)
    (add_le_add_right (B.thermal_antitone hn (Nat.le_mul_of_pos_left n hq)) 1)
  have hlow : 0 ≤ Real.log (1 + B.thermal n) :=
    Real.log_nonneg (by linarith [B.thermal_nonneg n])
  have hchain : (q : ℝ) * Real.log (B.weight n) ≤
      (q : ℝ) ^ 4 * Real.log ((T.spectrum R₀).weight n) := by
    calc (q : ℝ) * Real.log (B.weight n)
        ≤ q * (q * Real.log ((T.spectrum R₂).weight n)) := mul_le_mul_of_nonneg_left hz hq0
      _ ≤ q * (q * (q * Real.log ((T.spectrum R₁).weight n))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hy hq0) hq0
      _ ≤ q * (q * (q * (q * Real.log ((T.spectrum R₀).weight n)))) :=
        mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hx hq0) hq0) hq0
      _ = _ := by ring
  have e1 := B.log_weight n
  have e2 := B.log_weight b
  have hcast : ((b : ℕ) : ℝ) = (q : ℝ) * n := by simp only [b, Nat.cast_mul]
  rw [hcast] at e2
  change ((q : ℝ) - 1) * Real.log (1 + B.thermal n) ≤
    (q : ℝ) ^ 4 * Real.log ((T.spectrum R₀).weight n) - Real.log (B.weight b)
  have hq1 : (1 : ℝ) ≤ q := by exact_mod_cast hq
  nlinarith only [hchain, e1, e2, hmono, hlow, hq1]

/-- E′ in logarithms on the spectra of the torus data. -/
theorem log_enlarge_side (R : Box) (hR : R.Valid) (i : Axis) {a b h : ℕ} (ha : 3 ≤ a)
    (hab : a < b) (hbh : b ≤ h) :
    Real.log (1 + (T.spectrum (R.replace i h)).thermal a) ≤
      ((h : ℝ) / ((b : ℝ) - a)) * Real.log (1 + (T.spectrum (R.replace i b)).thermal a) := by
  have hb : 3 ≤ b := ha.trans hab.le
  have hE := (T.pair R hR i).lemmaE' ha hab hbh
  rw [T.pair_thermal R hR i (hb.trans hbh), T.pair_thermal R hR i hb] at hE
  have hpos : 0 < 1 + (T.spectrum (R.replace i b)).thermal a := by
    linarith [(T.spectrum (R.replace i b)).thermal_nonneg a]
  have hpos' : 0 < 1 + (T.spectrum (R.replace i h)).thermal a := by
    linarith [(T.spectrum (R.replace i h)).thermal_nonneg a]
  have hl := Real.log_le_log hpos' hE
  rwa [Real.log_rpow hpos] at hl

/-- Corollary CS at h = 2 q n: a small defect of the cubic tori n and q n gives the
thermal seed 1/2 on the cube of side 2 q n at time n. -/
theorem seed_of_phiQ {q n : ℕ} (hq : 3 ≤ q) (hn : 3 ≤ n)
    (h : T.phiQ q n ≤ ((q : ℝ) - 1) / 81) :
    (T.spectrum (cube (2 * (q * n)))).thermal n ≤ 1 / 2 := by
  let b := q * n
  have hq1 : 1 ≤ q := by omega
  have hnb : n < b := by
    have : 3 * n ≤ q * n := Nat.mul_le_mul_right n hq
    omega
  have hb : 3 ≤ b := hn.trans hnb.le
  have h2b : 3 ≤ 2 * b := by omega
  let R₀ := cube b
  let R₁ : Box := ⟨2 * b, b, b⟩
  let R₂ : Box := ⟨2 * b, 2 * b, b⟩
  let A (R : Box) : ℝ := Real.log (1 + (T.spectrum R).thermal n)
  have hA (R : Box) : 0 ≤ A R := Real.log_nonneg (by linarith [(T.spectrum R).thermal_nonneg n])
  have hratio : ((2 * b : ℕ) : ℝ) / ((b : ℝ) - n) ≤ 3 := by
    have hnR : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    have hqR : (3 : ℝ) ≤ q := by exact_mod_cast hq
    have hbR : (b : ℝ) = (q : ℝ) * n := by simp only [b, Nat.cast_mul]
    have hpos : (0 : ℝ) < (b : ℝ) - n := by rw [hbR]; nlinarith
    rw [div_le_iff₀ hpos]
    push_cast
    rw [hbR]
    nlinarith
  have step (R : Box) (hR : R.Valid) (i : Axis) :
      A (R.replace i (2 * b)) ≤ 3 * A (R.replace i b) :=
    (T.log_enlarge_side R hR i hn hnb (by omega : b ≤ 2 * b)).trans
      (mul_le_mul_of_nonneg_right hratio (hA _))
  have hx : A R₁ ≤ 3 * A R₀ := step R₀ ⟨hb, hb, hb⟩ .x
  have hy : A R₂ ≤ 3 * A R₁ := step R₁ ⟨h2b, hb, hb⟩ .y
  have hz : A (cube (2 * b)) ≤ 3 * A R₂ := step R₂ ⟨h2b, h2b, hb⟩ .z
  have h0 : ((q : ℝ) - 1) * A R₀ ≤ ((q : ℝ) - 1) / 81 := (T.thermal_le_phiQ hq1 hn).trans h
  have hq2 : (0 : ℝ) < (q : ℝ) - 1 := by
    have : (3 : ℝ) ≤ q := by exact_mod_cast hq
    linarith
  have h0' : A R₀ ≤ 1 / 81 := by
    have := le_of_mul_le_mul_left (by linarith only [h0] : ((q : ℝ) - 1) * A R₀ ≤ ((q : ℝ) - 1) * (1 / 81)) hq2
    exact this
  have hfin : A (cube (2 * b)) ≤ 1 / 3 := by linarith only [hx, hy, hz, h0']
  let θ := (T.spectrum (cube (2 * b))).thermal n
  have hθ : 0 ≤ θ := (T.spectrum _).thermal_nonneg _
  have hexp : 1 + θ ≤ Real.exp (1 / 3) := by
    have := Real.exp_le_exp.mpr hfin
    rwa [Real.exp_log (by linarith : 0 < 1 + θ)] at this
  have ht := Real.add_one_le_exp (-(1 / 3 : ℝ))
  rw [Real.exp_neg] at ht
  have hu := mul_le_mul_of_nonneg_left ht (Real.exp_pos (1 / 3)).le
  rw [mul_inv_cancel₀ (Real.exp_pos (1 / 3)).ne'] at hu
  change θ ≤ 1 / 2
  linarith only [hexp, hu]

end TorusData
end GapChain

#print axioms GapChain.BoxSpectrum.log_weight_mul
#print axioms GapChain.TorusData.log_space_mul
#print axioms GapChain.TorusData.thermal_le_phiQ
#print axioms GapChain.TorusData.log_enlarge_side
#print axioms GapChain.TorusData.seed_of_phiQ

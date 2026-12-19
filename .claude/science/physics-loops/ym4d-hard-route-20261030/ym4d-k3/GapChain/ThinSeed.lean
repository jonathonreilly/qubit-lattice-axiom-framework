import GapChain.CubicDefect

/-!
# The thin seed box (row 1942, Lemma THIN, first half)

`thin_seed`: if the thermal sum of the cube of side `a + 1` at time `a` is at most
`1/(1664 a³)`, then the thermal sum of the cube of side `4a` at time `a` is at most `1/25`.
The second half of Lemma THIN (the ascent from the pair `(a, (4a)³)`) is Theorem SH of
row 705, line r = 4, a hand proof that is not in Lean.

Input: Lemma E′ in the form `TorusData.log_enlarge_side` (row 699, Codex gpt-6-astra;
row 1930), three times, with exponent `4a/((a + 1) − a) = 4a` on each axis.
-/

set_option autoImplicit false
noncomputable section

namespace GapChain
namespace TorusData

variable (T : TorusData)

theorem thin_seed {a : ℕ} (ha : 3 ≤ a)
    (hs : (T.spectrum (cube (a + 1))).thermal a ≤ 1 / (1664 * (a : ℝ) ^ 3)) :
    (T.spectrum (cube (4 * a))).thermal a ≤ 1 / 25 := by
  let b := a + 1
  let h := 4 * a
  have hab : a < b := by omega
  have hbh : b ≤ h := by omega
  have hb : 3 ≤ b := by omega
  have hh : 3 ≤ h := by omega
  let R₀ := cube b
  let R₁ : Box := ⟨h, b, b⟩
  let R₂ : Box := ⟨h, h, b⟩
  set α : ℝ := (a : ℝ) with hα
  have hα0 : (0 : ℝ) < α := by
    rw [hα]
    exact_mod_cast (show 0 < a by omega)
  let A (R : Box) : ℝ := Real.log (1 + (T.spectrum R).thermal a)
  have hA (R : Box) : 0 ≤ A R := Real.log_nonneg (by linarith [(T.spectrum R).thermal_nonneg a])
  have hratio : ((h : ℕ) : ℝ) / (((b : ℕ) : ℝ) - a) = 4 * α := by
    have e1 : ((b : ℕ) : ℝ) = α + 1 := by simp only [b, Nat.cast_add, Nat.cast_one, hα]
    have e2 : ((h : ℕ) : ℝ) = 4 * α := by simp only [h, Nat.cast_mul, Nat.cast_ofNat, hα]
    have e3 : α + 1 - (a : ℝ) = 1 := by
      rw [hα]
      ring
    rw [e1, e2, e3, div_one]
  have step (R : Box) (hR : R.Valid) (i : Axis) :
      A (R.replace i h) ≤ 4 * α * A (R.replace i b) := by
    have hE := T.log_enlarge_side R hR i ha hab hbh
    rw [hratio] at hE
    exact hE
  have h4 : (0 : ℝ) ≤ 4 * α := by linarith
  have hx : A R₁ ≤ 4 * α * A R₀ := step R₀ ⟨hb, hb, hb⟩ .x
  have hy : A R₂ ≤ 4 * α * A R₁ := step R₁ ⟨hh, hb, hb⟩ .y
  have hz : A (cube h) ≤ 4 * α * A R₂ := step R₂ ⟨hh, hh, hb⟩ .z
  set s : ℝ := (T.spectrum R₀).thermal a with hsdef
  have hs0 : 0 ≤ s := (T.spectrum R₀).thermal_nonneg a
  have h0 : A R₀ ≤ s := by
    have := Real.log_le_sub_one_of_pos (by linarith : 0 < 1 + s)
    change Real.log (1 + s) ≤ s
    linarith
  have hα3 : (0 : ℝ) < α ^ 3 := by positivity
  have hprod : 64 * α ^ 3 * s ≤ 1 / 26 := by
    have hm := mul_le_mul_of_nonneg_left hs (by positivity : (0 : ℝ) ≤ 64 * α ^ 3)
    have e : 64 * α ^ 3 * (1 / (1664 * α ^ 3)) = 1 / 26 := by
      field_simp
      norm_num
    rw [e] at hm
    exact hm
  have hy' : A R₂ ≤ 4 * α * (4 * α * s) :=
    hy.trans (mul_le_mul_of_nonneg_left (hx.trans (mul_le_mul_of_nonneg_left h0 h4)) h4)
  have hfin : A (cube h) ≤ 1 / 26 := by
    have hz' := hz.trans (mul_le_mul_of_nonneg_left hy' h4)
    have e : 4 * α * (4 * α * (4 * α * s)) = 64 * α ^ 3 * s := by ring
    rw [e] at hz'
    exact hz'.trans hprod
  let θ := (T.spectrum (cube h)).thermal a
  have hθ : 0 ≤ θ := (T.spectrum _).thermal_nonneg _
  have hexp : 1 + θ ≤ Real.exp (1 / 26) := by
    have := Real.exp_le_exp.mpr hfin
    rwa [Real.exp_log (by linarith : 0 < 1 + θ)] at this
  have ht := Real.add_one_le_exp (-(1 / 26 : ℝ))
  rw [Real.exp_neg] at ht
  have hu := mul_le_mul_of_nonneg_left ht (Real.exp_pos (1 / 26)).le
  rw [mul_inv_cancel₀ (Real.exp_pos (1 / 26)).ne'] at hu
  change θ ≤ 1 / 25
  linarith only [hexp, hu]

end TorusData
end GapChain

#print axioms GapChain.TorusData.thin_seed

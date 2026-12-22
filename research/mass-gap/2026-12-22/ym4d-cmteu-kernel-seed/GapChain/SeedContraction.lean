import GapChain.CubicDefect

/-!
# The small-defect contraction for the cubic pressure defect (row 2344)

This file formalizes item (1) of FINISH row 2080 (Codex gpt-6.2-astra) in the form checked
in row 2206 (Claude Opus 5.5), and step P1 of row 2214 for the dyadic ratio 512.
The transfer-operator input is the abstract `TorusData` of `TheoremS.lean`; for Wilson it
comes from the construction of Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text (GL8).

Contents.
* `purity_finite`, `BoxSpectrum.purity_step`: `2 (S₂² − S₄) ≤ (S₁² − S₂)²` for the power
  sums of one spectrum (Step S, combinatorial part).
* `BoxSpectrum.drop_contract`: `z ≤ 1/12 → z' ≤ (11/20) z²` for `z = 2F(t) − F(2t)`
  (Step S).
* `FourAxis.contract`: `A(x) ≤ 1/100 → A(2x) ≤ 70 A(x)²` (Step W, equation (2)).
* `TorusData.phi_double`, `phi_iter`: the same on cubes, iterated.
* `TorusData.phiQ512_of_phi`: `phi D ≤ 1/100 → phiQ 512 (64 D) ≤ 511·3/20` (P1 at Q = 512).
-/

set_option autoImplicit false
noncomputable section

open Filter
open scoped Topology BigOperators

namespace GapChain

/-! ## Step S: one spectrum -/

/-- Adding one nonnegative number keeps the purity inequality. -/
theorem purity_add {s1 s2 s4 y : ℝ} (hy : 0 ≤ y)
    (h1 : 2 * (s2 ^ 2 - s4) ≤ (s1 ^ 2 - s2) ^ 2) (h2 : s2 ≤ s1 ^ 2) (h3 : 1 ≤ s1) :
    2 * ((s2 + y ^ 2) ^ 2 - (s4 + y ^ 4)) ≤ ((s1 + y) ^ 2 - (s2 + y ^ 2)) ^ 2 ∧
      s2 + y ^ 2 ≤ (s1 + y) ^ 2 ∧ 1 ≤ s1 + y := by
  have t1 : 0 ≤ s1 * y * (s1 ^ 2 - s2) :=
    mul_nonneg (mul_nonneg (by linarith) hy) (by linarith)
  have t2 : 0 ≤ y ^ 2 * (s1 ^ 2 - s2) := mul_nonneg (sq_nonneg y) (by linarith)
  have t3 : 0 ≤ s1 * y := mul_nonneg (by linarith) hy
  refine ⟨?_, ?_, by linarith⟩
  · nlinarith [t1, t2]
  · nlinarith [t3]

/-- The purity inequality for `1, x₀, …, x_{n-1}`: `2 (S₂² − S₄) ≤ (S₁² − S₂)²`. -/
theorem purity_finite {x : ℕ → ℝ} (hx : ∀ i, 0 ≤ x i) (n : ℕ) :
    2 * ((1 + ∑ i ∈ Finset.range n, x i ^ 2) ^ 2 - (1 + ∑ i ∈ Finset.range n, x i ^ 4)) ≤
        ((1 + ∑ i ∈ Finset.range n, x i) ^ 2 - (1 + ∑ i ∈ Finset.range n, x i ^ 2)) ^ 2 ∧
      1 + ∑ i ∈ Finset.range n, x i ^ 2 ≤ (1 + ∑ i ∈ Finset.range n, x i) ^ 2 ∧
      1 ≤ 1 + ∑ i ∈ Finset.range n, x i := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    obtain ⟨h1, h2, h3⟩ := ih
    simp only [Finset.sum_range_succ, ← add_assoc]
    exact purity_add (hx n) h1 h2 h3

namespace BoxSpectrum

variable (B : BoxSpectrum)

/-- Step S, combinatorial part, for the spectrum with its multiplicities. -/
theorem purity_step {t : ℕ} (ht : 3 ≤ t) :
    2 * ((1 + B.thermal (2 * t)) ^ 2 - (1 + B.thermal (2 * (2 * t)))) ≤
        ((1 + B.thermal t) ^ 2 - (1 + B.thermal (2 * t))) ^ 2 ∧
      1 + B.thermal (2 * t) ≤ (1 + B.thermal t) ^ 2 := by
  let x : ℕ → ℝ := fun i => B.ratio i ^ t
  have hx : ∀ i, 0 ≤ x i := fun i => pow_nonneg (B.nonneg i) t
  have e2 : (fun i => x i ^ 2) = fun i => B.ratio i ^ (2 * t) := by
    funext i
    show (B.ratio i ^ t) ^ 2 = B.ratio i ^ (2 * t)
    rw [← pow_mul, mul_comm]
  have e4 : (fun i => x i ^ 4) = fun i => B.ratio i ^ (2 * (2 * t)) := by
    funext i
    show (B.ratio i ^ t) ^ 4 = B.ratio i ^ (2 * (2 * t))
    rw [← pow_mul]
    congr 1
    omega
  have s1 : HasSum x (B.thermal t) := (B.summable ht).hasSum
  have s2 : HasSum (fun i => x i ^ 2) (B.thermal (2 * t)) := by
    rw [e2]
    exact (B.summable (by omega : 3 ≤ 2 * t)).hasSum
  have s4 : HasSum (fun i => x i ^ 4) (B.thermal (2 * (2 * t))) := by
    rw [e4]
    exact (B.summable (by omega : 3 ≤ 2 * (2 * t))).hasSum
  have T1 := s1.tendsto_sum_nat.const_add 1
  have T2 := s2.tendsto_sum_nat.const_add 1
  have T4 := s4.tendsto_sum_nat.const_add 1
  constructor
  · exact le_of_tendsto_of_tendsto' (((T2.pow 2).sub T4).const_mul 2)
      (((T1.pow 2).sub T2).pow 2) (fun n => (purity_finite hx n).1)
  · exact le_of_tendsto_of_tendsto' T2 (T1.pow 2) (fun n => (purity_finite hx n).2.1)

/-- `2 F(t) − F(2t)` for the trace weight `F = log weight`. This is `−log` of the purity. -/
def drop (t : ℕ) : ℝ := 2 * Real.log (B.weight t) - Real.log (B.weight (2 * t))

theorem drop_eq (t : ℕ) :
    B.drop t = 2 * Real.log (1 + B.thermal t) - Real.log (1 + B.thermal (2 * t)) := by
  unfold drop
  rw [B.log_weight, B.log_weight]
  push_cast
  ring

end BoxSpectrum

/-- Step S, analytic part, on three real numbers. -/
theorem drop_real {S1 S2 S4 : ℝ} (h1 : 1 ≤ S1) (h2 : 1 ≤ S2) (h4 : 1 ≤ S4)
    (hp : 2 * (S2 ^ 2 - S4) ≤ (S1 ^ 2 - S2) ^ 2) (h21 : S2 ≤ S1 ^ 2) (h42 : S4 ≤ S2 ^ 2)
    (hz : 2 * Real.log S1 - Real.log S2 ≤ 1 / 12) :
    2 * Real.log S2 - Real.log S4 ≤ 11 / 20 * (2 * Real.log S1 - Real.log S2) ^ 2 := by
  have p1 : 0 < S1 := by linarith
  have p2 : 0 < S2 := by linarith
  have p4 : 0 < S4 := by linarith
  have hR : Real.exp (2 * Real.log S1 - Real.log S2) = S1 ^ 2 / S2 := by
    rw [Real.exp_sub, Real.exp_log p2, two_mul, Real.exp_add, Real.exp_log p1]
    ring
  have hz0 : 0 ≤ 2 * Real.log S1 - Real.log S2 := by
    have := Real.log_le_log p2 h21
    rw [Real.log_pow] at this
    push_cast at this
    linarith
  obtain ⟨z, hzdef⟩ : ∃ z, z = 2 * Real.log S1 - Real.log S2 := ⟨_, rfl⟩
  rw [← hzdef] at hz hz0 hR ⊢
  have q2 : z ^ 2 ≤ z / 12 := by nlinarith
  have q3 : z ^ 3 ≤ z ^ 2 / 12 := by
    nlinarith [mul_nonneg (mul_nonneg hz0 hz0) (sub_nonneg.2 hz)]
  have hexp : Real.exp z ≤ 1 + 169 / 162 * z := by
    have hb := Real.exp_bound' hz0 (by linarith : z ≤ 1) (show 0 < 3 by norm_num)
    norm_num [Finset.sum_range_succ] at hb
    linarith
  have hw0 : 0 ≤ S1 ^ 2 / S2 - 1 := by
    rw [sub_nonneg, le_div_iff₀ p2]
    linarith
  have hw : S1 ^ 2 / S2 - 1 ≤ 169 / 162 * z := by linarith
  have hy0 : 0 ≤ 1 - S4 / S2 ^ 2 := by
    rw [sub_nonneg, div_le_one (by positivity)]
    exact h42
  have hy2 : 2 * (1 - S4 / S2 ^ 2) ≤ (S1 ^ 2 / S2 - 1) ^ 2 := by
    have e : (S1 ^ 2 / S2 - 1) ^ 2 - 2 * (1 - S4 / S2 ^ 2) =
        ((S1 ^ 2 - S2) ^ 2 - 2 * (S2 ^ 2 - S4)) / S2 ^ 2 := by
      field_simp
    have : 0 ≤ ((S1 ^ 2 - S2) ^ 2 - 2 * (S2 ^ 2 - S4)) / S2 ^ 2 :=
      div_nonneg (by linarith) (by positivity)
    linarith
  obtain ⟨y, hydef⟩ : ∃ y, y = 1 - S4 / S2 ^ 2 := ⟨_, rfl⟩
  rw [← hydef] at hy0 hy2
  have hsq := pow_le_pow_left₀ hw0 hw 2
  have hz2 : z ^ 2 ≤ 1 / 144 := by nlinarith
  have hy : y ≤ 109 / 200 * z ^ 2 := by nlinarith [hsq, hy2]
  have hy' : y ≤ 1 / 264 := by linarith
  have hlog : 2 * Real.log S2 - Real.log S4 = -Real.log (1 - y) := by
    have e : 1 - y = S4 / S2 ^ 2 := by rw [hydef]; ring
    rw [e, Real.log_div p4.ne' (by positivity), Real.log_pow]
    push_cast
    ring
  have hinv := Real.one_sub_inv_le_log_of_pos (show 0 < 1 - y by linarith)
  have hinv2 : (1 - y)⁻¹ ≤ 1 + 264 / 263 * y := by
    rw [inv_eq_one_div, div_le_iff₀ (by linarith)]
    nlinarith [mul_nonneg hy0 (sub_nonneg.2 hy')]
  rw [hlog]
  nlinarith [sq_nonneg z]

namespace BoxSpectrum

variable (B : BoxSpectrum)

theorem drop_nonneg {t : ℕ} (ht : 3 ≤ t) : 0 ≤ B.drop t := by
  rw [B.drop_eq]
  have hpos : 0 < 1 + B.thermal (2 * t) := by linarith [B.thermal_nonneg (2 * t)]
  have := Real.log_le_log hpos (B.purity_step ht).2
  rw [Real.log_pow] at this
  push_cast at this
  linarith

/-- Step S: a small drop at period `t` gives a quadratically small drop at period `2t`. -/
theorem drop_contract {t : ℕ} (ht : 3 ≤ t) (h : B.drop t ≤ 1 / 12) :
    B.drop (2 * t) ≤ 11 / 20 * B.drop t ^ 2 := by
  rw [B.drop_eq t] at h ⊢
  rw [B.drop_eq (2 * t)]
  exact drop_real (by linarith [B.thermal_nonneg t]) (by linarith [B.thermal_nonneg (2 * t)])
    (by linarith [B.thermal_nonneg (2 * (2 * t))]) (B.purity_step ht).1 (B.purity_step ht).2
    (B.purity_step (by omega : 3 ≤ 2 * t)).2 h

end BoxSpectrum

/-! ## Step W: four axes -/

/-- A function of four periods (time, x, y, z) whose drop along each axis is nonnegative
and contracts as in Step S. All periods are at least three. -/
structure FourAxis (G : ℕ → ℕ → ℕ → ℕ → ℝ) : Prop where
  n0 : ∀ a x y z : ℕ, 3 ≤ a → 3 ≤ x → 3 ≤ y → 3 ≤ z →
    0 ≤ 2 * G a x y z - G (2 * a) x y z
  n1 : ∀ a x y z : ℕ, 3 ≤ a → 3 ≤ x → 3 ≤ y → 3 ≤ z →
    0 ≤ 2 * G a x y z - G a (2 * x) y z
  n2 : ∀ a x y z : ℕ, 3 ≤ a → 3 ≤ x → 3 ≤ y → 3 ≤ z →
    0 ≤ 2 * G a x y z - G a x (2 * y) z
  n3 : ∀ a x y z : ℕ, 3 ≤ a → 3 ≤ x → 3 ≤ y → 3 ≤ z →
    0 ≤ 2 * G a x y z - G a x y (2 * z)
  c0 : ∀ a x y z : ℕ, 3 ≤ a → 3 ≤ x → 3 ≤ y → 3 ≤ z →
    2 * G a x y z - G (2 * a) x y z ≤ 1 / 12 →
    2 * G (2 * a) x y z - G (2 * (2 * a)) x y z ≤
      11 / 20 * (2 * G a x y z - G (2 * a) x y z) ^ 2
  c1 : ∀ a x y z : ℕ, 3 ≤ a → 3 ≤ x → 3 ≤ y → 3 ≤ z →
    2 * G a x y z - G a (2 * x) y z ≤ 1 / 12 →
    2 * G a (2 * x) y z - G a (2 * (2 * x)) y z ≤
      11 / 20 * (2 * G a x y z - G a (2 * x) y z) ^ 2
  c2 : ∀ a x y z : ℕ, 3 ≤ a → 3 ≤ x → 3 ≤ y → 3 ≤ z →
    2 * G a x y z - G a x (2 * y) z ≤ 1 / 12 →
    2 * G a x (2 * y) z - G a x (2 * (2 * y)) z ≤
      11 / 20 * (2 * G a x y z - G a x (2 * y) z) ^ 2
  c3 : ∀ a x y z : ℕ, 3 ≤ a → 3 ≤ x → 3 ≤ y → 3 ≤ z →
    2 * G a x y z - G a x y (2 * z) ≤ 1 / 12 →
    2 * G a x y (2 * z) - G a x y (2 * (2 * z)) ≤
      11 / 20 * (2 * G a x y z - G a x y (2 * z)) ^ 2

/-- The arithmetic of Step W. `s = A(x₀)`, `A_k = A(x_k)` with `x_k` the first `k` periods
doubled, `b_k` the drop that Step S squares, `e_k` the drop at the doubled box. -/
theorem four_step_arith {s A1 A2 A3 A4 b0 b1 b2 b3 e0 e1 e2 e3 : ℝ} (hs : s ≤ 1 / 100)
    (hb0 : 0 ≤ b0) (hb0' : b0 ≤ s) (he0 : b0 ≤ 1 / 12 → e0 ≤ 11 / 20 * b0 ^ 2)
    (hA1 : A1 ≤ 2 * s + e0)
    (hb1 : 0 ≤ b1) (hb1' : b1 ≤ A1) (he1 : b1 ≤ 1 / 12 → e1 ≤ 11 / 20 * b1 ^ 2)
    (hA2 : A2 ≤ 2 * A1 + e1)
    (hb2 : 0 ≤ b2) (hb2' : b2 ≤ A2) (he2 : b2 ≤ 1 / 12 → e2 ≤ 11 / 20 * b2 ^ 2)
    (hA3 : A3 ≤ 2 * A2 + e2)
    (hb3 : 0 ≤ b3) (hb3' : b3 ≤ A3) (he3 : b3 ≤ 1 / 12 → e3 ≤ 11 / 20 * b3 ^ 2)
    (hA4 : A4 = 8 * e0 + 4 * e1 + 2 * e2 + e3) : A4 ≤ 70 * s ^ 2 := by
  have s0 : 0 ≤ s := hb0.trans hb0'
  have ss : s ^ 2 ≤ s / 100 := by nlinarith
  have E0 : e0 ≤ 11 / 20 * s ^ 2 := by
    have := he0 (by linarith)
    have q := pow_le_pow_left₀ hb0 hb0' 2
    linarith
  have B1 : A1 ≤ 201 / 100 * s := by linarith
  have E1 : e1 ≤ 223 / 100 * s ^ 2 := by
    have := he1 (by linarith)
    have q := pow_le_pow_left₀ hb1 (hb1'.trans B1) 2
    nlinarith [q, sq_nonneg s]
  have B2 : A2 ≤ 405 / 100 * s := by linarith
  have E2 : e2 ≤ 903 / 100 * s ^ 2 := by
    have := he2 (by linarith)
    have q := pow_le_pow_left₀ hb2 (hb2'.trans B2) 2
    nlinarith [q, sq_nonneg s]
  have B3 : A3 ≤ 82 / 10 * s := by linarith
  have E3 : e3 ≤ 37 * s ^ 2 := by
    have := he3 (by linarith)
    have q := pow_le_pow_left₀ hb3 (hb3'.trans B3) 2
    nlinarith [q, sq_nonneg s]
  nlinarith [sq_nonneg s]

namespace FourAxis

variable {G : ℕ → ℕ → ℕ → ℕ → ℝ}

/-- `A(x) = 16 F(x) − F(2x) ≥ 0`. -/
theorem nonneg (H : FourAxis G) {a x y z : ℕ} (ha : 3 ≤ a) (hx : 3 ≤ x) (hy : 3 ≤ y)
    (hz : 3 ≤ z) : 0 ≤ 16 * G a x y z - G (2 * a) (2 * x) (2 * y) (2 * z) := by
  have ha2 : 3 ≤ 2 * a := by omega
  have hx2 : 3 ≤ 2 * x := by omega
  have hy2 : 3 ≤ 2 * y := by omega
  linarith [H.n0 a x y z ha hx hy hz, H.n1 (2 * a) x y z ha2 hx hy hz,
    H.n2 (2 * a) (2 * x) y z ha2 hx2 hy hz, H.n3 (2 * a) (2 * x) (2 * y) z ha2 hx2 hy2 hz]

/-- Equation (2) of row 2080: `A(x) ≤ 1/100 → A(2x) ≤ 70 A(x)²`, any periods ≥ 3. -/
theorem contract (H : FourAxis G) {a x y z : ℕ} (ha : 3 ≤ a) (hx : 3 ≤ x) (hy : 3 ≤ y)
    (hz : 3 ≤ z) (h : 16 * G a x y z - G (2 * a) (2 * x) (2 * y) (2 * z) ≤ 1 / 100) :
    16 * G (2 * a) (2 * x) (2 * y) (2 * z) -
        G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * (2 * z)) ≤
      70 * (16 * G a x y z - G (2 * a) (2 * x) (2 * y) (2 * z)) ^ 2 := by
  have ha2 : 3 ≤ 2 * a := by omega
  have hx2 : 3 ≤ 2 * x := by omega
  have hy2 : 3 ≤ 2 * y := by omega
  have hz2 : 3 ≤ 2 * z := by omega
  have ha4 : 3 ≤ 2 * (2 * a) := by omega
  have hx4 : 3 ≤ 2 * (2 * x) := by omega
  have hy4 : 3 ≤ 2 * (2 * y) := by omega
  refine four_step_arith
    (A1 := 16 * G (2 * a) x y z - G (2 * (2 * a)) (2 * x) (2 * y) (2 * z))
    (A2 := 16 * G (2 * a) (2 * x) y z - G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z))
    (A3 := 16 * G (2 * a) (2 * x) (2 * y) z -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z))
    (b0 := 2 * G a (2 * x) (2 * y) (2 * z) - G (2 * a) (2 * x) (2 * y) (2 * z))
    (e0 := 2 * G (2 * a) (2 * x) (2 * y) (2 * z) - G (2 * (2 * a)) (2 * x) (2 * y) (2 * z))
    (b1 := 2 * G (2 * (2 * a)) x (2 * y) (2 * z) - G (2 * (2 * a)) (2 * x) (2 * y) (2 * z))
    (e1 := 2 * G (2 * (2 * a)) (2 * x) (2 * y) (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z))
    (b2 := 2 * G (2 * (2 * a)) (2 * (2 * x)) y (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z))
    (e2 := 2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z))
    (b3 := 2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) z -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z))
    (e3 := 2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * (2 * z)))
    h ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_
  · exact H.n0 a (2 * x) (2 * y) (2 * z) ha hx2 hy2 hz2
  · linarith [H.n1 a x y z ha hx hy hz, H.n2 a (2 * x) y z ha hx2 hy hz,
      H.n3 a (2 * x) (2 * y) z ha hx2 hy2 hz]
  · exact H.c0 a (2 * x) (2 * y) (2 * z) ha hx2 hy2 hz2
  · linarith [H.n0 a x y z ha hx hy hz]
  · exact H.n1 (2 * (2 * a)) x (2 * y) (2 * z) ha4 hx hy2 hz2
  · linarith [H.n0 (2 * a) x y z ha2 hx hy hz, H.n2 (2 * (2 * a)) x y z ha4 hx hy hz,
      H.n3 (2 * (2 * a)) x (2 * y) z ha4 hx hy2 hz]
  · exact H.c1 (2 * (2 * a)) x (2 * y) (2 * z) ha4 hx hy2 hz2
  · linarith [H.n1 (2 * a) x y z ha2 hx hy hz]
  · exact H.n2 (2 * (2 * a)) (2 * (2 * x)) y (2 * z) ha4 hx4 hy hz2
  · linarith [H.n0 (2 * a) (2 * x) y z ha2 hx2 hy hz,
      H.n1 (2 * (2 * a)) (2 * x) y z ha4 hx2 hy hz,
      H.n3 (2 * (2 * a)) (2 * (2 * x)) y z ha4 hx4 hy hz]
  · exact H.c2 (2 * (2 * a)) (2 * (2 * x)) y (2 * z) ha4 hx4 hy hz2
  · linarith [H.n2 (2 * a) (2 * x) y z ha2 hx2 hy hz]
  · exact H.n3 (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) z ha4 hx4 hy4 hz
  · linarith [H.n0 (2 * a) (2 * x) (2 * y) z ha2 hx2 hy2 hz,
      H.n1 (2 * (2 * a)) (2 * x) (2 * y) z ha4 hx2 hy2 hz,
      H.n2 (2 * (2 * a)) (2 * (2 * x)) (2 * y) z ha4 hx4 hy2 hz]
  · exact H.c3 (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) z ha4 hx4 hy4 hz
  · ring

end FourAxis

namespace TorusData

variable (T : TorusData)

/-- `F(a; x, y, z) = log` of the trace weight at time `a` on the box `(x, y, z)`. -/
def G (a x y z : ℕ) : ℝ := Real.log ((T.spectrum ⟨x, y, z⟩).weight a)

theorem G_swap_x {a x y z : ℕ} (ha : 3 ≤ a) (hx : 3 ≤ x) (hy : 3 ≤ y) (hz : 3 ≤ z) :
    T.G a x y z = T.G x a y z :=
  congrArg Real.log (T.cross ⟨x, y, z⟩ ⟨hx, hy, hz⟩ .x a x ha hx)

theorem G_swap_y {a x y z : ℕ} (ha : 3 ≤ a) (hx : 3 ≤ x) (hy : 3 ≤ y) (hz : 3 ≤ z) :
    T.G a x y z = T.G y x a z :=
  congrArg Real.log (T.cross ⟨x, y, z⟩ ⟨hx, hy, hz⟩ .y a y ha hy)

theorem G_swap_z {a x y z : ℕ} (ha : 3 ≤ a) (hx : 3 ≤ x) (hy : 3 ≤ y) (hz : 3 ≤ z) :
    T.G a x y z = T.G z x y a :=
  congrArg Real.log (T.cross ⟨x, y, z⟩ ⟨hx, hy, hz⟩ .z a z ha hz)

/-- Step S holds along each of the four axes: along time directly, along a spatial axis
after the exchange `cross`. -/
theorem fourAxis : FourAxis T.G where
  n0 := fun a x y z ha _ _ _ => (T.spectrum ⟨x, y, z⟩).drop_nonneg ha
  c0 := fun a x y z ha _ _ _ h => (T.spectrum ⟨x, y, z⟩).drop_contract ha h
  n1 := fun a x y z ha hx hy hz => by
    rw [T.G_swap_x ha hx hy hz, T.G_swap_x ha (by omega : 3 ≤ 2 * x) hy hz]
    exact (T.spectrum ⟨a, y, z⟩).drop_nonneg hx
  c1 := fun a x y z ha hx hy hz h => by
    rw [T.G_swap_x ha hx hy hz, T.G_swap_x ha (by omega : 3 ≤ 2 * x) hy hz] at h ⊢
    rw [T.G_swap_x ha (by omega : 3 ≤ 2 * (2 * x)) hy hz]
    exact (T.spectrum ⟨a, y, z⟩).drop_contract hx h
  n2 := fun a x y z ha hx hy hz => by
    rw [T.G_swap_y ha hx hy hz, T.G_swap_y ha hx (by omega : 3 ≤ 2 * y) hz]
    exact (T.spectrum ⟨x, a, z⟩).drop_nonneg hy
  c2 := fun a x y z ha hx hy hz h => by
    rw [T.G_swap_y ha hx hy hz, T.G_swap_y ha hx (by omega : 3 ≤ 2 * y) hz] at h ⊢
    rw [T.G_swap_y ha hx (by omega : 3 ≤ 2 * (2 * y)) hz]
    exact (T.spectrum ⟨x, a, z⟩).drop_contract hy h
  n3 := fun a x y z ha hx hy hz => by
    rw [T.G_swap_z ha hx hy hz, T.G_swap_z ha hx hy (by omega : 3 ≤ 2 * z)]
    exact (T.spectrum ⟨x, y, a⟩).drop_nonneg hz
  c3 := fun a x y z ha hx hy hz h => by
    rw [T.G_swap_z ha hx hy hz, T.G_swap_z ha hx hy (by omega : 3 ≤ 2 * z)] at h ⊢
    rw [T.G_swap_z ha hx hy (by omega : 3 ≤ 2 * (2 * z))]
    exact (T.spectrum ⟨x, y, a⟩).drop_contract hz h

theorem phi_eq_G (n : ℕ) :
    T.phi n = 16 * T.G n n n n - T.G (2 * n) (2 * n) (2 * n) (2 * n) := rfl

theorem phi_nonneg {n : ℕ} (hn : 3 ≤ n) : 0 ≤ T.phi n := by
  rw [T.phi_eq_G]
  exact T.fourAxis.nonneg hn hn hn hn

/-- The contraction on cubes: `phi n ≤ 1/100 → phi (2n) ≤ 70 (phi n)²`.
Here `phi n = 16 log W(n⁴) − log W((2n)⁴)`. -/
theorem phi_double {n : ℕ} (hn : 3 ≤ n) (h : T.phi n ≤ 1 / 100) :
    T.phi (2 * n) ≤ 70 * T.phi n ^ 2 := by
  rw [T.phi_eq_G] at h
  rw [T.phi_eq_G, T.phi_eq_G]
  exact T.fourAxis.contract hn hn hn hn h

/-- `k` doublings from the sublevel `1/100`. -/
theorem phi_iter {D : ℕ} (hD : 3 ≤ D) (h : T.phi D ≤ 1 / 100) (k : ℕ) :
    T.phi (2 ^ k * D) ≤ (7 / 10 : ℝ) ^ (2 ^ k) / 70 := by
  induction k with
  | zero =>
    rw [pow_zero, one_mul, pow_one]
    linarith
  | succ k ih =>
    have hn : 3 ≤ 2 ^ k * D := hD.trans (Nat.le_mul_of_pos_left D (by positivity))
    have hp : (7 / 10 : ℝ) ^ (2 ^ k) ≤ 7 / 10 := by
      have := pow_le_pow_of_le_one (by norm_num : (0 : ℝ) ≤ 7 / 10) (by norm_num)
        (Nat.one_le_two_pow : 1 ≤ 2 ^ k)
      rwa [pow_one] at this
    have h0 := T.phi_nonneg hn
    have hstep := T.phi_double hn (by linarith)
    have e : 2 ^ (k + 1) * D = 2 * (2 ^ k * D) := by ring
    have hsq : T.phi (2 ^ k * D) ^ 2 ≤ ((7 / 10 : ℝ) ^ (2 ^ k) / 70) ^ 2 :=
      pow_le_pow_left₀ h0 ih 2
    have e2 : (7 / 10 : ℝ) ^ (2 ^ (k + 1)) = ((7 / 10 : ℝ) ^ (2 ^ k)) ^ 2 := by
      rw [← pow_mul, pow_succ]
    rw [e, e2]
    nlinarith [hsq]

/-- Doubling the ratio: `Φ_{2q}(n) = 16 Φ_q(n) + phi (q n)`. -/
theorem phiQ_double (q n : ℕ) : T.phiQ (2 * q) n = 16 * T.phiQ q n + T.phi (q * n) := by
  unfold phiQ phi
  rw [Nat.mul_assoc]
  push_cast
  ring

/-- The dyadic telescope: `Φ_{2^h}(n) ≤ ((16^h − 1)/15) ε` if `phi ≤ ε` on the `h` cubes. -/
theorem phiQ_dyadic (n : ℕ) (ε : ℝ) (h : ℕ) (hb : ∀ b < h, T.phi (2 ^ b * n) ≤ ε) :
    T.phiQ (2 ^ h) n ≤ ((16 : ℝ) ^ h - 1) / 15 * ε := by
  induction h with
  | zero => simp [phiQ]
  | succ h ih =>
    have e : 2 ^ (h + 1) = 2 * 2 ^ h := by ring
    have i1 := ih (fun b hb' => hb b (by omega))
    have i2 := hb h (by omega)
    rw [e, T.phiQ_double, pow_succ]
    linarith

/-- P1 of row 2214 at the dyadic ratio 512 after six doublings:
`phi D ≤ 1/100 → Φ_512(64 D) ≤ 511·3/20`. -/
theorem phiQ512_of_phi {D : ℕ} (hD : 3 ≤ D) (h : T.phi D ≤ 1 / 100) :
    T.phiQ 512 (64 * D) ≤ 511 * 3 / 20 := by
  have key := T.phiQ_dyadic (64 * D) ((7 / 10 : ℝ) ^ 64 / 70) 9 (fun b _ => by
    have e : 2 ^ b * (64 * D) = 2 ^ (b + 6) * D := by ring
    rw [e]
    refine (T.phi_iter hD h (b + 6)).trans ?_
    have h64 : 64 ≤ 2 ^ (b + 6) :=
      le_trans (by norm_num) (Nat.pow_le_pow_right (by norm_num) (Nat.le_add_left 6 b))
    have := pow_le_pow_of_le_one (by norm_num : (0 : ℝ) ≤ 7 / 10) (by norm_num) h64
    linarith)
  have e9 : (2 : ℕ) ^ 9 = 512 := by norm_num
  rw [e9] at key
  refine key.trans ?_
  norm_num

end TorusData
end GapChain

#print axioms GapChain.purity_finite
#print axioms GapChain.BoxSpectrum.purity_step
#print axioms GapChain.BoxSpectrum.drop_nonneg
#print axioms GapChain.BoxSpectrum.drop_contract
#print axioms GapChain.four_step_arith
#print axioms GapChain.FourAxis.contract
#print axioms GapChain.TorusData.fourAxis
#print axioms GapChain.TorusData.phi_nonneg
#print axioms GapChain.TorusData.phi_double
#print axioms GapChain.TorusData.phi_iter
#print axioms GapChain.TorusData.phiQ_dyadic
#print axioms GapChain.TorusData.phiQ512_of_phi

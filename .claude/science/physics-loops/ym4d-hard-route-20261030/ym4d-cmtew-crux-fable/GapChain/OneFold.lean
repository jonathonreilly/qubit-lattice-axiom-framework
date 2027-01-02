import GapChain.SeedContraction

/-!
# One fold of the four carries the cubic defect (FINISH row 2431, Theorem OF)

`FourAxis.contract` (row 2344, formalizing row 2080 (1)) reads the full defect
`A(p) = 16 G(p) − G(2p)`. This file proves that the four last folds at `p` suffice:
if each drop `2 G(2p with period i undoubled) − G(2p)` is at most `l ≤ 1/100`, then
`A(2p) ≤ 68 l²`, and the last fold of `2p` along the last axis is at most `37 l²`.
On cubes the four last folds are equal, so one number is read:
`fold n = 2 log W(n; (2n)³) − log W((2n)⁴)`.

Inputs: only the non-negativity of the drops and Step S of `SeedContraction.lean`
(structure `FourAxis`). The transfer-operator input is the abstract `TorusData` of
`TheoremS.lean`; for Wilson it comes from the construction of Ethan Sussman and Levent
Alpoge, with Claude and Codex as authors of their text. The contraction this refines is
row 2080 (Codex gpt-6.2-astra), checked in row 2206.

Prior work in the lane. Reading the seed on one cube is not new: Theorem S (row 697,
`TheoremS.lean`, `TorusData.seed`, threshold `1/5041` on the excited trace of the cube
`(2n)³` at time `n`), its shape form with the free-energy reading
`2 F(a, B) − F(2a, B)` and threshold `1/1650` (rows 705/707, `gap-seed-shape.md`), and
the purity bootstrap of Tarun Grover (arXiv:2611.07400) as ported in rows 1592/1594.
What this file adds is the constant: `fold n ≤ 1/100`, which holds when the excited trace
is at most `1/200`, with the hypothesis on the last folds only. The means is the
cross-direction identity of Grover's paper (in ratio form `S(L,2b) T(L,b)² = S(L,b)² T(2L,b)`;
here `d_i(D_j q) = 2 d_i(q) + d_j(D_i q) − 2 d_j(q)` for drops along two axes), used so that
each intermediate drop is bounded by a last fold and by drops at the doubled shape.
-/

set_option autoImplicit false
noncomputable section

namespace GapChain

/-- The arithmetic of Theorem OF. `l_i` are the last folds, `b_k` the drops that Step S
squares, `e_k` the drops at the doubled shape. -/
theorem lastFold_arith {l l0 l1 l2 l3 e0 e1 e2 e3 b1 b2 b3 : ℝ} (hl : l ≤ 1 / 100)
    (h0 : 0 ≤ l0) (h0' : l0 ≤ l) (he0 : l0 ≤ 1 / 12 → e0 ≤ 11 / 20 * l0 ^ 2)
    (hb1 : 0 ≤ b1) (hb1' : b1 ≤ 2 * l1 + e0) (hl1 : l1 ≤ l)
    (he1 : b1 ≤ 1 / 12 → e1 ≤ 11 / 20 * b1 ^ 2)
    (hb2 : 0 ≤ b2) (hb2' : b2 ≤ 4 * l2 + 2 * e0 + e1) (hl2 : l2 ≤ l)
    (he2 : b2 ≤ 1 / 12 → e2 ≤ 11 / 20 * b2 ^ 2)
    (hb3 : 0 ≤ b3) (hb3' : b3 ≤ 8 * l3 + 4 * e0 + 2 * e1 + e2) (hl3 : l3 ≤ l)
    (he3 : b3 ≤ 1 / 12 → e3 ≤ 11 / 20 * b3 ^ 2) :
    8 * e0 + 4 * e1 + 2 * e2 + e3 ≤ 68 * l ^ 2 ∧ e3 ≤ 37 * l ^ 2 := by
  have s0 : 0 ≤ l := h0.trans h0'
  have ss : l ^ 2 ≤ l / 100 := by nlinarith
  have E0 : e0 ≤ 11 / 20 * l ^ 2 := by
    have := he0 (by linarith)
    have q := pow_le_pow_left₀ h0 h0' 2
    linarith
  have B1 : b1 ≤ 2011 / 1000 * l := by linarith
  have E1 : e1 ≤ 223 / 100 * l ^ 2 := by
    have := he1 (by linarith)
    have q := pow_le_pow_left₀ hb1 B1 2
    nlinarith [q, sq_nonneg l]
  have B2 : b2 ≤ 404 / 100 * l := by linarith
  have E2 : e2 ≤ 898 / 100 * l ^ 2 := by
    have := he2 (by linarith)
    have q := pow_le_pow_left₀ hb2 B2 2
    nlinarith [q, sq_nonneg l]
  have B3 : b3 ≤ 816 / 100 * l := by linarith
  have E3 : e3 ≤ 367 / 10 * l ^ 2 := by
    have := he3 (by linarith)
    have q := pow_le_pow_left₀ hb3 B3 2
    nlinarith [q, sq_nonneg l]
  constructor
  · nlinarith [sq_nonneg l]
  · nlinarith [sq_nonneg l]

/-- Arithmetic of Corollary 4.2 of the note (row 2431): four time doublings of the neutral
excess `a` and of the non-neutral-to-neutral ratio `s`, each obeying `a' ≤ a²` and
`s' ≤ (s (1 + a))²`. From `a ≤ 1/2`, `s ≤ 1/3` the full excited trace `(1 + a)(1 + s) − 1`
after four doublings is at most `1/200`. Only real arithmetic; the spectral input (sector
traces with multiplicities) is in the note. -/
theorem sector_chain_arith {a0 a1 a2 a3 a4 s0 s1 s2 s3 s4 : ℝ}
    (ha0 : 0 ≤ a0) (ha0' : a0 ≤ 1 / 2) (hs0 : 0 ≤ s0) (hs0' : s0 ≤ 1 / 3)
    (ha1 : 0 ≤ a1) (ha1' : a1 ≤ a0 ^ 2) (hs1 : 0 ≤ s1) (hs1' : s1 ≤ (s0 * (1 + a0)) ^ 2)
    (ha2 : 0 ≤ a2) (ha2' : a2 ≤ a1 ^ 2) (hs2 : 0 ≤ s2) (hs2' : s2 ≤ (s1 * (1 + a1)) ^ 2)
    (ha3 : 0 ≤ a3) (ha3' : a3 ≤ a2 ^ 2) (hs3 : 0 ≤ s3) (hs3' : s3 ≤ (s2 * (1 + a2)) ^ 2)
    (ha4' : a4 ≤ a3 ^ 2) (hs4 : 0 ≤ s4) (hs4' : s4 ≤ (s3 * (1 + a3)) ^ 2) :
    (1 + a4) * (1 + s4) ≤ 201 / 200 := by
  have A1 : a1 ≤ 1 / 4 := by
    have := pow_le_pow_left₀ ha0 ha0' 2
    norm_num at this
    linarith
  have S1 : s1 ≤ 1 / 4 := by
    have h : s0 * (1 + a0) ≤ 1 / 3 * (3 / 2) :=
      mul_le_mul hs0' (by linarith) (by linarith) (by norm_num)
    have h0 : 0 ≤ s0 * (1 + a0) := mul_nonneg hs0 (by linarith)
    have := pow_le_pow_left₀ h0 h 2
    norm_num at this
    linarith
  have A2 : a2 ≤ 1 / 16 := by
    have := pow_le_pow_left₀ ha1 A1 2
    norm_num at this
    linarith
  have S2 : s2 ≤ 25 / 256 := by
    have h : s1 * (1 + a1) ≤ 1 / 4 * (5 / 4) :=
      mul_le_mul S1 (by linarith) (by linarith) (by norm_num)
    have h0 : 0 ≤ s1 * (1 + a1) := mul_nonneg hs1 (by linarith)
    have := pow_le_pow_left₀ h0 h 2
    norm_num at this
    linarith
  have A3 : a3 ≤ 1 / 256 := by
    have := pow_le_pow_left₀ ha2 A2 2
    norm_num at this
    linarith
  have S3 : s3 ≤ 11 / 1000 := by
    have h : s2 * (1 + a2) ≤ 25 / 256 * (17 / 16) :=
      mul_le_mul S2 (by linarith) (by linarith) (by norm_num)
    have h0 : 0 ≤ s2 * (1 + a2) := mul_nonneg hs2 (by linarith)
    have := pow_le_pow_left₀ h0 h 2
    norm_num at this
    linarith
  have A4 : a4 ≤ 1 / 65536 := by
    have := pow_le_pow_left₀ ha3 A3 2
    norm_num at this
    linarith
  have S4 : s4 ≤ 1 / 8000 := by
    have h : s3 * (1 + a3) ≤ 11 / 1000 * (257 / 256) :=
      mul_le_mul S3 (by linarith) (by linarith) (by norm_num)
    have h0 : 0 ≤ s3 * (1 + a3) := mul_nonneg hs3 (by linarith)
    have := pow_le_pow_left₀ h0 h 2
    norm_num at this
    linarith
  have hfin : (1 + a4) * (1 + s4) ≤ (1 + 1 / 65536) * (1 + 1 / 8000) :=
    mul_le_mul (by linarith) (by linarith) (by linarith) (by norm_num)
  have e : ((1 : ℝ) + 1 / 65536) * (1 + 1 / 8000) ≤ 201 / 200 := by norm_num
  exact hfin.trans e

namespace FourAxis

variable {G : ℕ → ℕ → ℕ → ℕ → ℝ}

/-- Theorem OF. If the four last folds at `p = (a, x, y, z)` are at most `l ≤ 1/100`, then
`A(2p) ≤ 68 l²`, and the last fold of `2p` along the last axis is at most `37 l²`. -/
theorem contract_lastFold (H : FourAxis G) {a x y z : ℕ} (ha : 3 ≤ a) (hx : 3 ≤ x)
    (hy : 3 ≤ y) (hz : 3 ≤ z) {l : ℝ} (hl : l ≤ 1 / 100)
    (h0 : 2 * G a (2 * x) (2 * y) (2 * z) - G (2 * a) (2 * x) (2 * y) (2 * z) ≤ l)
    (h1 : 2 * G (2 * a) x (2 * y) (2 * z) - G (2 * a) (2 * x) (2 * y) (2 * z) ≤ l)
    (h2 : 2 * G (2 * a) (2 * x) y (2 * z) - G (2 * a) (2 * x) (2 * y) (2 * z) ≤ l)
    (h3 : 2 * G (2 * a) (2 * x) (2 * y) z - G (2 * a) (2 * x) (2 * y) (2 * z) ≤ l) :
    16 * G (2 * a) (2 * x) (2 * y) (2 * z) -
          G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * (2 * z)) ≤ 68 * l ^ 2 ∧
      2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z) -
          G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * (2 * z)) ≤ 37 * l ^ 2 := by
  have ha2 : 3 ≤ 2 * a := by omega
  have hx2 : 3 ≤ 2 * x := by omega
  have hy2 : 3 ≤ 2 * y := by omega
  have hz2 : 3 ≤ 2 * z := by omega
  have ha4 : 3 ≤ 2 * (2 * a) := by omega
  have hx4 : 3 ≤ 2 * (2 * x) := by omega
  have hy4 : 3 ≤ 2 * (2 * y) := by omega
  have key := lastFold_arith (l := l)
    (l0 := 2 * G a (2 * x) (2 * y) (2 * z) - G (2 * a) (2 * x) (2 * y) (2 * z))
    (l1 := 2 * G (2 * a) x (2 * y) (2 * z) - G (2 * a) (2 * x) (2 * y) (2 * z))
    (l2 := 2 * G (2 * a) (2 * x) y (2 * z) - G (2 * a) (2 * x) (2 * y) (2 * z))
    (l3 := 2 * G (2 * a) (2 * x) (2 * y) z - G (2 * a) (2 * x) (2 * y) (2 * z))
    (e0 := 2 * G (2 * a) (2 * x) (2 * y) (2 * z) - G (2 * (2 * a)) (2 * x) (2 * y) (2 * z))
    (e1 := 2 * G (2 * (2 * a)) (2 * x) (2 * y) (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z))
    (e2 := 2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z))
    (e3 := 2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * (2 * z)))
    (b1 := 2 * G (2 * (2 * a)) x (2 * y) (2 * z) - G (2 * (2 * a)) (2 * x) (2 * y) (2 * z))
    (b2 := 2 * G (2 * (2 * a)) (2 * (2 * x)) y (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z))
    (b3 := 2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) z -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z))
    hl
    (H.n0 a (2 * x) (2 * y) (2 * z) ha hx2 hy2 hz2) h0
    (H.c0 a (2 * x) (2 * y) (2 * z) ha hx2 hy2 hz2)
    (H.n1 (2 * (2 * a)) x (2 * y) (2 * z) ha4 hx hy2 hz2)
    (by linarith [H.n0 (2 * a) x (2 * y) (2 * z) ha2 hx hy2 hz2]) h1
    (H.c1 (2 * (2 * a)) x (2 * y) (2 * z) ha4 hx hy2 hz2)
    (H.n2 (2 * (2 * a)) (2 * (2 * x)) y (2 * z) ha4 hx4 hy hz2)
    (by linarith [H.n0 (2 * a) (2 * x) y (2 * z) ha2 hx2 hy hz2,
      H.n1 (2 * (2 * a)) (2 * x) y (2 * z) ha4 hx2 hy hz2]) h2
    (H.c2 (2 * (2 * a)) (2 * (2 * x)) y (2 * z) ha4 hx4 hy hz2)
    (H.n3 (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) z ha4 hx4 hy4 hz)
    (by linarith [H.n0 (2 * a) (2 * x) (2 * y) z ha2 hx2 hy2 hz,
      H.n1 (2 * (2 * a)) (2 * x) (2 * y) z ha4 hx2 hy2 hz,
      H.n2 (2 * (2 * a)) (2 * (2 * x)) (2 * y) z ha4 hx4 hy2 hz]) h3
    (H.c3 (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) z ha4 hx4 hy4 hz)
  refine ⟨?_, key.2⟩
  have e : 16 * G (2 * a) (2 * x) (2 * y) (2 * z) -
      G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * (2 * z)) =
      8 * (2 * G (2 * a) (2 * x) (2 * y) (2 * z) - G (2 * (2 * a)) (2 * x) (2 * y) (2 * z)) +
      4 * (2 * G (2 * (2 * a)) (2 * x) (2 * y) (2 * z) -
        G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z)) +
      2 * (2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * y) (2 * z) -
        G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z)) +
      (2 * G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * z) -
        G (2 * (2 * a)) (2 * (2 * x)) (2 * (2 * y)) (2 * (2 * z))) := by ring
  rw [e]
  exact key.1

/-- The last fold along the last axis is at most the full defect. -/
theorem lastFold_le (H : FourAxis G) {a x y z : ℕ} (ha : 3 ≤ a) (hx : 3 ≤ x) (hy : 3 ≤ y)
    (hz : 3 ≤ z) :
    2 * G (2 * a) (2 * x) (2 * y) z - G (2 * a) (2 * x) (2 * y) (2 * z) ≤
      16 * G a x y z - G (2 * a) (2 * x) (2 * y) (2 * z) := by
  have ha2 : 3 ≤ 2 * a := by omega
  have hx2 : 3 ≤ 2 * x := by omega
  linarith [H.n0 a x y z ha hx hy hz, H.n1 (2 * a) x y z ha2 hx hy hz,
    H.n2 (2 * a) (2 * x) y z ha2 hx2 hy hz]

end FourAxis

namespace TorusData

variable (T : TorusData)

/-- The one fold on cubes: time `n`, spatial cube of side `2n`, against the cube `(2n)⁴`.
`fold n = 2 log W(n; (2n)³) − log W((2n)⁴)`, minus the log of the purity of the thermal
state of the spatial cube `(2n)³` at time `n`. -/
def fold (n : ℕ) : ℝ :=
  2 * T.G n (2 * n) (2 * n) (2 * n) - T.G (2 * n) (2 * n) (2 * n) (2 * n)

theorem fold_nonneg {n : ℕ} (hn : 3 ≤ n) : 0 ≤ T.fold n :=
  T.fourAxis.n0 n (2 * n) (2 * n) (2 * n) hn (by omega) (by omega) (by omega)

/-- The fold is one of the four terms of the defect: `fold n ≤ phi n`. -/
theorem fold_le_phi {n : ℕ} (hn : 3 ≤ n) : T.fold n ≤ T.phi n := by
  have h := T.fourAxis.lastFold_le hn hn hn hn
  have hn2 : 3 ≤ 2 * n := by omega
  rw [T.G_swap_z hn2 hn2 hn2 hn] at h
  rw [T.phi_eq_G]
  exact h

/-- Theorem OF on cubes: `fold n ≤ l ≤ 1/100` gives `phi (2n) ≤ 68 l²` and
`fold (2n) ≤ 37 l²`. -/
theorem phi_double_of_fold {n : ℕ} (hn : 3 ≤ n) {l : ℝ} (hl : l ≤ 1 / 100)
    (h : T.fold n ≤ l) : T.phi (2 * n) ≤ 68 * l ^ 2 ∧ T.fold (2 * n) ≤ 37 * l ^ 2 := by
  have hn2 : 3 ≤ 2 * n := by omega
  have hn4 : 3 ≤ 2 * (2 * n) := by omega
  have h1 : 2 * T.G (2 * n) n (2 * n) (2 * n) - T.G (2 * n) (2 * n) (2 * n) (2 * n) ≤ l := by
    rw [T.G_swap_x hn2 hn hn2 hn2]
    exact h
  have h2 : 2 * T.G (2 * n) (2 * n) n (2 * n) - T.G (2 * n) (2 * n) (2 * n) (2 * n) ≤ l := by
    rw [T.G_swap_y hn2 hn2 hn hn2]
    exact h
  have h3 : 2 * T.G (2 * n) (2 * n) (2 * n) n - T.G (2 * n) (2 * n) (2 * n) (2 * n) ≤ l := by
    rw [T.G_swap_z hn2 hn2 hn2 hn]
    exact h
  have key := T.fourAxis.contract_lastFold hn hn hn hn hl h h1 h2 h3
  refine ⟨?_, ?_⟩
  · rw [T.phi_eq_G]
    exact key.1
  · have k2 := key.2
    rw [T.G_swap_z hn4 hn4 hn4 hn2] at k2
    exact k2

/-- The fold alone iterates: from `fold D ≤ 1/100`, at every doubling `k ≥ 0`
`fold (2^k D) ≤ (37/100)^(2^k) / 37`. -/
theorem fold_iter {D : ℕ} (hD : 3 ≤ D) (h : T.fold D ≤ 1 / 100) (k : ℕ) :
    T.fold (2 ^ k * D) ≤ (37 / 100 : ℝ) ^ (2 ^ k) / 37 := by
  induction k with
  | zero =>
    rw [pow_zero, one_mul, pow_one]
    linarith
  | succ k ih =>
    have hn : 3 ≤ 2 ^ k * D := hD.trans (Nat.le_mul_of_pos_left D (by positivity))
    have hp : (37 / 100 : ℝ) ^ (2 ^ k) ≤ 37 / 100 := by
      have := pow_le_pow_of_le_one (by norm_num : (0 : ℝ) ≤ 37 / 100) (by norm_num)
        (Nat.one_le_two_pow : 1 ≤ 2 ^ k)
      rwa [pow_one] at this
    have hstep := (T.phi_double_of_fold hn (l := (37 / 100 : ℝ) ^ (2 ^ k) / 37)
      (by linarith) ih).2
    have e : 2 ^ (k + 1) * D = 2 * (2 ^ k * D) := by ring
    have e2 : (37 / 100 : ℝ) ^ (2 ^ (k + 1)) = ((37 / 100 : ℝ) ^ (2 ^ k)) ^ 2 := by
      rw [← pow_mul, pow_succ]
    rw [e, e2]
    have e3 : 37 * ((37 / 100 : ℝ) ^ (2 ^ k) / 37) ^ 2 =
        ((37 / 100 : ℝ) ^ (2 ^ k)) ^ 2 / 37 := by ring
    linarith

/-- The one-fold entrance: `fold D ≤ 1/100` gives the cubic entrance `phi (2D) ≤ 1/100`. -/
theorem phi_of_fold {D : ℕ} (hD : 3 ≤ D) (h : T.fold D ≤ 1 / 100) :
    T.phi (2 * D) ≤ 1 / 100 := by
  have := (T.phi_double_of_fold hD (l := 1 / 100) le_rfl h).1
  norm_num at this
  linarith

/-- The fold is at most twice the log of one plus the excited trace `seed` of Theorem S
(`TheoremS.lean`: `seed n` is the thermal sum of the cube `(2n)³` at time `n`). -/
theorem fold_le_two_log_seed (n : ℕ) : T.fold n ≤ 2 * Real.log (1 + T.seed n) := by
  have h := (T.spectrum (cube (2 * n))).drop_eq n
  have h0 := (T.spectrum (cube (2 * n))).thermal_nonneg (2 * n)
  have hlog : 0 ≤ Real.log (1 + (T.spectrum (cube (2 * n))).thermal (2 * n)) :=
    Real.log_nonneg (by linarith)
  have e : T.fold n = (T.spectrum (cube (2 * n))).drop n := rfl
  rw [e, h]
  unfold seed
  linarith

/-- The one-cube entrance in the variable of Theorem S: an excited trace at most `1/200`
on the cube `(2D)³` at time `D` gives the cubic entrance `phi (2D) ≤ 1/100`.
Theorem S itself reads `seed < 1/5041`. -/
theorem phi_of_seed {D : ℕ} (hD : 3 ≤ D) (h : T.seed D ≤ 1 / 200) :
    T.phi (2 * D) ≤ 1 / 100 := by
  have hs : 0 ≤ T.seed D := (T.spectrum _).thermal_nonneg _
  have hl : Real.log (1 + T.seed D) ≤ T.seed D := by
    have := Real.log_le_sub_one_of_pos (by linarith : (0 : ℝ) < 1 + T.seed D)
    linarith
  exact T.phi_of_fold hD (by linarith [T.fold_le_two_log_seed D])

end TorusData
end GapChain

#print axioms GapChain.lastFold_arith
#print axioms GapChain.sector_chain_arith
#print axioms GapChain.FourAxis.contract_lastFold
#print axioms GapChain.FourAxis.lastFold_le
#print axioms GapChain.TorusData.fold_nonneg
#print axioms GapChain.TorusData.fold_le_phi
#print axioms GapChain.TorusData.phi_double_of_fold
#print axioms GapChain.TorusData.fold_iter
#print axioms GapChain.TorusData.phi_of_fold
#print axioms GapChain.TorusData.fold_le_two_log_seed
#print axioms GapChain.TorusData.phi_of_seed

/-
Check2501.lean: exact checks written by the row 2501 checker for the check of
row 2500 (library/plan-A-astra63.md). Written before reading Row2500.lean.
Lean 4.36.0, core only (Init). No native_decide, no sorry.
Ring identities: over an arbitrary Lean.Grind.CommRing (so they hold in the reals).
Inequalities among real quantities: over Rat (a dense ordered field). Every
inequality statement below is a linear implication with rational coefficients in
the displayed atoms; such an implication valid over Rat is valid over the reals
(a rational linear system with a real solution has a rational solution).
-/
namespace Check2501

/-! ## 1. Identity (1), INPUT:63-74 -/

/-- Polynomial form. `kx = κ(x)`, `guv = g(u; v)` (time u, third spatial side v).
LHS(1) - RHS(1) is the signed sum of the three pair-relation defects. -/
theorem crossing_poly {α : Type} [Lean.Grind.CommRing α]
    (x y z kx ky kz gxy gyx gxz gzx gyz gzy : α) :
    ((z - y) * kx - (z - x) * ky + (y - x) * kz)
      - ((gxz - gyz) + (gyx - gzx) - (gxy - gzy))
    = (z * kx - x * kz - (gxz - gzx)) - (y * kx - x * ky - (gxy - gyx))
      - (z * ky - y * kz - (gyz - gzy)) := by grind

/-- Pair relations `b κ(a) + g(b;a) = a κ(b) + g(a;b)` imply identity (1). -/
theorem crossing_from_pairs {α : Type} [Lean.Grind.CommRing α]
    (x y z kx ky kz gxy gyx gxz gzx gyz gzy : α)
    (hxy : y * kx + gyx = x * ky + gxy)
    (hxz : z * kx + gzx = x * kz + gxz)
    (hyz : z * ky + gzy = y * kz + gyz) :
    (z - y) * kx - (z - x) * ky + (y - x) * kz
      = (gxz - gyz) + (gyx - gzx) - (gxy - gzy) := by grind

/-- Coefficients at x = R, y = 2R, z = 8R (INPUT:83). -/
theorem crossing_coeffs {α : Type} [Lean.Grind.CommRing α] (R : α) :
    (8 * R - 2 * R = 6 * R) ∧ (8 * R - R = 7 * R) ∧ (2 * R - R = R) := by
  refine ⟨?_, ?_, ?_⟩ <;> grind

/-! ## 2. Two-drop lower bound, INPUT:74 and INPUT:83 -/

/-- With `2 κ(2R) ≤ κ(R)` (from `a κ(a)` nonincreasing) and `κ(8R) ≥ 0`:
`6Rκ(R) - 7Rκ(2R) + Rκ(8R) ≥ (5/2) R κ(R)`. -/
theorem twoDrop_lower (R k1 k2 k8 : Rat) (hR : 0 ≤ R) (h2 : 2 * k2 ≤ k1)
    (h8 : 0 ≤ k8) :
    5 * (R * k1) ≤ 2 * (6 * R * k1 - 7 * R * k2 + R * k8) := by
  have h : 0 ≤ R * (7 * (k1 - 2 * k2) + 2 * k8) := Rat.mul_nonneg hR (by grind)
  grind

/-- The case y = 2x, z = 4x (INPUT:74): `2xκ(x) - 3xκ(2x) + xκ(4x) ≥ xκ(x)/2`. -/
theorem twoDrop_lower_4 (x k1 k2 k4 : Rat) (hx : 0 ≤ x) (h2 : 2 * k2 ≤ k1)
    (h4 : 0 ≤ k4) :
    x * k1 ≤ 2 * ((4 * x - 2 * x) * k1 - (4 * x - x) * k2 + (2 * x - x) * k4) := by
  have h : 0 ≤ x * (3 * (k1 - 2 * k2) + 2 * k4) := Rat.mul_nonneg hx (by grind)
  grind

/-! ## 3. Opening chain, INPUT:90 -/

/-- One step: `u ↦ u [p_{j+1}(u,c) - p_j(c)]` nonincreasing gives
`2 (a - p) ≤ b - p` (b = density after shortening the side to R, a = current
density, p = density after opening); with `b ≤ b0` the drop is at most `b0 - a`. -/
theorem opening_step (a p b b0 : Rat) (hmono : 2 * (a - p) ≤ b - p)
    (hb : b ≤ b0) : a - p ≤ b0 - a := by grind

/-- Three steps ending at zero density give `a0 ≤ 7 (b0 - a0)`. -/
theorem opening_chain (a0 a1 a2 b0 : Rat)
    (h1 : a0 - a1 ≤ b0 - a0) (h2 : a1 - a2 ≤ b0 - a1) (h3 : a2 - 0 ≤ b0 - a2) :
    a0 ≤ 7 * (b0 - a0) := by grind

/-! ## 4. Constants in (2), INPUT:90-95 -/

/-- `(4R)^4 = 256 R^4`. -/
theorem four_pow (R : Rat) :
    (4 * R) * (4 * R) * (4 * R) * (4 * R) = 256 * (R * R * R * R) := by grind

/-- X = R^4 p3(4R,4R,4R), Y = R^4 a0, Z = R^4 (b0 - a0), K = R κ(R;2R,4R),
H = H^late_R + H^early_2R. Then W(4R) = 256 X ≤ 224 K ≤ (448/5) H. -/
theorem shape_chain (X Y Z K H : Rat)
    (hXY : X ≤ Y) (hY : Y ≤ 7 * Z) (hZ : 8 * Z ≤ K) (hK : 5 * K ≤ 2 * H) :
    256 * X ≤ 224 * K ∧ 256 * X ≤ (448 / 5) * H := by
  constructor <;> grind

theorem const_224 : (256 : Rat) * 7 / 8 = 224 ∧ (224 : Rat) * (2 / 5) = 448 / 5 := by
  constructor <;> grind

/-! ## 5. 3P/2 ≤ C ≤ 2P, INPUT:55-59 -/

theorem C_bounds (P P2 : Rat) (h0 : 0 ≤ P2) (h4 : P2 ≤ 4 * P) :
    3 * P / 2 ≤ 2 * P - P2 / 8 ∧ 2 * P - P2 / 8 ≤ 2 * P := by
  constructor <;> grind

/-- `P(2t) ≤ 4 P(t)` from `(2t)^2 p1(2t) ≤ t^2 p1(t)`, `P(s) = s^4 p1(s)`. -/
theorem doubling (t q p : Rat) (ht : 0 ≤ t) (h : (2 * t) * (2 * t) * q ≤ t * t * p) :
    (2 * t) * (2 * t) * (2 * t) * (2 * t) * q ≤ 4 * (t * t * t * t * p) := by
  have h4 : 0 ≤ 4 * (t * t) := by
    have := Rat.mul_nonneg ht ht
    grind
  have := Rat.mul_le_mul_of_nonneg_left h h4
  grind

/-- `W(2t) ≤ 16 W(t)` from `p3(2t,2t,2t) ≤ p3(t,t,t)` (INPUT:153). -/
theorem W_doubling (t p2 p1 : Rat) (ht : 0 ≤ t) (hp : p2 ≤ p1) :
    (2 * t) * (2 * t) * (2 * t) * (2 * t) * p2 ≤ 16 * (t * t * t * t * p1) := by
  have htt : 0 ≤ t * t := Rat.mul_nonneg ht ht
  have h4 : 0 ≤ 16 * (t * t * (t * t)) := by
    have := Rat.mul_nonneg htt htt
    grind
  have := Rat.mul_le_mul_of_nonneg_left hp h4
  grind

/-! ## 6. Reference independence, INPUT:641 -/

/-- `u ≤ t ≤ 2u` and `t^2 p(t) ≤ u^2 p(u)` give `P(t) ≤ 4 P(u)`. -/
theorem refIndep_up (t u pt pu : Rat) (hu : 0 ≤ u) (hut : u ≤ t) (ht2 : t ≤ 2 * u)
    (hmono : t * t * pt ≤ u * u * pu) (hpu : 0 ≤ pu) :
    t * t * t * t * pt ≤ 4 * (u * u * u * u * pu) := by
  have ht : 0 ≤ t := by grind
  have htt : 0 ≤ t * t := Rat.mul_nonneg ht ht
  have h1 := Rat.mul_le_mul_of_nonneg_left hmono htt
  have h2u : 0 ≤ 2 * u := by grind
  have s1 := Rat.mul_le_mul_of_nonneg_left ht2 ht
  have s2 := Rat.mul_le_mul_of_nonneg_left ht2 h2u
  have hupu : 0 ≤ u * u * pu := Rat.mul_nonneg (Rat.mul_nonneg hu hu) hpu
  have hsq : t * t ≤ 4 * (u * u) := by grind
  have h2 := Rat.mul_le_mul_of_nonneg_left hsq hupu
  grind

/-- `u ≤ t ≤ 2u` and `(2u)^2 p(2u) ≤ t^2 p(t)` give `P(2u) ≤ 4 P(t)`. -/
theorem refIndep_down (t u q pt : Rat) (hu : 0 ≤ u) (hut : u ≤ t)
    (hmono : (2 * u) * (2 * u) * q ≤ t * t * pt) (hpt : 0 ≤ pt) :
    (2 * u) * (2 * u) * (2 * u) * (2 * u) * q ≤ 4 * (t * t * t * t * pt) := by
  have h2u : 0 ≤ 2 * u := by grind
  have h4 : 0 ≤ (2 * u) * (2 * u) := Rat.mul_nonneg h2u h2u
  have h1 := Rat.mul_le_mul_of_nonneg_left hmono h4
  have ht : 0 ≤ t := by grind
  have s1 := Rat.mul_le_mul_of_nonneg_left hut hu
  have s2 := Rat.mul_le_mul_of_nonneg_left hut ht
  have hsq : (2 * u) * (2 * u) ≤ 4 * (t * t) := by grind
  have htpt : 0 ≤ t * t * pt := Rat.mul_nonneg (Rat.mul_nonneg ht ht) hpt
  have h2 := Rat.mul_le_mul_of_nonneg_left hsq htpt
  grind

/-! ## 7. Downward variation, INPUT:153-161 (V_j) and INPUT:765 (a_j) -/

def pos (x : Rat) : Rat := if 0 ≤ x then x else 0

def lin (c : Rat) : Nat → Rat
  | 0 => 0
  | n + 1 => lin c n + c

def downVar (b : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n + 1 => downVar b n + pos (b n - b (n + 1))

/-- Rises at most `c` give total decrease at most `b 0 - b n + n c`. -/
theorem downVar_le (b : Nat → Rat) (c : Rat) (hc : 0 ≤ c)
    (hrise : ∀ i, b (i + 1) - b i ≤ c) :
    ∀ n, downVar b n ≤ b 0 - b n + lin c n
  | 0 => by simp only [downVar, lin]; grind
  | n + 1 => by
      have ih := downVar_le b c hc hrise n
      have hr := hrise n
      simp only [downVar, lin, pos]
      split <;> grind

/-- With nonnegative heights: total decrease at most initial height plus n c. -/
theorem downVar_le_nonneg (b : Nat → Rat) (c : Rat) (hc : 0 ≤ c)
    (hrise : ∀ i, b (i + 1) - b i ≤ c) (hb : ∀ i, 0 ≤ b i) (n : Nat) :
    downVar b n ≤ b 0 + lin c n := by
  have h := downVar_le b c hc hrise n
  have h0 := hb n
  grind

/-! ## 8. Prefix counts, INPUT:203-208 (13), INPUT:635-639 (32), INPUT:857-860 (44) -/

/-- Rational-valued count of `j < n` with `p j`. -/
def cnt (p : Nat → Bool) : Nat → Rat
  | 0 => 0
  | n + 1 => cnt p n + (if p n then 1 else 0)

def sumR (f : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n + 1 => sumR f n + f n

theorem cnt_nonneg (p : Nat → Bool) : ∀ n, 0 ≤ cnt p n
  | 0 => by simp [cnt]
  | n + 1 => by
      have ih := cnt_nonneg p n
      simp only [cnt]
      split <;> grind

theorem cnt_le_succ (p : Nat → Bool) (n : Nat) : cnt p n ≤ cnt p (n + 1) := by
  simp only [cnt]
  split <;> grind

theorem cnt_succ_le (p : Nat → Bool) (n : Nat) : cnt p (n + 1) ≤ cnt p n + 1 := by
  simp only [cnt]
  split <;> grind

theorem cnt_mono (p q : Nat → Bool) (h : ∀ j, p j = true → q j = true) :
    ∀ n, cnt p n ≤ cnt q n
  | 0 => by simp [cnt]
  | n + 1 => by
      have ih := cnt_mono p q h n
      have hj := h n
      simp only [cnt]
      split <;> split <;> grind

theorem cnt_union3 (p a b c : Nat → Bool)
    (h : ∀ j, p j = true → a j = true ∨ b j = true ∨ c j = true) :
    ∀ n, cnt p n ≤ cnt a n + cnt b n + cnt c n
  | 0 => by simp only [cnt]; grind
  | n + 1 => by
      have ih := cnt_union3 p a b c h n
      have hj := h n
      simp only [cnt]
      split <;> split <;> split <;> split <;> grind

/-- Exact shift identity. -/
theorem cnt_shift_eq (a : Nat → Bool) :
    ∀ n, cnt (fun j => a (j + 1)) n + (if a 0 then 1 else 0) = cnt a (n + 1)
  | 0 => by simp [cnt]
  | n + 1 => by
      have ih := cnt_shift_eq a n
      simp only [cnt] at ih ⊢
      grind

/-- The shifted event costs at most one endpoint (INPUT:208). -/
theorem cnt_shift1 (a : Nat → Bool) (n : Nat) :
    cnt (fun j => a (j + 1)) n ≤ cnt a n + 1 := by
  have h1 := cnt_shift_eq a n
  have h2 := cnt_succ_le a n
  split at h1 <;> grind

/-- A shift of two indices costs at most two endpoints (INPUT:639). -/
theorem cnt_shift2 (y x : Nat → Bool) (h : ∀ j, y (j + 2) = true → x j = true)
    (n : Nat) : cnt y n ≤ cnt x n + 2 := by
  have e1 := cnt_shift_eq y (n + 1)
  have e2 := cnt_shift_eq (fun j => y (j + 1)) n
  have m1 := cnt_le_succ y n
  have m2 := cnt_le_succ y (n + 1)
  have hm := cnt_mono (fun j => y (j + 1 + 1)) x (fun j hj => h j hj) n
  split at e1 <;> split at e2 <;> grind

/-- Markov on a prefix: `M · #{j<n : x_j > M} ≤ Σ_{j<n} x_j` for `x ≥ 0`. -/
theorem markov (x : Nat → Rat) (M : Rat) (hM : 0 ≤ M) (hx : ∀ j, 0 ≤ x j) :
    ∀ n, M * cnt (fun j => decide (M < x j)) n ≤ sumR x n
  | 0 => by simp [cnt, sumR]
  | n + 1 => by
      have ih := markov x M hM hx n
      have hn := hx n
      simp only [cnt, sumR]
      split <;> grind

/-- The pointwise step of (13): if `pos_j ≥ C_j - A1 (m_j + m_{j+1})` and `A1 ≥ 0`,
then `C_j > (2 A1 + 1) M` forces `m_j > M` or `m_{j+1} > M` or `pos_j > M`. -/
theorem step13 (A1 M Cj mj mj1 posj : Rat) (hA : 0 ≤ A1)
    (hpos : Cj - A1 * (mj + mj1) ≤ posj) (hC : (2 * A1 + 1) * M < Cj) :
    M < mj ∨ M < mj1 ∨ M < posj := by
  by_cases h1 : M < mj
  · exact Or.inl h1
  · by_cases h2 : M < mj1
    · exact Or.inr (Or.inl h2)
    · right; right
      have hle : A1 * (mj + mj1) ≤ A1 * (M + M) :=
        Rat.mul_le_mul_of_nonneg_left (by grind) hA
      grind

/-- (13) on every prefix, given the pointwise step and the averaged bound (10). -/
theorem prefix13 (C m posv : Nat → Rat) (A1 A2 M : Rat) (hA : 0 ≤ A1) (hM : 0 < M)
    (hpos : ∀ j, C j - A1 * (m j + m (j + 1)) ≤ posv j)
    (hposnn : ∀ j, 0 ≤ posv j)
    (n : Nat) (havg : sumR posv n ≤ A2 * lin 1 n) :
    M * cnt (fun j => decide ((2 * A1 + 1) * M < C j)) n
      ≤ M * (2 * cnt (fun j => decide (M < m j)) n + 1) + A2 * lin 1 n := by
  have hu := cnt_union3 (fun j => decide ((2 * A1 + 1) * M < C j))
    (fun j => decide (M < m j)) (fun j => decide (M < m (j + 1)))
    (fun j => decide (M < posv j))
    (fun j hj => by
      have hj' : (2 * A1 + 1) * M < C j := of_decide_eq_true hj
      rcases step13 A1 M (C j) (m j) (m (j + 1)) (posv j) hA (hpos j) hj' with h | h | h
      · exact Or.inl (decide_eq_true h)
      · exact Or.inr (Or.inl (decide_eq_true h))
      · exact Or.inr (Or.inr (decide_eq_true h))) n
  have hs := cnt_shift1 (fun j => decide (M < m j)) n
  have hk := markov posv M (by grind) hposnn n
  have hMnn : 0 ≤ M := by grind
  have hmul := Rat.mul_le_mul_of_nonneg_left hu hMnn
  have hmul2 := Rat.mul_le_mul_of_nonneg_left hs hMnn
  grind

/-! ## 9. Other exact constants -/

/-- (24)-(25): three index steps give u_{j+3} = 8 u_j, and `4 (1/8)^2 = 1/16`;
`16^3 = 8^4` (so `16^{3/4} = 8`); `c = α 16^{-3/4} / 2 = α/16`. -/
theorem density_consts :
    (4 : Rat) * (1 / 8) * (1 / 8) = 1 / 16 ∧ (16 : Nat) ^ 3 = 8 ^ 4 ∧
    (∀ α : Rat, α * (1 / 8) / 2 = α / 16) := by
  refine ⟨by grind, by decide, fun α => by grind⟩

/-- (25) window placement: from `e_t/16 < e ≤ e_t`: `e_t/32 ≤ 3e/4`, `5e/4 ≤ 2 e_t`,
`e_t/64 < e/4`, and `3/4 - 1/4 = 1/2`. -/
theorem window_consts (e et : Rat) (h1 : et / 16 < e) (h2 : e ≤ et) (het : 0 ≤ et) :
    et / 32 ≤ 3 * e / 4 ∧ 5 * e / 4 ≤ 2 * et ∧ et / 64 < e / 4 := by
  refine ⟨by grind, by grind, by grind⟩

/-- (32): thermal count at t/4 is 64 Λ, so the factor is 2 · 64 = 128;
(38): 4 · 8 = 32 (count normalized at t/2). -/
theorem thermal_consts (t : Rat) :
    64 * ((t / 4) * (t / 4) * (t / 4)) = t * t * t ∧
    8 * ((t / 2) * (t / 2) * (t / 2)) = t * t * t ∧
    (2 : Nat) * 64 = 128 ∧ (4 : Nat) * 8 = 32 := by
  refine ⟨by grind, by grind, by decide, by decide⟩

/-- Scalar checks (INPUT:59, INPUT:872): constant P gives C = 15P/8;
`p1 = c/t^2` gives `C = 2 c t^2 - c (2t)^2 / 8 = (3/2) c t^2`. -/
theorem scalar_checks (p c t : Rat) :
    2 * p - p / 8 = 15 * p / 8 ∧
    2 * (c * t * t) - c * (2 * t) * (2 * t) / 8 = 3 * (c * t * t) / 2 := by
  constructor <;> grind

/-- (38) density step: `1 + P ≤ 2 C` when `C ≥ 1` and `P ≤ 2C/3` (from 3P/2 ≤ C). -/
theorem onePlusP (P C : Rat) (hC : 1 ≤ C) (hP : 3 * P / 2 ≤ C) : 1 + P ≤ 2 * C := by
  grind

/-- (38) convexity step: for a convex function sampled at `t/2, t - x, t`, with
`0 ≤ x ≤ t/2`, the secant bound written linearly in the three values:
`G(t-x) - G(t) ≤ (2x/t) (G(t/2) - G(t))` follows from convexity in the form
`(t/2) G(t-x) ≤ x G(t/2) + (t/2 - x) G(t)`. -/
theorem secant38 (t x Gh Gx Gt : Rat)
    (hconv : (t / 2) * Gx ≤ x * Gh + (t / 2 - x) * Gt) :
    (t / 2) * (Gx - Gt) ≤ x * (Gh - Gt) := by
  grind

end Check2501

#print axioms Check2501.crossing_poly
#print axioms Check2501.crossing_from_pairs
#print axioms Check2501.crossing_coeffs
#print axioms Check2501.twoDrop_lower
#print axioms Check2501.twoDrop_lower_4
#print axioms Check2501.opening_step
#print axioms Check2501.opening_chain
#print axioms Check2501.four_pow
#print axioms Check2501.shape_chain
#print axioms Check2501.const_224
#print axioms Check2501.C_bounds
#print axioms Check2501.doubling
#print axioms Check2501.W_doubling
#print axioms Check2501.refIndep_up
#print axioms Check2501.refIndep_down
#print axioms Check2501.downVar_le
#print axioms Check2501.downVar_le_nonneg
#print axioms Check2501.cnt_nonneg
#print axioms Check2501.cnt_le_succ
#print axioms Check2501.cnt_succ_le
#print axioms Check2501.cnt_mono
#print axioms Check2501.cnt_union3
#print axioms Check2501.cnt_shift_eq
#print axioms Check2501.cnt_shift1
#print axioms Check2501.cnt_shift2
#print axioms Check2501.markov
#print axioms Check2501.step13
#print axioms Check2501.prefix13
#print axioms Check2501.density_consts
#print axioms Check2501.window_consts
#print axioms Check2501.thermal_consts
#print axioms Check2501.scalar_checks
#print axioms Check2501.onePlusP
#print axioms Check2501.secant38

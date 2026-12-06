/-
Row 2319: exact arithmetic used by the side choice and by the controls.
Core Lean 4.36.0 only (no Mathlib). Plain `decide` or proof terms; no native_decide, no sorry.
-/
namespace Row2319

/-- factorial, defined locally (core Lean has no `Nat.factorial`). -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Every e with 0 < e ≤ n divides n!. -/
theorem dvd_fact : ∀ (n e : Nat), 0 < e → e ≤ n → e ∣ fact n
  | 0, e, h1, h2 => absurd (Nat.lt_of_lt_of_le h1 h2) (Nat.lt_irrefl 0)
  | n + 1, e, h1, h2 => by
    by_cases h : e = n + 1
    · subst h
      exact Nat.dvd_mul_right (n + 1) (fact n)
    · have h3 : e ≤ n := Nat.le_of_lt_succ (Nat.lt_of_le_of_ne h2 h)
      exact Nat.dvd_trans (dvd_fact n e h1 h3) (Nat.dvd_mul_left (fact n) (n + 1))

/-- Side choice on the cube: if d ≡ 1 (mod J!), every divisor e > 1 of d exceeds J.
(The order of a translation character of (Z/d)^3 divides d.) -/
theorem order_gt (J d e : Nat) (hd : d % fact J = 1) (he : e ∣ d) (h1 : 1 < e) : J < e := by
  apply Nat.lt_of_not_le
  intro hle
  have hf : e ∣ fact J := dvd_fact J e (Nat.lt_trans Nat.zero_lt_one h1) hle
  have hq : e ∣ fact J * (d / fact J) := Nat.dvd_trans hf (Nat.dvd_mul_right _ _)
  have hsum : fact J * (d / fact J) + d % fact J = d := Nat.div_add_mod d (fact J)
  rw [hd] at hsum
  have h1' : e ∣ fact J * (d / fact J) + 1 := by rw [hsum]; exact he
  have hone : e ∣ 1 := (Nat.dvd_add_right hq).mp h1'
  have : e = 1 := Nat.eq_one_of_dvd_one hone
  omega

/-- Doubled shapes: a divisor e ≤ J of 2d (orders on Z_{2d}^j × Z_d^{3-j}) divides 2. -/
theorem shape_order (J d e : Nat) (hd : d % fact J = 1) (he : e ∣ 2 * d) (hle : e ≤ J) :
    e ∣ 2 := by
  have hd0 : d ≠ 0 := by
    intro h0; subst h0; simp at hd
  have he0 : 0 < e := by
    apply Nat.pos_of_ne_zero
    intro h0; subst h0
    have : 2 * d = 0 := Nat.eq_zero_of_zero_dvd he
    omega
  have hgpos : 0 < Nat.gcd e d := Nat.gcd_pos_of_pos_right e (Nat.pos_of_ne_zero hd0)
  have hge : Nat.gcd e d ≤ e := Nat.le_of_dvd he0 (Nat.gcd_dvd_left e d)
  have hg : Nat.gcd e d = 1 := by
    rcases Nat.lt_or_ge 1 (Nat.gcd e d) with hg1 | hg1
    · have hJ : J < Nat.gcd e d := order_gt J d (Nat.gcd e d) hd (Nat.gcd_dvd_right e d) hg1
      omega
    · omega
  have h2e : e ∣ 2 * e := Nat.dvd_mul_left e 2
  have hgcd : e ∣ Nat.gcd (2 * d) (2 * e) := Nat.dvd_gcd he h2e
  rw [Nat.gcd_mul_left, Nat.gcd_comm, hg] at hgcd
  simpa using hgcd

/-- Concrete instance: J = 5, J! = 120, d = 121. Every divisor e > 1 of 121 is > 5. -/
theorem instance121 : fact 5 = 120 ∧ 121 % fact 5 = 1 ∧
    ∀ e : Fin 122, (121 % e.val = 0) → e.val = 0 ∨ e.val = 1 ∨ 5 < e.val := by
  decide

/-- Label control, projected fold (1+x)^2/(1+x^2) against 4/3, denominators cleared:
at x = 1/5: 3(5+1)^2 > 4(5^2+1); at x = 1: fold 2, i.e. (1+1)^2 * 3 > 4 * (1+1). -/
theorem label_fold : 3 * (5 + 1) ^ 2 > 4 * (5 ^ 2 + 1) ∧ (1 + 1) ^ 2 * 3 > 4 * (1 + 1) ∧
    (1 + 1) ^ 2 = 2 * (1 + 1) := by
  decide

/-- Fold version to excess: s(md) ≤ 1/3 gives s(2md) ≤ 1/9 ≤ 1/8 (8 ≤ 9 and 3^2 = 9);
excess budget 1 + 1/8 + 1/16 = 19/16 and (19/16)^2 = 361/256 (cleared by 16 and 256). -/
theorem fold_constants : 8 ≤ 9 ∧ 3 ^ 2 = 9 ∧ 16 + 2 + 1 = 19 ∧ 19 ^ 2 = 361 ∧ 16 ^ 2 = 256 := by
  decide

/-- Sum of squares used in delta, checked for J ≤ 30: 6 * Σ_{j=1}^J j^2 = J(J+1)(2J+1). -/
def sq : Nat → Nat
  | 0 => 0
  | n + 1 => (n + 1) * (n + 1) + sq n

theorem sum_squares_30 : ∀ J : Fin 31, 6 * sq J.val = J.val * (J.val + 1) * (2 * J.val + 1) := by
  decide

end Row2319

#print axioms Row2319.dvd_fact
#print axioms Row2319.order_gt
#print axioms Row2319.shape_order
#print axioms Row2319.instance121
#print axioms Row2319.label_fold
#print axioms Row2319.fold_constants
#print axioms Row2319.sum_squares_30

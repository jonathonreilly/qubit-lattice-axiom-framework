/-
Algebra of Lemma C.2, Lemma C.3 and Proposition C.4 (area law from the box test), d = 4.

L a b c d stands for log Z of the box with the sides (2^a n0, 2^b n1, 2^c n2, 2^d n3),
o a b c d for the odd part o = (Z - Z^tw)/(2Z), g a b c d for the twist cost log Z - log Z^tw.

Hypotheses (proved by hand in the text):
  Good  : Lemma 1.2 (a), (c)
  Twist : Lemma 1.2 (b) with Lemma C.1 (a)-(d); exp(1/10) <= 1106/1000 is used.
  Base  : the box test, 50 eps(n) <= q <= 1/2.
Conclusion (area): o[k,m;p,p] <= 0.01 q^(2^(k+m-1)) for k, m >= 1 and max(k,m) <= p <= k+m+1.

The values lie in an arbitrary linearly ordered field K, so the statement covers the real numbers.
-/
set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
open Lean.Grind Std

variable {K : Type} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

abbrev Box (K : Type) := Nat → Nat → Nat → Nat → K

def d0 (L : Box K) (a b c d : Nat) : K := 2 * L a b c d - L (a+1) b c d
def d1 (L : Box K) (a b c d : Nat) : K := 2 * L a b c d - L a (b+1) c d
def d2 (L : Box K) (a b c d : Nat) : K := 2 * L a b c d - L a b (c+1) d
def d3 (L : Box K) (a b c d : Nat) : K := 2 * L a b c d - L a b c (d+1)

theorem sq_mono {x e : K} (h0 : 0 ≤ x) (h : x ≤ e) : x * x ≤ e * e := by
  have h1 : x * x ≤ x * e := OrderedRing.mul_le_mul_of_nonneg_left h h0
  have h2 : x * e ≤ e * e := OrderedRing.mul_le_mul_of_nonneg_right h (by grind)
  grind

theorem small_sq {e c : K} (h0 : 0 ≤ e) (h : e ≤ c) : e * e ≤ c * e :=
  OrderedRing.mul_le_mul_of_nonneg_right h h0

/-- a bound x <= c e with 0 <= x, squared -/
theorem sq_bound {x c e : K} (h0 : 0 ≤ x) (h : x ≤ c * e) : x * x ≤ (c * c) * (e * e) := by
  have := sq_mono h0 h
  grind

structure Good (L : Box K) : Prop where
  A0 : ∀ a b c d, 0 ≤ d0 L a b c d
  A1 : ∀ a b c d, 0 ≤ d1 L a b c d
  A2 : ∀ a b c d, 0 ≤ d2 L a b c d
  A3 : ∀ a b c d, 0 ≤ d3 L a b c d
  B0 : ∀ a b c d, d0 L a b c d ≤ 1/10 → d0 L (a+1) b c d ≤ 3/5 * (d0 L a b c d * d0 L a b c d)
  B1 : ∀ a b c d, d1 L a b c d ≤ 1/10 → d1 L a (b+1) c d ≤ 3/5 * (d1 L a b c d * d1 L a b c d)
  B2 : ∀ a b c d, d2 L a b c d ≤ 1/10 → d2 L a b (c+1) d ≤ 3/5 * (d2 L a b c d * d2 L a b c d)
  B3 : ∀ a b c d, d3 L a b c d ≤ 1/10 → d3 L a b c (d+1) ≤ 3/5 * (d3 L a b c d * d3 L a b c d)

structure Twist (L o g : Box K) : Prop where
  good : Good L
  o0 : ∀ a b c d, 0 ≤ o a b c d
  og : ∀ a b c d, o a b c d ≤ g a b c d
  go : ∀ a b c d, o a b c d ≤ 8/100 → g a b c d ≤ 22/10 * o a b c d
  oS0 : ∀ a b c d, d0 L a b c d ≤ 1/10 → o a b c d ≤ 54/100 * d0 L a b c d
  oS1 : ∀ a b c d, d1 L a b c d ≤ 1/10 → o a b c d ≤ 54/100 * d1 L a b c d
  oE0 : ∀ a b c d, d0 L a b c d ≤ 1/10 → o (a+1) b c d ≤ 1106/1000 * (o a b c d * o a b c d)
  oE1 : ∀ a b c d, d1 L a b c d ≤ 1/10 → o a (b+1) c d ≤ 1106/1000 * (o a b c d * o a b c d)
  g2 : ∀ a b c d, g a b (c+2) d ≤ 3 * g a b (c+1) d + d2 L a b c d
  g3 : ∀ a b c d, g a b c (d+2) ≤ 3 * g a b c (d+1) + d3 L a b c d

/-! Lemma 1.3 for the pairs that are used -/
theorem cross01 {L : Box K} (h : Good L) (a b c d : Nat) :
    d0 L a (b+1) c d ≤ 2 * d0 L a b c d + d1 L (a+1) b c d := by
  have := h.A1 a b c d
  simp only [d0, d1] at *
  grind
theorem cross02 {L : Box K} (h : Good L) (a b c d : Nat) :
    d0 L a b (c+1) d ≤ 2 * d0 L a b c d + d2 L (a+1) b c d := by
  have := h.A2 a b c d
  simp only [d0, d2] at *
  grind
theorem cross03 {L : Box K} (h : Good L) (a b c d : Nat) :
    d0 L a b c (d+1) ≤ 2 * d0 L a b c d + d3 L (a+1) b c d := by
  have := h.A3 a b c d
  simp only [d0, d3] at *
  grind
theorem cross21 {L : Box K} (h : Good L) (a b c d : Nat) :
    d2 L a (b+1) c d ≤ 2 * d2 L a b c d + d1 L a b (c+1) d := by
  have := h.A1 a b c d
  simp only [d1, d2] at *
  grind
theorem cross31 {L : Box K} (h : Good L) (a b c d : Nat) :
    d3 L a (b+1) c d ≤ 2 * d3 L a b c d + d1 L a b c (d+1) := by
  have := h.A1 a b c d
  simp only [d1, d3] at *
  grind
theorem cross32 {L : Box K} (h : Good L) (a b c d : Nat) :
    d3 L a b (c+1) d ≤ 2 * d3 L a b c d + d2 L a b c (d+1) := by
  have := h.A2 a b c d
  simp only [d2, d3] at *
  grind
theorem cross23 {L : Box K} (h : Good L) (a b c d : Nat) :
    d2 L a b c (d+1) ≤ 2 * d2 L a b c d + d3 L a b (c+1) d := by
  have := h.A3 a b c d
  simp only [d2, d3] at *
  grind
theorem cross12 {L : Box K} (h : Good L) (a b c d : Nat) :
    d1 L a b (c+1) d ≤ 2 * d1 L a b c d + d2 L a (b+1) c d := by
  have := h.A2 a b c d
  simp only [d1, d2] at *
  grind
theorem cross13 {L : Box K} (h : Good L) (a b c d : Nat) :
    d1 L a b c (d+1) ≤ 2 * d1 L a b c d + d3 L a (b+1) c d := by
  have := h.A3 a b c d
  simp only [d1, d3] at *
  grind

/-! ### Lemma C.2 with two directions (2 and 3) -/
theorem two_a {L : Box K} (h : Good L) (a b c d : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h2 : d2 L a b c (d+1) ≤ e) (h3 : d3 L a b (c+1) d ≤ e) :
    d2 L a b (c+1) (d+2) ≤ 242/100 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s3 : d3 L a b (c+1) (d+1) ≤ 3/5 * (e * e) := by
    have := h.B3 a b (c+1) d (by grind)
    have := sq_mono (h.A3 a b (c+1) d) h3
    grind
  have t2 : d2 L a b c (d+2) ≤ 2006/1000 * e := by
    have := cross23 h a b c (d+1)
    grind
  have := h.B2 a b c (d+2) (by grind)
  have := sq_bound (h.A2 a b c (d+2)) t2
  grind

theorem two_b {L : Box K} (h : Good L) (a b c d : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h2 : d2 L a b c (d+1) ≤ e) (h3 : d3 L a b (c+1) d ≤ e) :
    d3 L a b (c+2) (d+1) ≤ 242/100 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s2 : d2 L a b (c+1) (d+1) ≤ 3/5 * (e * e) := by
    have := h.B2 a b c (d+1) (by grind)
    have := sq_mono (h.A2 a b c (d+1)) h2
    grind
  have t3 : d3 L a b (c+2) d ≤ 2006/1000 * e := by
    have := cross32 h a b (c+1) d
    grind
  have := h.B3 a b (c+2) d (by grind)
  have := sq_bound (h.A3 a b (c+2) d) t3
  grind

/-! ### Lemma C.2 with three directions (1, 2 and 3) -/
theorem three_1 {L : Box K} (h : Good L) (a m : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h1 : d1 L a m (m+1) (m+1) ≤ e) (h2 : d2 L a (m+1) m (m+1) ≤ e) (h3 : d3 L a (m+1) (m+1) m ≤ e) :
    d1 L a (m+1) (m+2) (m+2) ≤ 10 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s2 : d2 L a (m+1) (m+1) (m+1) ≤ 3/5 * (e * e) := by
    have := h.B2 a (m+1) m (m+1) (by grind)
    have := sq_mono (h.A2 a (m+1) m (m+1)) h2
    grind
  have t1 : d1 L a m (m+2) (m+1) ≤ 2006/1000 * e := by
    have := cross12 h a m (m+1) (m+1)
    grind
  have t3 : d3 L a (m+1) (m+2) m ≤ 2006/1000 * e := by
    have := cross32 h a (m+1) (m+1) m
    grind
  have u3 : d3 L a (m+1) (m+2) (m+1) ≤ 242/100 * (e * e) := by
    have := h.B3 a (m+1) (m+2) m (by grind)
    have := sq_bound (h.A3 a (m+1) (m+2) m) t3
    grind
  have v1 : d1 L a m (m+2) (m+2) ≤ 404/100 * e := by
    have := cross13 h a m (m+2) (m+1)
    grind
  have := h.B1 a m (m+2) (m+2) (by grind)
  have := sq_bound (h.A1 a m (m+2) (m+2)) v1
  grind

theorem three_2 {L : Box K} (h : Good L) (a m : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h1 : d1 L a m (m+1) (m+1) ≤ e) (h2 : d2 L a (m+1) m (m+1) ≤ e) (h3 : d3 L a (m+1) (m+1) m ≤ e) :
    d2 L a (m+2) (m+1) (m+2) ≤ 10 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s1 : d1 L a (m+1) (m+1) (m+1) ≤ 3/5 * (e * e) := by
    have := h.B1 a m (m+1) (m+1) (by grind)
    have := sq_mono (h.A1 a m (m+1) (m+1)) h1
    grind
  have t2 : d2 L a (m+2) m (m+1) ≤ 2006/1000 * e := by
    have := cross21 h a (m+1) m (m+1)
    grind
  have t3 : d3 L a (m+2) (m+1) m ≤ 2006/1000 * e := by
    have := cross31 h a (m+1) (m+1) m
    grind
  have u3 : d3 L a (m+2) (m+1) (m+1) ≤ 242/100 * (e * e) := by
    have := h.B3 a (m+2) (m+1) m (by grind)
    have := sq_bound (h.A3 a (m+2) (m+1) m) t3
    grind
  have v2 : d2 L a (m+2) m (m+2) ≤ 404/100 * e := by
    have := cross23 h a (m+2) m (m+1)
    grind
  have := h.B2 a (m+2) m (m+2) (by grind)
  have := sq_bound (h.A2 a (m+2) m (m+2)) v2
  grind

theorem three_3 {L : Box K} (h : Good L) (a m : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h1 : d1 L a m (m+1) (m+1) ≤ e) (h2 : d2 L a (m+1) m (m+1) ≤ e) (h3 : d3 L a (m+1) (m+1) m ≤ e) :
    d3 L a (m+2) (m+2) (m+1) ≤ 10 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s1 : d1 L a (m+1) (m+1) (m+1) ≤ 3/5 * (e * e) := by
    have := h.B1 a m (m+1) (m+1) (by grind)
    have := sq_mono (h.A1 a m (m+1) (m+1)) h1
    grind
  have t2 : d2 L a (m+2) m (m+1) ≤ 2006/1000 * e := by
    have := cross21 h a (m+1) m (m+1)
    grind
  have t3 : d3 L a (m+2) (m+1) m ≤ 2006/1000 * e := by
    have := cross31 h a (m+1) (m+1) m
    grind
  have u2 : d2 L a (m+2) (m+1) (m+1) ≤ 242/100 * (e * e) := by
    have := h.B2 a (m+2) m (m+1) (by grind)
    have := sq_bound (h.A2 a (m+2) m (m+1)) t2
    grind
  have v3 : d3 L a (m+2) (m+2) m ≤ 404/100 * e := by
    have := cross32 h a (m+2) (m+1) m
    grind
  have := h.B3 a (m+2) (m+2) m (by grind)
  have := sq_bound (h.A3 a (m+2) (m+2) m) v3
  grind

/-! ### Theorem 1: the doubling step, all four directions, at the scale 2^p -/
def swap01 (L : Box K) : Box K := fun a b c d => L b a c d
def swap02 (L : Box K) : Box K := fun a b c d => L c b a d
def swap03 (L : Box K) : Box K := fun a b c d => L d b c a

theorem good01 {L : Box K} (g : Good L) : Good (swap01 L) :=
  ⟨fun a b c d => g.A1 b a c d, fun a b c d => g.A0 b a c d, fun a b c d => g.A2 b a c d, fun a b c d => g.A3 b a c d,
   fun a b c d => g.B1 b a c d, fun a b c d => g.B0 b a c d, fun a b c d => g.B2 b a c d, fun a b c d => g.B3 b a c d⟩
theorem good02 {L : Box K} (g : Good L) : Good (swap02 L) :=
  ⟨fun a b c d => g.A2 c b a d, fun a b c d => g.A1 c b a d, fun a b c d => g.A0 c b a d, fun a b c d => g.A3 c b a d,
   fun a b c d => g.B2 c b a d, fun a b c d => g.B1 c b a d, fun a b c d => g.B0 c b a d, fun a b c d => g.B3 c b a d⟩
theorem good03 {L : Box K} (g : Good L) : Good (swap03 L) :=
  ⟨fun a b c d => g.A3 d b c a, fun a b c d => g.A1 d b c a, fun a b c d => g.A2 d b c a, fun a b c d => g.A0 d b c a,
   fun a b c d => g.B3 d b c a, fun a b c d => g.B1 d b c a, fun a b c d => g.B2 d b c a, fun a b c d => g.B0 d b c a⟩

/-- the box test at the box 2^p n: all four brackets are at most e -/
structure Test (L : Box K) (e : K) (p : Nat) : Prop where
  t0 : d0 L p (p+1) (p+1) (p+1) ≤ e
  t1 : d1 L (p+1) p (p+1) (p+1) ≤ e
  t2 : d2 L (p+1) (p+1) p (p+1) ≤ e
  t3 : d3 L (p+1) (p+1) (p+1) p ≤ e

theorem test01 {L : Box K} {e : K} {p : Nat} (t : Test L e p) : Test (swap01 L) e p :=
  ⟨t.t1, t.t0, t.t2, t.t3⟩
theorem test02 {L : Box K} {e : K} {p : Nat} (t : Test L e p) : Test (swap02 L) e p :=
  ⟨t.t2, t.t1, t.t0, t.t3⟩
theorem test03 {L : Box K} {e : K} {p : Nat} (t : Test L e p) : Test (swap03 L) e p :=
  ⟨t.t3, t.t1, t.t2, t.t0⟩

theorem four_0 {L : Box K} (h : Good L) (p : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (t : Test L e p) :
    d0 L (p+1) (p+2) (p+2) (p+2) ≤ 50 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s1 : d1 L (p+1) (p+1) (p+1) (p+1) ≤ 3/5 * (e * e) := by
    have := h.B1 (p+1) p (p+1) (p+1) (by have := t.t1; grind)
    have := sq_mono (h.A1 (p+1) p (p+1) (p+1)) t.t1
    grind
  have t0 : d0 L p (p+2) (p+1) (p+1) ≤ 2006/1000 * e := by
    have := cross01 h p (p+1) (p+1) (p+1)
    have := t.t0
    grind
  have t2 : d2 L (p+1) (p+2) p (p+1) ≤ 2006/1000 * e := by
    have := cross21 h (p+1) (p+1) p (p+1)
    have := t.t2
    grind
  have t3 : d3 L (p+1) (p+2) (p+1) p ≤ 2006/1000 * e := by
    have := cross31 h (p+1) (p+1) (p+1) p
    have := t.t3
    grind
  have u2 : d2 L (p+1) (p+2) (p+1) (p+1) ≤ 242/100 * (e * e) := by
    have := h.B2 (p+1) (p+2) p (p+1) (by grind)
    have := sq_bound (h.A2 (p+1) (p+2) p (p+1)) t2
    grind
  have v0 : d0 L p (p+2) (p+2) (p+1) ≤ 404/100 * e := by
    have := cross02 h p (p+2) (p+1) (p+1)
    grind
  have v3 : d3 L (p+1) (p+2) (p+2) p ≤ 404/100 * e := by
    have := cross32 h (p+1) (p+2) (p+1) p
    grind
  have w3 : d3 L (p+1) (p+2) (p+2) (p+1) ≤ 98/10 * (e * e) := by
    have := h.B3 (p+1) (p+2) (p+2) p (by grind)
    have := sq_bound (h.A3 (p+1) (p+2) (p+2) p) v3
    grind
  have x0 : d0 L p (p+2) (p+2) (p+2) ≤ 82/10 * e := by
    have := cross03 h p (p+2) (p+2) (p+1)
    grind
  have := h.B0 p (p+2) (p+2) (p+2) (by grind)
  have := sq_bound (h.A0 p (p+2) (p+2) (p+2)) x0
  grind

theorem test_step {L : Box K} (h : Good L) (p : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (t : Test L e p) :
    Test L (50 * (e * e)) (p+1) :=
  ⟨four_0 h p e he0 he t,
   four_0 (L := swap01 L) (good01 h) p e he0 he (test01 t),
   four_0 (L := swap02 L) (good02 h) p e he0 he (test02 t),
   four_0 (L := swap03 L) (good03 h) p e he0 he (test03 t)⟩

/-! ### The numbers q_p = q^(2^p) and 4^r -/
def Q (q : K) : Nat → K
  | 0 => q
  | n+1 => Q q n * Q q n

def F4 : Nat → K
  | 0 => 1
  | n+1 => 4 * F4 n

theorem Q_succ (q : K) (n : Nat) : Q q (n+1) = Q q n * Q q n := rfl
theorem F4_succ (n : Nat) : (F4 (n+1) : K) = 4 * F4 n := rfl

theorem Q_nonneg {q : K} (h0 : 0 ≤ q) : ∀ n, 0 ≤ Q q n
  | 0 => h0
  | n+1 => OrderedRing.mul_nonneg (Q_nonneg h0 n) (Q_nonneg h0 n)

theorem Q_half {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) : ∀ n, Q q n ≤ 1/2
  | 0 => h1
  | n+1 => by
    have ih := Q_half h0 h1 n
    have := sq_mono (Q_nonneg h0 n) ih
    rw [Q_succ]
    grind

theorem Q_quarter {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (n : Nat) : Q q (n+1) ≤ 1/4 := by
  have := sq_mono (Q_nonneg h0 n) (Q_half h0 h1 n)
  rw [Q_succ]
  grind

theorem Q_step {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (n : Nat) : Q q (n+2) ≤ 1/4 * Q q (n+1) := by
  have := small_sq (Q_nonneg h0 (n+1)) (Q_quarter h0 h1 n)
  rw [Q_succ q (n+1)]
  exact this

theorem F4_pos : ∀ n, (1 : K) ≤ F4 n
  | 0 => by simp only [F4]; grind
  | n+1 => by have := F4_pos n; rw [F4_succ]; grind

theorem F4_mono (m : Nat) : ∀ r, (F4 m : K) ≤ F4 (m + r)
  | 0 => by simp only [Nat.add_zero]; grind
  | r+1 => by
    have := F4_mono m r
    have := F4_pos (K := K) (m+r)
    have h : (F4 (m + (r+1)) : K) = 4 * F4 (m + r) := rfl
    grind

theorem F4_le {r s : Nat} (h : r ≤ s) : (F4 r : K) ≤ F4 s := by
  have := F4_mono (K := K) r (s - r)
  have h2 : r + (s - r) = s := by omega
  rw [h2] at this
  exact this

/-- 4^n q_n <= 1 for n >= 1 -/
theorem FQ {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) : ∀ n, F4 (n+1) * Q q (n+1) ≤ 1
  | 0 => by
    have := Q_quarter h0 h1 0
    have h : (F4 1 : K) = 4 * 1 := rfl
    rw [h]
    grind
  | n+1 => by
    have ih := FQ h0 h1 n
    have a := Q_step h0 h1 n
    have b : (0:K) ≤ F4 (n+1) := by have := F4_pos (K := K) (n+1); grind
    have c := OrderedRing.mul_le_mul_of_nonneg_left a b
    have h : (F4 (n+2) : K) = 4 * F4 (n+1) := rfl
    rw [h]
    grind

/-- Theorem 1, iterated: 50 eps(2^p n) <= q_p. -/
theorem test_all {L : Box K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) :
    ∀ p, Test L (1/50 * Q q p) p
  | 0 => t
  | p+1 => by
    have ih := test_all h h0 h1 t p
    have a := Q_nonneg h0 p
    have b := Q_half h0 h1 p
    have s := test_step h p (1/50 * Q q p) (by grind) (by grind) ih
    have e : 50 * (1/50 * Q q p * (1/50 * Q q p)) = 1/50 * Q q (p+1) := by rw [Q_succ]; grind
    rw [e] at s
    exact s

/-! ### Lemma C.3 -/
/-- (a): the three numbers that make up x_m, with the side exponent a in direction 0 -/
structure X3 (L : Box K) (a m : Nat) (e : K) : Prop where
  x1 : d1 L a m (m+1) (m+1) ≤ e
  x2 : d2 L a (m+1) m (m+1) ≤ e
  x3 : d3 L a (m+1) (m+1) m ≤ e

theorem x_step {L : Box K} (h : Good L) (a m : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (x : X3 L a m e) :
    X3 L a (m+1) (10 * (e * e)) :=
  ⟨three_1 h a m e he0 he x.x1 x.x2 x.x3, three_2 h a m e he0 he x.x1 x.x2 x.x3, three_3 h a m e he0 he x.x1 x.x2 x.x3⟩

theorem X3.weaken {L : Box K} {a m : Nat} {e f : K} (x : X3 L a m e) (h : e ≤ f) : X3 L a m f :=
  ⟨by have := x.x1; grind, by have := x.x2; grind, by have := x.x3; grind⟩

/-- x_{k-1} <= 0.02 q_{k-1}, with k = j+1 -/
theorem c3a_start {L : Box K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat) :
    X3 L (j+1) j (1/50 * Q q j) := by
  have s := test_all h h0 h1 t j
  exact ⟨s.t1, s.t2, s.t3⟩

/-- x_m <= 0.004 q_m for m = k + r, k = j+1 -/
theorem c3a {L : Box K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat) :
    ∀ r, X3 L (j+1) (j+1+r) (4/1000 * Q q (j+1+r))
  | 0 => by
    have a := Q_nonneg h0 j
    have b := Q_half h0 h1 j
    have s := x_step h (j+1) j (1/50 * Q q j) (by grind) (by grind) (c3a_start h h0 h1 t j)
    have e : 10 * (1/50 * Q q j * (1/50 * Q q j)) = 4/1000 * Q q (j+1) := by rw [Q_succ]; grind
    rw [e] at s
    exact s
  | r+1 => by
    have ih := c3a h h0 h1 t j r
    have a := Q_nonneg h0 (j+1+r)
    have b := Q_half h0 h1 (j+1+r)
    have s := x_step h (j+1) (j+1+r) (4/1000 * Q q (j+1+r)) (by grind) (by grind) ih
    have c := Q_nonneg h0 (j+1+r+1)
    refine X3.weaken s ?_
    show 10 * (4/1000 * Q q (j+1+r) * (4/1000 * Q q (j+1+r))) ≤ 4/1000 * Q q (j+1+r+1)
    rw [Q_succ] at c ⊢
    grind

/-- (b): the two numbers that make up y_p, with the side exponents a, b in the plane -/
structure Y2 (L : Box K) (a b p : Nat) (e : K) : Prop where
  y2 : d2 L a b p (p+1) ≤ e
  y3 : d3 L a b (p+1) p ≤ e

theorem Y2.weaken {L : Box K} {a b p : Nat} {e f : K} (y : Y2 L a b p e) (h : e ≤ f) : Y2 L a b p f :=
  ⟨by have := y.y2; grind, by have := y.y3; grind⟩

theorem y_step {L : Box K} (h : Good L) (a b p : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (y : Y2 L a b p e) :
    Y2 L a b (p+1) (242/100 * (e * e)) :=
  ⟨two_a h a b p p e he0 he y.y2 y.y3, two_b h a b p p e he0 he y.y2 y.y3⟩

/-- y_{m-1} <= 0.02 q_{m-1}; here k = j+1 and m = i+1 with i >= j -/
theorem c3b_start {L : Box K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i : Nat)
    (hij : j ≤ i) : Y2 L (j+1) (i+1) i (1/50 * Q q i) := by
  by_cases c : i = j
  · subst c
    have s := c3a_start h h0 h1 t i
    exact ⟨s.x2, s.x3⟩
  · have hr : ∃ r, i = j + 1 + r := ⟨i - (j+1), by omega⟩
    obtain ⟨r, rfl⟩ := hr
    have s := c3a h h0 h1 t j r
    have a := Q_nonneg h0 (j+1+r)
    exact Y2.weaken ⟨s.x2, s.x3⟩ (by grind)

/-- y_p <= 0.001 q_p for p = m + r, m = i+1 -/
theorem c3b {L : Box K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i : Nat)
    (hij : j ≤ i) : ∀ r, Y2 L (j+1) (i+1) (i+1+r) (1/1000 * Q q (i+1+r))
  | 0 => by
    have a := Q_nonneg h0 i
    have b := Q_half h0 h1 i
    have s := y_step h (j+1) (i+1) i (1/50 * Q q i) (by grind) (by grind) (c3b_start h h0 h1 t j i hij)
    have c := Q_nonneg h0 (i+1)
    refine Y2.weaken s ?_
    show 242/100 * (1/50 * Q q i * (1/50 * Q q i)) ≤ 1/1000 * Q q (i+1)
    rw [Q_succ] at c ⊢
    grind
  | r+1 => by
    have ih := c3b h h0 h1 t j i hij r
    have a := Q_nonneg h0 (i+1+r)
    have b := Q_half h0 h1 (i+1+r)
    have s := y_step h (j+1) (i+1) (i+1+r) (1/1000 * Q q (i+1+r)) (by grind) (by grind) ih
    have c := Q_nonneg h0 (i+1+r+1)
    refine Y2.weaken s ?_
    show 242/100 * (1/1000 * Q q (i+1+r) * (1/1000 * Q q (i+1+r))) ≤ 1/1000 * Q q (i+1+r+1)
    rw [Q_succ] at c ⊢
    grind

/-- (c): the recursion for v_p = d_1[k,m;p,p], p = m+1+r, k = j+1, m = i+1, with i+1 >= j -/
theorem c3c {L : Box K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i : Nat)
    (hij : j ≤ i + 1) (A : K) (hA : d1 L (j+1) (i+1) (i+2) (i+2) ≤ (A - 1/10000) * Q q (i+1)) :
    ∀ r, d1 L (j+1) (i+1) (i+2+r) (i+2+r) ≤ F4 r * (A * Q q (i+1)) - 1/10000 * Q q (i+1+r)
  | 0 => by
    have e : (F4 0 : K) = 1 := rfl
    rw [e]
    show d1 L (j+1) (i+1) (i+2) (i+2) ≤ 1 * (A * Q q (i+1)) - 1/10000 * Q q (i+1)
    grind
  | r+1 => by
    have ih := c3c h h0 h1 t j i hij A hA r
    -- numbers y' of (b) for the plane exponents (k, m+1)
    have ya : Y2 L (j+1) (i+2) (i+1+r) (1/50 * Q q (i+1+r)) := by
      cases r with
      | zero => exact c3b_start h h0 h1 t j (i+1) hij
      | succ r =>
        have s := c3b h h0 h1 t j (i+1) hij r
        have e : i + 1 + 1 + r = i + 1 + (r + 1) := by omega
        rw [e] at s
        have a := Q_nonneg h0 (i+1+(r+1))
        exact Y2.weaken s (by grind)
    have yb : Y2 L (j+1) (i+2) (i+2+r) (1/1000 * Q q (i+2+r)) := c3b h h0 h1 t j (i+1) hij r
    have ea : i + 1 + r + 1 = i + 2 + r := by omega
    have a0 := Q_nonneg h0 (i+1+r)
    have a1 := Q_half h0 h1 (i+1+r)
    have a2 : Q q (i+2+r) = Q q (i+1+r) * Q q (i+1+r) := by rw [← ea, Q_succ]
    have a3 : Q q (i+2+r) ≤ 1/4 * Q q (i+1+r) := by
      have s := Q_step h0 h1 (i+r)
      have e1 : i + r + 2 = i + 2 + r := by omega
      have e2 : i + r + 1 = i + 1 + r := by omega
      rw [e1, e2] at s
      exact s
    have a4 := Q_nonneg h0 (i+2+r)
    -- d_2[k,m+1;p,p] with p = i+2+r
    have b2 : d2 L (j+1) (i+2) (i+2+r) (i+2+r) ≤ 24/100000 * Q q (i+2+r) := by
      have y2 := ya.y2
      have s := h.B2 (j+1) (i+2) (i+1+r) (i+1+r+1) (by grind)
      have u := sq_bound (h.A2 (j+1) (i+2) (i+1+r) (i+1+r+1)) y2
      rw [ea] at s u
      grind
    have b3 : d3 L (j+1) (i+2) (i+2+r+1) (i+2+r) ≤ 1/1000 * Q q (i+2+r) := yb.y3
    have c1 := cross12 h (j+1) (i+1) (i+2+r) (i+2+r)
    have c2 := cross13 h (j+1) (i+1) (i+2+r+1) (i+2+r)
    have b2' : d2 L (j+1) (i+1+1) (i+2+r) (i+2+r) ≤ 24/100000 * Q q (i+2+r) := b2
    have b3' : d3 L (j+1) (i+1+1) (i+2+r+1) (i+2+r) ≤ 1/1000 * Q q (i+2+r) := b3
    have f : (F4 (r+1) : K) = 4 * F4 r := rfl
    rw [f]
    show d1 L (j+1) (i+1) (i+2+r+1) (i+2+r+1) ≤ 4 * F4 r * (A * Q q (i+1)) - 1/10000 * Q q (i+1+r+1)
    rw [ea]
    grind

/-! ### Proposition C.4 -/
theorem twist01 {L o g : Box K} (w : Twist L o g) : Twist (swap01 L) (swap01 o) (swap01 g) :=
  ⟨good01 w.good, fun a b c d => w.o0 b a c d, fun a b c d => w.og b a c d, fun a b c d => w.go b a c d,
   fun a b c d => w.oS1 b a c d, fun a b c d => w.oS0 b a c d, fun a b c d => w.oE1 b a c d, fun a b c d => w.oE0 b a c d,
   fun a b c d => w.g2 b a c d, fun a b c d => w.g3 b a c d⟩

/-- (c) of Lemma C.3 in the form used below: d_1[k,m;p,p] <= 0.0804 if k-1 <= m < p <= 2m+2. -/
theorem small_d1 {L : Box K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i r : Nat)
    (hij : j ≤ i + 1) (hr : r ≤ i + 2) : d1 L (j+1) (i+1) (i+2+r) (i+2+r) ≤ 804/10000 := by
  have a := Q_nonneg h0 (i+1)
  have hA : d1 L (j+1) (i+1) (i+2) (i+2) ≤ ((201/10000 : K) - 1/10000) * Q q (i+1) := by
    by_cases c : i + 1 = j
    · subst c
      have s := (c3a_start h h0 h1 t (i+1)).x1
      have s' : d1 L (i+1+1) (i+1) (i+2) (i+2) ≤ 1/50 * Q q (i+1) := s
      grind
    · have hs : ∃ s, i + 1 = j + 1 + s := ⟨i - j, by omega⟩
      obtain ⟨s, hs⟩ := hs
      have u := (c3a h h0 h1 t j s).x1
      rw [← hs] at u
      have u' : d1 L (j+1) (i+1) (i+2) (i+2) ≤ 4/1000 * Q q (i+1) := u
      grind
  have b := c3c h h0 h1 t j i hij (201/10000) hA r
  have c := Q_nonneg h0 (i+1+r)
  have e : (0:K) ≤ 201/10000 * Q q (i+1) := by grind
  have f := OrderedRing.mul_le_mul_of_nonneg_right (F4_le (K := K) hr) e
  have f2 : (F4 (i+2) : K) = 4 * F4 (i+1) := rfl
  have f3 := FQ h0 h1 i
  rw [f2] at f
  grind

theorem area_aux {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) : ∀ s : Nat, ∀ L o g : Box K, Twist L o g → Test L (1/50 * q) 0 →
    ∀ k m p : Nat, k + m = s → k ≤ m → m + 1 ≤ p → p ≤ k + m + 3 → o (k+1) (m+1) p p ≤ 1/100 * Q q (k+m+1)
  | 0 => by
    intro L o g w t k m p hs hkm hp1 hp2
    have hk : k = 0 := by omega
    have hm : m = 0 := by omega
    subst hk; subst hm
    have a := Q_nonneg h0 0
    have b := Q_half h0 h1 0
    have c := Q_nonneg h0 1
    have e1 : Q q 1 = Q q 0 * Q q 0 := rfl
    have hp : p = 1 ∨ p = 2 ∨ p = 3 := by omega
    show o 1 1 p p ≤ 1/100 * Q q 1
    rcases hp with hp | hp | hp
    · subst hp
      have u : d0 L 0 1 1 1 ≤ 1/50 * Q q 0 := t.t0
      have v := w.good.B0 0 1 1 1 (by grind)
      have v2 := sq_bound (w.good.A0 0 1 1 1) u
      have d := Q_quarter h0 h1 0
      have x := w.oS0 1 1 1 1 (by grind)
      grind
    · subst hp
      have u : d1 L 1 1 2 2 ≤ 4/1000 * Q q 1 := (c3a w.good h0 h1 t 0 0).x1
      have d := Q_quarter h0 h1 0
      have x := w.oS1 1 1 2 2 (by grind)
      grind
    · subst hp
      have u : d1 L 1 1 2 2 ≤ 4/1000 * Q q 1 := (c3a w.good h0 h1 t 0 0).x1
      have hA : d1 L (0+1) (0+1) (0+2) (0+2) ≤ ((41/10000 : K) - 1/10000) * Q q (0+1) := by
        show d1 L 1 1 2 2 ≤ ((41/10000 : K) - 1/10000) * Q q 1
        grind
      have v := c3c w.good h0 h1 t 0 0 (by omega) (41/10000) hA 1
      have f : (F4 1 : K) = 4 * 1 := rfl
      rw [f] at v
      have v' : d1 L 1 1 3 3 ≤ 4 * 1 * (41/10000 * Q q 1) - 1/10000 * Q q 2 := v
      have d := Q_quarter h0 h1 0
      have d2 := Q_nonneg h0 2
      have x := w.oS1 1 1 3 3 (by grind)
      grind
  | s+1 => by
    intro L o g w t k m p hs hkm hp1 hp2
    have hj : ∃ j, m = j + 1 := ⟨m - 1, by omega⟩
    obtain ⟨j, rfl⟩ := hj
    -- the claim for the box with half the side in direction 1
    have ih : ∀ p, k + 1 ≤ p → j + 1 ≤ p → p ≤ k + j + 3 → o (k+1) (j+1) p p ≤ 1/100 * Q q (k+j+1) := by
      intro p p1 p2 p3
      by_cases c : k ≤ j
      · exact area_aux h0 h1 s L o g w t k j p (by omega) c p2 p3
      · have u := area_aux h0 h1 s (swap01 L) (swap01 o) (swap01 g) (twist01 w) (test01 t) j k p
          (by omega) (by omega) p1 (by omega)
        have e : j + k + 1 = k + j + 1 := by omega
        rw [e] at u
        exact u
    have a := Q_nonneg h0 (k+j+1)
    have b := Q_half h0 h1 (k+j+1)
    have c := Q_nonneg h0 (k+j+2)
    have eQ : Q q (k+j+2) = Q q (k+j+1) * Q q (k+j+1) := rfl
    -- doubling of direction 1 at the transverse exponent p', j+2 <= p' <= k+j+3
    have dbl : ∀ p', j + 2 ≤ p' → k + 1 ≤ p' → p' ≤ k + j + 3 →
        o (k+1) (j+2) p' p' ≤ 1107/10000000 * Q q (k+j+2) := by
      intro p' q1 q2 q3
      have hr : ∃ r, p' = j + 2 + r := ⟨p' - (j+2), by omega⟩
      obtain ⟨r, rfl⟩ := hr
      have u := ih (j+2+r) q2 (by omega) q3
      have v := small_d1 w.good h0 h1 t k j r hkm (by omega)
      have x := w.oE1 (k+1) (j+1) (j+2+r) (j+2+r) (by grind)
      have y := sq_bound (w.o0 (k+1) (j+1) (j+2+r) (j+2+r)) u
      have x' : o (k+1) (j+2) (j+2+r) (j+2+r) ≤ 1106/1000 * (o (k+1) (j+1) (j+2+r) (j+2+r) * o (k+1) (j+1) (j+2+r) (j+2+r)) := x
      grind
    show o (k+1) (j+2) p p ≤ 1/100 * Q q (k+j+2)
    by_cases hp : p ≤ k + j + 3
    · -- Step 2: only direction 1 is doubled
      have := dbl p hp1 (by omega) hp
      grind
    · -- Step 1: p = k+j+4; double the directions 1, 2, 3
      have hp' : p = k + j + 4 := by omega
      subst hp'
      have u := dbl (k+j+3) (by omega) (by omega) (by omega)
      have qq := Q_quarter h0 h1 (k+j+1)
      have qq' : Q q (k+j+2) ≤ 1/4 := qq
      have g0 := w.go (k+1) (j+2) (k+j+3) (k+j+3) (by grind)
      have y := c3b w.good h0 h1 t k (j+1) hkm k
      have ey : j + 1 + 1 + k = k + j + 2 := by omega
      rw [ey] at y
      have y2 : d2 L (k+1) (j+2) (k+j+2) (k+j+3) ≤ 1/1000 * Q q (k+j+2) := y.y2
      have y3 : d3 L (k+1) (j+2) (k+j+3) (k+j+2) ≤ 1/1000 * Q q (k+j+2) := y.y3
      have g1 : g (k+1) (j+2) (k+j+4) (k+j+3) ≤ 3 * g (k+1) (j+2) (k+j+3) (k+j+3) + d2 L (k+1) (j+2) (k+j+2) (k+j+3) :=
        w.g2 (k+1) (j+2) (k+j+2) (k+j+3)
      have g2 : g (k+1) (j+2) (k+j+4) (k+j+4) ≤ 3 * g (k+1) (j+2) (k+j+4) (k+j+3) + d3 L (k+1) (j+2) (k+j+4) (k+j+2) :=
        w.g3 (k+1) (j+2) (k+j+4) (k+j+2)
      have z1 : d3 L (k+1) (j+2) (k+j+4) (k+j+2) ≤ 2 * d3 L (k+1) (j+2) (k+j+3) (k+j+2) + d2 L (k+1) (j+2) (k+j+3) (k+j+3) :=
        cross32 w.good (k+1) (j+2) (k+j+3) (k+j+2)
      have z2 : d2 L (k+1) (j+2) (k+j+3) (k+j+3) ≤ 3/5 * (d2 L (k+1) (j+2) (k+j+2) (k+j+3) * d2 L (k+1) (j+2) (k+j+2) (k+j+3)) :=
        w.good.B2 (k+1) (j+2) (k+j+2) (k+j+3) (by grind)
      have z3 := sq_bound (w.good.A2 (k+1) (j+2) (k+j+2) (k+j+3)) y2
      have z4 := small_sq c qq'
      have fin := w.og (k+1) (j+2) (k+j+4) (k+j+4)
      grind

/-- Proposition C.4 (d = 4). With q = 50 eps(n): o[k,m;p,p] <= 0.01 q^(2^(k+m-1)) for k, m >= 1, max(k,m) <= p <= k+m+1.
    Here k = k'+1, m = m'+1. -/
theorem area {L o g : Box K} (w : Twist L o g) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0)
    (k m p : Nat) (hk : k + 1 ≤ p) (hm : m + 1 ≤ p) (hp : p ≤ k + m + 3) :
    o (k+1) (m+1) p p ≤ 1/100 * Q q (k+m+1) := by
  by_cases c : k ≤ m
  · exact area_aux h0 h1 (k+m) L o g w t k m p rfl c hm hp
  · have u := area_aux h0 h1 (m+k) (swap01 L) (swap01 o) (swap01 g) (twist01 w) (test01 t) m k p rfl (by omega) hk (by omega)
    have e : m + k + 1 = k + m + 1 := by omega
    rw [e] at u
    exact u

/-- q_p is the power q^(2^p). -/
theorem Q_pow (q : K) : ∀ p : Nat, Q q p = q ^ (2 ^ p)
  | 0 => by simp only [Q, Nat.pow_zero]; grind
  | p+1 => by
    rw [Q_succ, Q_pow q p, Nat.pow_succ, Nat.mul_two, Semiring.pow_add]

/-- The tori with four equal numbers of doublings: the box 2^(k+1) n. -/
theorem area_equal {L o g : Box K} (w : Twist L o g) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (k : Nat) :
    o (k+1) (k+1) (k+1) (k+1) ≤ 1/100 * q ^ (2 ^ (k+k+1)) := by
  have := area w h0 h1 t k k (k+1) (by omega) (by omega) (by omega)
  rw [Q_pow] at this
  exact this

#print axioms area
#print axioms area_equal

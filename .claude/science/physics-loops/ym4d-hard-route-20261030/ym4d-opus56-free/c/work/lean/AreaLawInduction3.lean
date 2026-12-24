/-
The same as AreaLawInduction.lean for d = 3: Lemma C.2, Lemma C.3 and Proposition C.4 with one transverse direction.

L a b c stands for log Z of the box with the sides (2^a n0, 2^b n1, 2^c n2); o, g as in AreaLawInduction.lean.
Conclusion (area): o[k,m;p] <= 0.01 q^(2^(k+m-1)) for k, m >= 1 and max(k,m) <= p <= k+m+1, where 50 eps(n) <= q <= 1/2.
Second part: (Ce) and Steps 1, 2 of the proof of C.7 (c) for a side of integer length L in direction 0, as in AreaLawInduction.lean.
-/
set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
open Lean.Grind Std

variable {K : Type} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

abbrev Box3 (K : Type) := Nat → Nat → Nat → K

def d0 (L : Box3 K) (a b c : Nat) : K := 2 * L a b c - L (a+1) b c
def d1 (L : Box3 K) (a b c : Nat) : K := 2 * L a b c - L a (b+1) c
def d2 (L : Box3 K) (a b c : Nat) : K := 2 * L a b c - L a b (c+1)

theorem sq_mono {x e : K} (h0 : 0 ≤ x) (h : x ≤ e) : x * x ≤ e * e := by
  have h1 : x * x ≤ x * e := OrderedRing.mul_le_mul_of_nonneg_left h h0
  have h2 : x * e ≤ e * e := OrderedRing.mul_le_mul_of_nonneg_right h (by grind)
  grind
theorem small_sq {e c : K} (h0 : 0 ≤ e) (h : e ≤ c) : e * e ≤ c * e :=
  OrderedRing.mul_le_mul_of_nonneg_right h h0
theorem sq_bound {x c e : K} (h0 : 0 ≤ x) (h : x ≤ c * e) : x * x ≤ (c * c) * (e * e) := by
  have := sq_mono h0 h
  grind

structure Good (L : Box3 K) : Prop where
  A0 : ∀ a b c, 0 ≤ d0 L a b c
  A1 : ∀ a b c, 0 ≤ d1 L a b c
  A2 : ∀ a b c, 0 ≤ d2 L a b c
  B0 : ∀ a b c, d0 L a b c ≤ 1/10 → d0 L (a+1) b c ≤ 3/5 * (d0 L a b c * d0 L a b c)
  B1 : ∀ a b c, d1 L a b c ≤ 1/10 → d1 L a (b+1) c ≤ 3/5 * (d1 L a b c * d1 L a b c)
  B2 : ∀ a b c, d2 L a b c ≤ 1/10 → d2 L a b (c+1) ≤ 3/5 * (d2 L a b c * d2 L a b c)

structure Twist (L o g : Box3 K) : Prop where
  good : Good L
  o0 : ∀ a b c, 0 ≤ o a b c
  og : ∀ a b c, o a b c ≤ g a b c
  go : ∀ a b c, o a b c ≤ 8/100 → g a b c ≤ 22/10 * o a b c
  oS0 : ∀ a b c, d0 L a b c ≤ 1/10 → o a b c ≤ 54/100 * d0 L a b c
  oS1 : ∀ a b c, d1 L a b c ≤ 1/10 → o a b c ≤ 54/100 * d1 L a b c
  oE0 : ∀ a b c, d0 L a b c ≤ 1/10 → o (a+1) b c ≤ 1106/1000 * (o a b c * o a b c)
  oE1 : ∀ a b c, d1 L a b c ≤ 1/10 → o a (b+1) c ≤ 1106/1000 * (o a b c * o a b c)
  g2 : ∀ a b c, g a b (c+2) ≤ 3 * g a b (c+1) + d2 L a b c

theorem cross01 {L : Box3 K} (h : Good L) (a b c : Nat) : d0 L a (b+1) c ≤ 2 * d0 L a b c + d1 L (a+1) b c := by
  have := h.A1 a b c
  simp only [d0, d1] at *
  grind
theorem cross02 {L : Box3 K} (h : Good L) (a b c : Nat) : d0 L a b (c+1) ≤ 2 * d0 L a b c + d2 L (a+1) b c := by
  have := h.A2 a b c
  simp only [d0, d2] at *
  grind
theorem cross12 {L : Box3 K} (h : Good L) (a b c : Nat) : d1 L a b (c+1) ≤ 2 * d1 L a b c + d2 L a (b+1) c := by
  have := h.A2 a b c
  simp only [d1, d2] at *
  grind
theorem cross21 {L : Box3 K} (h : Good L) (a b c : Nat) : d2 L a (b+1) c ≤ 2 * d2 L a b c + d1 L a b (c+1) := by
  have := h.A1 a b c
  simp only [d1, d2] at *
  grind

/-! Lemma C.2 with the directions 1 and 2 -/
theorem two_1 {L : Box3 K} (h : Good L) (a m : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h1 : d1 L a m (m+1) ≤ e) (h2 : d2 L a (m+1) m ≤ e) : d1 L a (m+1) (m+2) ≤ 242/100 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s2 : d2 L a (m+1) (m+1) ≤ 3/5 * (e * e) := by
    have := h.B2 a (m+1) m (by grind)
    have := sq_mono (h.A2 a (m+1) m) h2
    grind
  have t1 : d1 L a m (m+2) ≤ 2006/1000 * e := by
    have := cross12 h a m (m+1)
    grind
  have := h.B1 a m (m+2) (by grind)
  have := sq_bound (h.A1 a m (m+2)) t1
  grind
theorem two_2 {L : Box3 K} (h : Good L) (a m : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h1 : d1 L a m (m+1) ≤ e) (h2 : d2 L a (m+1) m ≤ e) : d2 L a (m+2) (m+1) ≤ 242/100 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s1 : d1 L a (m+1) (m+1) ≤ 3/5 * (e * e) := by
    have := h.B1 a m (m+1) (by grind)
    have := sq_mono (h.A1 a m (m+1)) h1
    grind
  have t2 : d2 L a (m+2) m ≤ 2006/1000 * e := by
    have := cross21 h a (m+1) m
    grind
  have := h.B2 a (m+2) m (by grind)
  have := sq_bound (h.A2 a (m+2) m) t2
  grind

/-! Theorem 1 in d = 3 -/
def swap01 (L : Box3 K) : Box3 K := fun a b c => L b a c
def swap02 (L : Box3 K) : Box3 K := fun a b c => L c b a
theorem good01 {L : Box3 K} (g : Good L) : Good (swap01 L) :=
  ⟨fun a b c => g.A1 b a c, fun a b c => g.A0 b a c, fun a b c => g.A2 b a c,
   fun a b c => g.B1 b a c, fun a b c => g.B0 b a c, fun a b c => g.B2 b a c⟩
theorem good02 {L : Box3 K} (g : Good L) : Good (swap02 L) :=
  ⟨fun a b c => g.A2 c b a, fun a b c => g.A1 c b a, fun a b c => g.A0 c b a,
   fun a b c => g.B2 c b a, fun a b c => g.B1 c b a, fun a b c => g.B0 c b a⟩

structure Test (L : Box3 K) (e : K) (p : Nat) : Prop where
  t0 : d0 L p (p+1) (p+1) ≤ e
  t1 : d1 L (p+1) p (p+1) ≤ e
  t2 : d2 L (p+1) (p+1) p ≤ e
theorem test01 {L : Box3 K} {e : K} {p : Nat} (t : Test L e p) : Test (swap01 L) e p := ⟨t.t1, t.t0, t.t2⟩
theorem test02 {L : Box3 K} {e : K} {p : Nat} (t : Test L e p) : Test (swap02 L) e p := ⟨t.t2, t.t1, t.t0⟩

theorem three_0 {L : Box3 K} (h : Good L) (p : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (t : Test L e p) :
    d0 L (p+1) (p+2) (p+2) ≤ 50 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have s1 : d1 L (p+1) (p+1) (p+1) ≤ 3/5 * (e * e) := by
    have := h.B1 (p+1) p (p+1) (by have := t.t1; grind)
    have := sq_mono (h.A1 (p+1) p (p+1)) t.t1
    grind
  have t0 : d0 L p (p+2) (p+1) ≤ 2006/1000 * e := by
    have := cross01 h p (p+1) (p+1)
    have := t.t0
    grind
  have t2 : d2 L (p+1) (p+2) p ≤ 2006/1000 * e := by
    have := cross21 h (p+1) (p+1) p
    have := t.t2
    grind
  have u2 : d2 L (p+1) (p+2) (p+1) ≤ 242/100 * (e * e) := by
    have := h.B2 (p+1) (p+2) p (by grind)
    have := sq_bound (h.A2 (p+1) (p+2) p) t2
    grind
  have v0 : d0 L p (p+2) (p+2) ≤ 404/100 * e := by
    have := cross02 h p (p+2) (p+1)
    grind
  have := h.B0 p (p+2) (p+2) (by grind)
  have := sq_bound (h.A0 p (p+2) (p+2)) v0
  grind

theorem test_step {L : Box3 K} (h : Good L) (p : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (t : Test L e p) :
    Test L (50 * (e * e)) (p+1) :=
  ⟨three_0 h p e he0 he t, three_0 (L := swap01 L) (good01 h) p e he0 he (test01 t),
   three_0 (L := swap02 L) (good02 h) p e he0 he (test02 t)⟩

/-! The numbers q_p = q^(2^p) and 4^r -/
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

theorem test_all {L : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) :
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

/-! Lemma C.3 -/
structure X3 (L : Box3 K) (a m : Nat) (e : K) : Prop where
  x1 : d1 L a m (m+1) ≤ e
  x2 : d2 L a (m+1) m ≤ e
theorem X3.weaken {L : Box3 K} {a m : Nat} {e f : K} (x : X3 L a m e) (h : e ≤ f) : X3 L a m f :=
  ⟨by have := x.x1; grind, by have := x.x2; grind⟩

theorem c3a_start {L : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat) :
    X3 L (j+1) j (1/50 * Q q j) := by
  have s := test_all h h0 h1 t j
  exact ⟨s.t1, s.t2⟩

theorem c3a {L : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat) :
    ∀ r, X3 L (j+1) (j+1+r) (4/1000 * Q q (j+1+r))
  | 0 => by
    have a := Q_nonneg h0 j
    have b := Q_half h0 h1 j
    have x := c3a_start h h0 h1 t j
    have s1 := two_1 h (j+1) j (1/50 * Q q j) (by grind) (by grind) x.x1 x.x2
    have s2 := two_2 h (j+1) j (1/50 * Q q j) (by grind) (by grind) x.x1 x.x2
    have c := Q_nonneg h0 (j+1)
    refine X3.weaken (e := 242/100 * (1/50 * Q q j * (1/50 * Q q j))) ⟨s1, s2⟩ ?_
    show 242/100 * (1/50 * Q q j * (1/50 * Q q j)) ≤ 4/1000 * Q q (j+1)
    rw [Q_succ] at c ⊢
    grind
  | r+1 => by
    have x := c3a h h0 h1 t j r
    have a := Q_nonneg h0 (j+1+r)
    have b := Q_half h0 h1 (j+1+r)
    have s1 := two_1 h (j+1) (j+1+r) (4/1000 * Q q (j+1+r)) (by grind) (by grind) x.x1 x.x2
    have s2 := two_2 h (j+1) (j+1+r) (4/1000 * Q q (j+1+r)) (by grind) (by grind) x.x1 x.x2
    have c := Q_nonneg h0 (j+1+r+1)
    refine X3.weaken (e := 242/100 * (4/1000 * Q q (j+1+r) * (4/1000 * Q q (j+1+r)))) ⟨s1, s2⟩ ?_
    show 242/100 * (4/1000 * Q q (j+1+r) * (4/1000 * Q q (j+1+r))) ≤ 4/1000 * Q q (j+1+r+1)
    rw [Q_succ] at c ⊢
    grind

/-- y_{m-1} <= 0.02 q_{m-1}, k = j+1, m = i+1, i >= j -/
theorem c3b_start {L : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i : Nat)
    (hij : j ≤ i) : d2 L (j+1) (i+1) i ≤ 1/50 * Q q i := by
  by_cases c : i = j
  · subst c
    exact (c3a_start h h0 h1 t i).x2
  · have hr : ∃ r, i = j + 1 + r := ⟨i - (j+1), by omega⟩
    obtain ⟨r, rfl⟩ := hr
    have s := (c3a h h0 h1 t j r).x2
    have a := Q_nonneg h0 (j+1+r)
    grind

theorem c3b {L : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i : Nat)
    (hij : j ≤ i) : ∀ r, d2 L (j+1) (i+1) (i+1+r) ≤ 1/1000 * Q q (i+1+r)
  | 0 => by
    have a := Q_nonneg h0 i
    have b := Q_half h0 h1 i
    have y := c3b_start h h0 h1 t j i hij
    have s : d2 L (j+1) (i+1) (i+1) ≤ 3/5 * (d2 L (j+1) (i+1) i * d2 L (j+1) (i+1) i) := h.B2 (j+1) (i+1) i (by grind)
    have u := sq_bound (h.A2 (j+1) (i+1) i) y
    have c := Q_nonneg h0 (i+1)
    show d2 L (j+1) (i+1) (i+1) ≤ 1/1000 * Q q (i+1)
    rw [Q_succ] at c ⊢
    grind
  | r+1 => by
    have y := c3b h h0 h1 t j i hij r
    have a := Q_nonneg h0 (i+1+r)
    have b := Q_half h0 h1 (i+1+r)
    have s : d2 L (j+1) (i+1) (i+1+r+1) ≤ 3/5 * (d2 L (j+1) (i+1) (i+1+r) * d2 L (j+1) (i+1) (i+1+r)) :=
      h.B2 (j+1) (i+1) (i+1+r) (by grind)
    have u := sq_bound (h.A2 (j+1) (i+1) (i+1+r)) y
    have c := Q_nonneg h0 (i+1+r+1)
    show d2 L (j+1) (i+1) (i+1+r+1) ≤ 1/1000 * Q q (i+1+r+1)
    rw [Q_succ] at c ⊢
    grind

theorem c3c {L : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i : Nat)
    (hij : j ≤ i + 1) (A : K) (hA0 : 0 ≤ A) (hA : d1 L (j+1) (i+1) (i+2) ≤ (A - 1/10000) * Q q (i+1)) :
    ∀ r, d1 L (j+1) (i+1) (i+2+r) ≤ F4 r * (A * Q q (i+1)) - 1/10000 * Q q (i+1+r)
  | 0 => by
    have e : (F4 0 : K) = 1 := rfl
    rw [e]
    show d1 L (j+1) (i+1) (i+2) ≤ 1 * (A * Q q (i+1)) - 1/10000 * Q q (i+1)
    grind
  | r+1 => by
    have ih := c3c h h0 h1 t j i hij A hA0 hA r
    have ya : d2 L (j+1) (i+2) (i+1+r) ≤ 1/50 * Q q (i+1+r) := by
      cases r with
      | zero => exact c3b_start h h0 h1 t j (i+1) hij
      | succ r =>
        have s := c3b h h0 h1 t j (i+1) hij r
        have e : i + 1 + 1 + r = i + 1 + (r + 1) := by omega
        rw [e] at s
        have a := Q_nonneg h0 (i+1+(r+1))
        have s' : d2 L (j+1) (i+2) (i+1+(r+1)) ≤ 1/1000 * Q q (i+1+(r+1)) := s
        grind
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
    have b2 : d2 L (j+1) (i+1+1) (i+2+r) ≤ 24/100000 * Q q (i+2+r) := by
      have s := h.B2 (j+1) (i+2) (i+1+r) (by grind)
      have u := sq_bound (h.A2 (j+1) (i+2) (i+1+r)) ya
      rw [ea] at s
      show d2 L (j+1) (i+2) (i+2+r) ≤ 24/100000 * Q q (i+2+r)
      grind
    have c1 := cross12 h (j+1) (i+1) (i+2+r)
    have f : (F4 (r+1) : K) = 4 * F4 r := rfl
    have p1 : (0:K) ≤ F4 r * (A * Q q (i+1)) :=
      OrderedRing.mul_nonneg (by have := F4_pos (K := K) r; grind) (OrderedRing.mul_nonneg hA0 (Q_nonneg h0 (i+1)))
    rw [f]
    show d1 L (j+1) (i+1) (i+2+r+1) ≤ 4 * F4 r * (A * Q q (i+1)) - 1/10000 * Q q (i+1+r+1)
    rw [ea]
    grind

/-! Proposition C.4 -/
theorem twist01 {L o g : Box3 K} (w : Twist L o g) : Twist (swap01 L) (swap01 o) (swap01 g) :=
  ⟨good01 w.good, fun a b c => w.o0 b a c, fun a b c => w.og b a c, fun a b c => w.go b a c,
   fun a b c => w.oS1 b a c, fun a b c => w.oS0 b a c, fun a b c => w.oE1 b a c, fun a b c => w.oE0 b a c,
   fun a b c => w.g2 b a c⟩

theorem small_d1 {L : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i r : Nat)
    (hij : j ≤ i + 1) (hr : r ≤ i + 2) : d1 L (j+1) (i+1) (i+2+r) ≤ 804/10000 := by
  have a := Q_nonneg h0 (i+1)
  have hA : d1 L (j+1) (i+1) (i+2) ≤ ((201/10000 : K) - 1/10000) * Q q (i+1) := by
    by_cases c : i + 1 = j
    · subst c
      have s' : d1 L (i+1+1) (i+1) (i+2) ≤ 1/50 * Q q (i+1) := (c3a_start h h0 h1 t (i+1)).x1
      grind
    · have hs : ∃ s, i + 1 = j + 1 + s := ⟨i - j, by omega⟩
      obtain ⟨s, hs⟩ := hs
      have u := (c3a h h0 h1 t j s).x1
      rw [← hs] at u
      have u' : d1 L (j+1) (i+1) (i+2) ≤ 4/1000 * Q q (i+1) := u
      grind
  have b := c3c h h0 h1 t j i hij (201/10000) (by grind) hA r
  have c := Q_nonneg h0 (i+1+r)
  have e : (0:K) ≤ 201/10000 * Q q (i+1) := by grind
  have f := OrderedRing.mul_le_mul_of_nonneg_right (F4_le (K := K) hr) e
  have f2 : (F4 (i+2) : K) = 4 * F4 (i+1) := rfl
  have f3 := FQ h0 h1 i
  rw [f2] at f
  grind

theorem area_aux {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) : ∀ s : Nat, ∀ L o g : Box3 K, Twist L o g → Test L (1/50 * q) 0 →
    ∀ k m p : Nat, k + m = s → k ≤ m → m + 1 ≤ p → p ≤ k + m + 3 → o (k+1) (m+1) p ≤ 1/100 * Q q (k+m+1)
  | 0 => by
    intro L o g w t k m p hs hkm hp1 hp2
    have hk : k = 0 := by omega
    have hm : m = 0 := by omega
    subst hk; subst hm
    have a := Q_nonneg h0 0
    have b := Q_half h0 h1 0
    have c := Q_nonneg h0 1
    have d := Q_quarter h0 h1 0
    have e1 : Q q 1 = Q q 0 * Q q 0 := rfl
    have hp : p = 1 ∨ p = 2 ∨ p = 3 := by omega
    show o 1 1 p ≤ 1/100 * Q q 1
    rcases hp with hp | hp | hp
    · subst hp
      have u : d0 L 0 1 1 ≤ 1/50 * Q q 0 := t.t0
      have v := w.good.B0 0 1 1 (by grind)
      have v2 := sq_bound (w.good.A0 0 1 1) u
      have x := w.oS0 1 1 1 (by grind)
      grind
    · subst hp
      have u : d1 L 1 1 2 ≤ 4/1000 * Q q 1 := (c3a w.good h0 h1 t 0 0).x1
      have x := w.oS1 1 1 2 (by grind)
      grind
    · subst hp
      have u : d1 L 1 1 2 ≤ 4/1000 * Q q 1 := (c3a w.good h0 h1 t 0 0).x1
      have hA : d1 L (0+1) (0+1) (0+2) ≤ ((41/10000 : K) - 1/10000) * Q q (0+1) := by
        show d1 L 1 1 2 ≤ ((41/10000 : K) - 1/10000) * Q q 1
        grind
      have v := c3c w.good h0 h1 t 0 0 (by omega) (41/10000) (by grind) hA 1
      have f : (F4 1 : K) = 4 * 1 := rfl
      rw [f] at v
      have v' : d1 L 1 1 3 ≤ 4 * 1 * (41/10000 * Q q 1) - 1/10000 * Q q 2 := v
      have d2 := Q_nonneg h0 2
      have x := w.oS1 1 1 3 (by grind)
      grind
  | s+1 => by
    intro L o g w t k m p hs hkm hp1 hp2
    have hj : ∃ j, m = j + 1 := ⟨m - 1, by omega⟩
    obtain ⟨j, rfl⟩ := hj
    have ih : ∀ p, k + 1 ≤ p → j + 1 ≤ p → p ≤ k + j + 3 → o (k+1) (j+1) p ≤ 1/100 * Q q (k+j+1) := by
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
    have dbl : ∀ p', j + 2 ≤ p' → k + 1 ≤ p' → p' ≤ k + j + 3 →
        o (k+1) (j+2) p' ≤ 1107/10000000 * Q q (k+j+2) := by
      intro p' q1 q2 q3
      have hr : ∃ r, p' = j + 2 + r := ⟨p' - (j+2), by omega⟩
      obtain ⟨r, rfl⟩ := hr
      have u := ih (j+2+r) q2 (by omega) q3
      have v := small_d1 w.good h0 h1 t k j r hkm (by omega)
      have x := w.oE1 (k+1) (j+1) (j+2+r) (by grind)
      have y := sq_bound (w.o0 (k+1) (j+1) (j+2+r)) u
      have x' : o (k+1) (j+2) (j+2+r) ≤ 1106/1000 * (o (k+1) (j+1) (j+2+r) * o (k+1) (j+1) (j+2+r)) := x
      grind
    show o (k+1) (j+2) p ≤ 1/100 * Q q (k+j+2)
    by_cases hp : p ≤ k + j + 3
    · have := dbl p hp1 (by omega) hp
      grind
    · have hp' : p = k + j + 4 := by omega
      subst hp'
      have u := dbl (k+j+3) (by omega) (by omega) (by omega)
      have qq : Q q (k+j+2) ≤ 1/4 := Q_quarter h0 h1 (k+j+1)
      have g0 := w.go (k+1) (j+2) (k+j+3) (by grind)
      have y := c3b w.good h0 h1 t k (j+1) hkm k
      have ey : j + 1 + 1 + k = k + j + 2 := by omega
      rw [ey] at y
      have y2 : d2 L (k+1) (j+2) (k+j+2) ≤ 1/1000 * Q q (k+j+2) := y
      have g1 : g (k+1) (j+2) (k+j+4) ≤ 3 * g (k+1) (j+2) (k+j+3) + d2 L (k+1) (j+2) (k+j+2) := w.g2 (k+1) (j+2) (k+j+2)
      have fin := w.og (k+1) (j+2) (k+j+4)
      grind

/-- Proposition C.4 in d = 3; k = k'+1, m = m'+1. -/
theorem area {L o g : Box3 K} (w : Twist L o g) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0)
    (k m p : Nat) (hk : k + 1 ≤ p) (hm : m + 1 ≤ p) (hp : p ≤ k + m + 3) :
    o (k+1) (m+1) p ≤ 1/100 * Q q (k+m+1) := by
  by_cases c : k ≤ m
  · exact area_aux h0 h1 (k+m) L o g w t k m p rfl c hm hp
  · have u := area_aux h0 h1 (m+k) (swap01 L) (swap01 o) (swap01 g) (twist01 w) (test01 t) m k p rfl (by omega) hk (by omega)
    have e : m + k + 1 = k + m + 1 := by omega
    rw [e] at u
    exact u

/-! ### Version 9: the sharper form of Lemma C.3 (b) and the claim (Ce), d = 3 -/

/-- one doubling of direction 2: y_{p+1} <= 0.6 y_p^2 -/
theorem y_step {L : Box3 K} (h : Good L) (a b p : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (y : d2 L a b p ≤ e) :
    d2 L a b (p+1) ≤ 3/5 * (e * e) := by
  have s := h.B2 a b p (by grind)
  have u := sq_mono (h.A2 a b p) y
  grind

/-- y_p <= 3e-6 q_p for p = m + 1 + r, m = i+1 -/
theorem c3b' {L : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j i : Nat)
    (hij : j ≤ i) : ∀ r, d2 L (j+1) (i+1) (i+2+r) ≤ 3/1000000 * Q q (i+2+r)
  | 0 => by
    have a := Q_nonneg h0 (i+1)
    have b := Q_half h0 h1 (i+1)
    have s := y_step h (j+1) (i+1) (i+1) (1/1000 * Q q (i+1)) (by grind) (by grind) (c3b h h0 h1 t j i hij 0)
    have c := Q_nonneg h0 (i+1+1)
    show d2 L (j+1) (i+1) (i+1+1) ≤ 3/1000000 * Q q (i+1+1)
    rw [Q_succ q (i+1)] at c ⊢
    grind
  | r+1 => by
    have ih := c3b' h h0 h1 t j i hij r
    have a := Q_nonneg h0 (i+2+r)
    have b := Q_half h0 h1 (i+2+r)
    have s := y_step h (j+1) (i+1) (i+2+r) (3/1000000 * Q q (i+2+r)) (by grind) (by grind) ih
    have c := Q_nonneg h0 (i+2+r+1)
    show d2 L (j+1) (i+1) (i+2+r+1) ≤ 3/1000000 * Q q (i+2+r+1)
    rw [Q_succ q (i+2+r)] at c ⊢
    grind

/-- (Cd): the boxes that come from a doubling of direction 1. Here k = k'+1, m = j+2, k' <= j+1. -/
theorem area_dbl {L o g : Box3 K} (w : Twist L o g) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0)
    (k j p : Nat) (hkm : k ≤ j + 1) (q1 : j + 2 ≤ p) (q2 : k + 1 ≤ p) (q3 : p ≤ k + j + 3) :
    o (k+1) (j+2) p ≤ 1107/10000000 * Q q (k+j+2) := by
  have hr : ∃ r, p = j + 2 + r := ⟨p - (j+2), by omega⟩
  obtain ⟨r, rfl⟩ := hr
  have a := Q_nonneg h0 (k+j+1)
  have eQ : Q q (k+j+2) = Q q (k+j+1) * Q q (k+j+1) := rfl
  have u := area w h0 h1 t k j (j+2+r) q2 (by omega) q3
  have v := small_d1 w.good h0 h1 t k j r hkm (by omega)
  have x := w.oE1 (k+1) (j+1) (j+2+r) (by grind)
  have y := sq_bound (w.o0 (k+1) (j+1) (j+2+r)) u
  have x' : o (k+1) (j+2) (j+2+r) ≤ 1106/1000 * (o (k+1) (j+1) (j+2+r) * o (k+1) (j+1) (j+2+r)) := x
  have c := Q_nonneg h0 (k+j+2)
  grind

/-- (Ce) in d = 3: o[k,k;2k+2] <= 0.036 q^(2^(2k-1)), k = k'+1 -/
theorem area_e {L o g : Box3 K} (w : Twist L o g) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) :
    ∀ k : Nat, o (k+1) (k+1) (k+k+4) ≤ 36/1000 * Q q (k+k+1)
  | 0 => by
    have u : d1 L 1 1 2 ≤ 4/1000 * Q q 1 := (c3a w.good h0 h1 t 0 0).x1
    have c := Q_nonneg h0 1
    have hA : d1 L (0+1) (0+1) (0+2) ≤ ((41/10000 : K) - 1/10000) * Q q (0+1) := by
      show d1 L 1 1 2 ≤ ((41/10000 : K) - 1/10000) * Q q 1
      grind
    have v := c3c w.good h0 h1 t 0 0 (by omega) (41/10000) (by grind) hA 2
    have f : (F4 2 : K) = 4 * (4 * 1) := rfl
    rw [f] at v
    have v' : d1 L 1 1 4 ≤ 4 * (4 * 1) * (41/10000 * Q q 1) - 1/10000 * Q q 3 := v
    have d := Q_quarter h0 h1 0
    have d2 := Q_nonneg h0 3
    have x := w.oS1 1 1 4 (by grind)
    show o 1 1 4 ≤ 36/1000 * Q q 1
    grind
  | j+1 => by
    have e1 : j + 1 + (j + 1) + 1 = j + 1 + j + 2 := by omega
    have e2 : j + 1 + (j + 1) + 4 = j + 1 + j + 5 := by omega
    rw [e1, e2]
    show o (j+1+1) (j+2) (j+1+j+5) ≤ 36/1000 * Q q (j+1+j+2)
    have u := area_dbl w h0 h1 t (j+1) j (j+1+j+3) (by omega) (by omega) (by omega) (by omega)
    have c := Q_nonneg h0 (j+1+j+2)
    have d := Q_half h0 h1 (j+1+j+2)
    have c3 := Q_nonneg h0 (j+1+j+3)
    have g0 := w.go (j+1+1) (j+2) (j+1+j+3) (by grind)
    have ya := c3b' w.good h0 h1 t (j+1) (j+1) (by omega) j
    have ea : j + 1 + 2 + j = j + 1 + j + 2 := by omega
    rw [ea] at ya
    have yb := c3b' w.good h0 h1 t (j+1) (j+1) (by omega) (j+1)
    have eb : j + 1 + 2 + (j + 1) = j + 1 + j + 3 := by omega
    rw [eb] at yb
    have m : Q q (j+1+j+3) ≤ 1/2 * Q q (j+1+j+2) := small_sq c d
    have s1 : g (j+1+1) (j+2) (j+1+j+4) ≤ 3 * g (j+1+1) (j+2) (j+1+j+3) + d2 L (j+1+1) (j+2) (j+1+j+2) := w.g2 (j+1+1) (j+2) (j+1+j+2)
    have s2 : g (j+1+1) (j+2) (j+1+j+5) ≤ 3 * g (j+1+1) (j+2) (j+1+j+4) + d2 L (j+1+1) (j+2) (j+1+j+3) := w.g2 (j+1+1) (j+2) (j+1+j+3)
    have ya' : d2 L (j+1+1) (j+2) (j+1+j+2) ≤ 3/1000000 * Q q (j+1+j+2) := ya
    have yb' : d2 L (j+1+1) (j+2) (j+1+j+3) ≤ 3/1000000 * Q q (j+1+j+3) := yb
    have fin := w.og (j+1+1) (j+2) (j+1+j+5)
    grind

/-! ### Theorem 6 (c): a side of length L in direction 0, 2^k n0 <= L < 2^(k+1) n0 (see AreaLawInduction.lean) -/
structure Link (L L' S : Box3 K) (k : Nat) : Prop where
  S0 : ∀ a b c, 0 ≤ S a b c
  Sd : ∀ a b c, d0 L a b c ≤ 1/10 → S a b c ≤ 54/100 * d0 L a b c
  c1 : ∀ b c, d1 L' 0 b c ≤ 2 * (d1 L k b c + S k (b+1) c) + 2 * S k b c
  c2 : ∀ b c, d2 L' 0 b c ≤ 2 * (d2 L k b c + S k b (c+1)) + 2 * S k b c

theorem d0_one_1 {L : Box3 K} (h : Good L) (p : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (t : Test L e p) :
    d0 L p (p+1) (p+2) ≤ 404/100 * e := by
  have hee := small_sq he0 he
  have t0 := t.t0
  have t2 := t.t2
  have s2 : d2 L (p+1) (p+1) (p+1) ≤ 3/5 * (e * e) := by
    have := h.B2 (p+1) (p+1) p (by grind)
    have := sq_mono (h.A2 (p+1) (p+1) p) t2
    grind
  have a0 := cross02 h p (p+1) (p+1)
  grind

theorem d0_one_2 {L : Box3 K} (h : Good L) (p : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100) (t : Test L e p) :
    d0 L p (p+2) (p+1) ≤ 404/100 * e := by
  have hee := small_sq he0 he
  have t0 := t.t0
  have t1 := t.t1
  have s1 : d1 L (p+1) (p+1) (p+1) ≤ 3/5 * (e * e) := by
    have := h.B1 (p+1) p (p+1) (by grind)
    have := sq_mono (h.A1 (p+1) p (p+1)) t1
    grind
  have a0 := cross01 h p (p+1) (p+1)
  grind

theorem S_small {L L' S : Box3 K} {k : Nat} (h : Good L) (l : Link L L' S k) (a b c : Nat) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (u : d0 L a b c ≤ 404/100 * e) : S (a+1) b c ≤ 11/2 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  have v := h.B0 a b c (by grind)
  have v2 := sq_bound (h.A0 a b c) u
  have x := l.Sd (a+1) b c (by grind)
  grind

/-- Step 1, start: x^L_k <= 0.035 q_k, k = j+1 -/
theorem xL_start {L L' S : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat)
    (l : Link L L' S (j+1)) : X3 L' 0 (j+1) (35/1000 * Q q (j+1)) := by
  have a := Q_nonneg h0 j
  have b := Q_half h0 h1 j
  have a1 := Q_nonneg h0 (j+1)
  have b1 := Q_half h0 h1 (j+1)
  have eq1 : Q q (j+1) = Q q j * Q q j := rfl
  have x := c3a h h0 h1 t j 0
  have x1 : d1 L (j+1) (j+1) (j+2) ≤ 4/1000 * Q q (j+1) := x.x1
  have x2 : d2 L (j+1) (j+2) (j+1) ≤ 4/1000 * Q q (j+1) := x.x2
  have ts := test_all h h0 h1 t j
  have ts1 := (test_all h h0 h1 t (j+1)).t0
  have big := l.Sd (j+1) (j+2) (j+2) (by grind)
  have s1 := S_small h l j (j+1) (j+2) (1/50 * Q q j) (by grind) (by grind) (d0_one_1 h j _ (by grind) (by grind) ts)
  have s2 := S_small h l j (j+2) (j+1) (1/50 * Q q j) (by grind) (by grind) (d0_one_2 h j _ (by grind) (by grind) ts)
  have c1 := l.c1 (j+1) (j+2)
  have c2 := l.c2 (j+2) (j+1)
  exact ⟨by show d1 L' 0 (j+1) (j+2) ≤ _; grind, by show d2 L' 0 (j+2) (j+1) ≤ _; grind⟩

theorem xL {L L' S : Box3 K} (h : Good L) (h' : Good L') {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat)
    (l : Link L L' S (j+1)) : ∀ r, X3 L' 0 (j+1+r) (35/1000 * Q q (j+1+r))
  | 0 => xL_start h h0 h1 t j l
  | r+1 => by
    have ih := xL h h' h0 h1 t j l r
    have a := Q_nonneg h0 (j+1+r)
    have b := Q_quarter h0 h1 (j+r)
    have e : j + r + 1 = j + 1 + r := by omega
    rw [e] at b
    have s1 := two_1 h' 0 (j+1+r) (35/1000 * Q q (j+1+r)) (by grind) (by grind) ih.x1 ih.x2
    have s2 := two_2 h' 0 (j+1+r) (35/1000 * Q q (j+1+r)) (by grind) (by grind) ih.x1 ih.x2
    have c := Q_nonneg h0 (j+1+r+1)
    refine X3.weaken (e := 242/100 * (35/1000 * Q q (j+1+r) * (35/1000 * Q q (j+1+r)))) ⟨s1, s2⟩ ?_
    show 242/100 * (35/1000 * Q q (j+1+r) * (35/1000 * Q q (j+1+r))) ≤ 35/1000 * Q q (j+1+r+1)
    rw [Q_succ q (j+1+r)] at c ⊢
    grind

theorem yL_b {L L' S : Box3 K} (h : Good L) (h' : Good L') {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat)
    (l : Link L L' S (j+1)) (r : Nat) : d2 L' 0 (j+1+r+1) (j+1+r+1) ≤ 3/1000 * Q q (j+1+r+1) := by
  have a := Q_nonneg h0 (j+1+r)
  have b := Q_quarter h0 h1 (j+r)
  have e : j + r + 1 = j + 1 + r := by omega
  rw [e] at b
  have s := y_step h' 0 (j+1+r+1) (j+1+r) (35/1000 * Q q (j+1+r)) (by grind) (by grind) (xL h h' h0 h1 t j l r).x2
  have c := Q_nonneg h0 (j+1+r+1)
  rw [Q_succ q (j+1+r)] at c ⊢
  grind

theorem yL_c {L L' S : Box3 K} (h : Good L) (h' : Good L') {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat)
    (l : Link L L' S (j+1)) (r : Nat) : ∀ s, d2 L' 0 (j+1+r+1) (j+1+r+2+s) ≤ 3/100000 * Q q (j+1+r+2+s)
  | 0 => by
    have a := Q_nonneg h0 (j+1+r+1)
    have b := Q_half h0 h1 (j+1+r+1)
    have s := y_step h' 0 (j+1+r+1) (j+1+r+1) (3/1000 * Q q (j+1+r+1)) (by grind) (by grind) (yL_b h h' h0 h1 t j l r)
    have c := Q_nonneg h0 (j+1+r+1+1)
    show d2 L' 0 (j+1+r+1) (j+1+r+1+1) ≤ 3/100000 * Q q (j+1+r+1+1)
    rw [Q_succ q (j+1+r+1)] at c ⊢
    grind
  | s+1 => by
    have ih := yL_c h h' h0 h1 t j l r s
    have a := Q_nonneg h0 (j+1+r+2+s)
    have b := Q_half h0 h1 (j+1+r+2+s)
    have u := y_step h' 0 (j+1+r+1) (j+1+r+2+s) (3/100000 * Q q (j+1+r+2+s)) (by grind) (by grind) ih
    have c := Q_nonneg h0 (j+1+r+2+s+1)
    show d2 L' 0 (j+1+r+1) (j+1+r+2+s+1) ≤ 3/100000 * Q q (j+1+r+2+s+1)
    rw [Q_succ q (j+1+r+2+s)] at c ⊢
    grind

/-- d_1(L,m;p) <= 0.036 * 4^(p-m-1) q_m, m = k + r, p = m+1+s -/
theorem dL {L L' S : Box3 K} (h : Good L) (h' : Good L') {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat)
    (l : Link L L' S (j+1)) (r : Nat) :
    ∀ s, d1 L' 0 (j+1+r) (j+1+r+1+s) ≤ F4 s * (36/1000 * Q q (j+1+r)) - 3/10000 * Q q (j+1+r+s)
  | 0 => by
    have a := Q_nonneg h0 (j+1+r)
    have x := (xL h h' h0 h1 t j l r).x1
    have e : (F4 0 : K) = 1 := rfl
    rw [e]
    show d1 L' 0 (j+1+r) (j+1+r+1) ≤ 1 * (36/1000 * Q q (j+1+r)) - 3/10000 * Q q (j+1+r)
    grind
  | s+1 => by
    have ih := dL h h' h0 h1 t j l r s
    have a0 := Q_nonneg h0 (j+1+r+s)
    have a1 := Q_half h0 h1 (j+1+r+s)
    have a4 := Q_nonneg h0 (j+1+r+1+s)
    have ea : j + 1 + r + s + 1 = j + 1 + r + 1 + s := by omega
    have a2 : Q q (j+1+r+1+s) = Q q (j+1+r+s) * Q q (j+1+r+s) := by rw [← ea, Q_succ]
    have a3 : Q q (j+1+r+1+s) ≤ 1/4 * Q q (j+1+r+s) := by
      have u := Q_step h0 h1 (j+r+s)
      have e1 : j + r + s + 2 = j + 1 + r + 1 + s := by omega
      have e2 : j + r + s + 1 = j + 1 + r + s := by omega
      rw [e1, e2] at u
      exact u
    have ya : d2 L' 0 (j+1+r+1) (j+1+r+s) ≤ 35/1000 * Q q (j+1+r+s) := by
      cases s with
      | zero => exact (xL h h' h0 h1 t j l r).x2
      | succ s =>
        cases s with
        | zero =>
          have u := yL_b h h' h0 h1 t j l r
          have a0' : 0 ≤ Q q (j+1+r+1) := a0
          show d2 L' 0 (j+1+r+1) (j+1+r+1) ≤ 35/1000 * Q q (j+1+r+1)
          grind
        | succ s =>
          have u := yL_c h h' h0 h1 t j l r s
          have e : j + 1 + r + 2 + s = j + 1 + r + (s + 1 + 1) := by omega
          rw [e] at u
          grind
    have aq : Q q (j+1+r+s) ≤ 1/4 := by
      have u := Q_quarter h0 h1 (j+r+s)
      have e : j + r + s + 1 = j + 1 + r + s := by omega
      rw [e] at u
      exact u
    have b2 : d2 L' 0 (j+1+r+1) (j+1+r+1+s) ≤ 74/100000 * Q q (j+1+r+1+s) := by
      have u := y_step h' 0 (j+1+r+1) (j+1+r+s) (35/1000 * Q q (j+1+r+s)) (by grind) (by grind) ya
      rw [ea] at u
      grind
    have c1 := cross12 h' 0 (j+1+r) (j+1+r+1+s)
    have f : (F4 (s+1) : K) = 4 * F4 s := rfl
    have p1 : (0:K) ≤ F4 s * (36/1000 * Q q (j+1+r)) :=
      OrderedRing.mul_nonneg (by have := F4_pos (K := K) s; grind) (by have := Q_nonneg h0 (j+1+r); grind)
    rw [f]
    show d1 L' 0 (j+1+r) (j+1+r+1+s+1) ≤ 4 * F4 s * (36/1000 * Q q (j+1+r)) - 3/10000 * Q q (j+1+r+s+1)
    rw [ea]
    grind

theorem Q_anti {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (n : Nat) : ∀ r, Q q (n+r) ≤ Q q n
  | 0 => by simp only [Nat.add_zero]; grind
  | r+1 => by
    have ih := Q_anti h0 h1 n r
    have a := Q_nonneg h0 (n+r)
    have b := small_sq a (Q_half h0 h1 (n+r))
    show Q q (n+r+1) ≤ Q q n
    rw [Q_succ q (n+r)]
    grind

theorem cf_start {L L' S o' : Box3 K} (h : Good L) {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2) (t : Test L (1/50 * q) 0) (j : Nat)
    (l : Link L L' S (j+1)) (X : Nat → K) (hX0 : 0 ≤ X (j+1))
    (interp : o' 0 (j+1) (j+j+4) ≤ (36/1000 * X (j+1)) * (1 + S (j+1) (j+1) (j+j+4))) :
    o' 0 (j+1) (j+j+4) ≤ 37/1000 * X (j+1) := by
  have a := Q_nonneg h0 (j+1)
  have x : d0 L (j+1) (j+1) (j+2) ≤ 4/1000 * Q q (j+1) := (c3a (good01 h) h0 h1 (test01 t) j 0).x1
  have hA : d1 (swap01 L) (j+1) (j+1) (j+2) ≤ ((41/10000 : K) - 1/10000) * Q q (j+1) := by
    show d0 L (j+1) (j+1) (j+2) ≤ _
    grind
  have v := c3c (good01 h) h0 h1 (test01 t) j j (by omega) (41/10000) (by grind) hA (j+2)
  have e : j + 2 + (j + 2) = j + j + 4 := by omega
  rw [e] at v
  have v' : d0 L (j+1) (j+1) (j+j+4) ≤ F4 (j+2) * (41/10000 * Q q (j+1)) - 1/10000 * Q q (j+1+(j+2)) := v
  have f : (F4 (j+2) : K) = 4 * F4 (j+1) := rfl
  rw [f] at v'
  have g := FQ h0 h1 j
  have b := Q_nonneg h0 (j+1+(j+2))
  have w := l.Sd (j+1) (j+1) (j+j+4) (by grind)
  have w2 : S (j+1) (j+1) (j+j+4) ≤ 1/100 := by grind
  have w3 := OrderedRing.mul_le_mul_of_nonneg_left (show 1 + S (j+1) (j+1) (j+j+4) ≤ 101/100 by grind) (show 0 ≤ 36/1000 * X (j+1) by grind)
  grind

/-- Step 2: (Cf) in d = 3, o(L,m;k+m+2) <= 0.037 X_m for all m = k + r, k = j+1 -/
theorem temp_area {L L' S o' g' : Box3 K} (h : Good L) (w' : Twist L' o' g') {q : K} (h0 : 0 ≤ q) (h1 : q ≤ 1/2)
    (t : Test L (1/50 * q) 0) (j : Nat) (l : Link L L' S (j+1))
    (hE : ∀ a b c, d1 L' a b c ≤ 144/1000 → o' a (b+1) c ≤ 1155/1000 * (o' a b c * o' a b c))
    (X : Nat → K) (hX : ∀ m, X (m+1) = X m * X m) (hX1 : X (j+1) ≤ 1/2) (hQ : Q q (j+1+(j+1)) ≤ X (j+1))
    (interp : o' 0 (j+1) (j+j+4) ≤ (36/1000 * X (j+1)) * (1 + S (j+1) (j+1) (j+j+4))) :
    ∀ r, o' 0 (j+1+r) (j+j+4+r) ≤ 37/1000 * X (j+1+r) ∧ Q q (j+1+(j+1+r)) ≤ X (j+1+r) ∧ X (j+1+r) ≤ 1/2
  | 0 => by
    have a := Q_nonneg h0 (j+1+(j+1))
    exact ⟨cf_start h h0 h1 t j l X (by grind) interp, hQ, hX1⟩
  | r+1 => by
    obtain ⟨i1, i2, i3⟩ := temp_area h w' h0 h1 t j l hE X hX hX1 hQ interp r
    have a := Q_nonneg h0 (j+1+(j+1+r))
    have x0 : 0 ≤ X (j+1+r) := by grind
    have xs := sq_mono x0 i3
    have x1 : X (j+1+r+1) ≤ 1/2 := by rw [hX (j+1+r)]; grind
    have x2 : Q q (j+1+(j+1+r)+1) ≤ X (j+1+r+1) := by
      rw [hX (j+1+r), Q_succ q (j+1+(j+1+r))]
      exact sq_mono a i2
    have x3 : 0 ≤ X (j+1+r+1) := by rw [hX (j+1+r)]; exact OrderedRing.mul_nonneg x0 x0
    refine ⟨?_, x2, x1⟩
    have dd := dL h w'.good h0 h1 t j l r (j+2)
    have e1 : j + 1 + r + 1 + (j + 2) = j + j + 4 + r := by omega
    rw [e1] at dd
    have f : (F4 (j+2) : K) = 4 * F4 (j+1) := rfl
    rw [f] at dd
    have g := FQ h0 h1 j
    have qa := Q_anti h0 h1 (j+1) r
    have qn := Q_nonneg h0 (j+1+r+(j+2))
    have fp : (0:K) ≤ F4 (j+1) := by have := F4_pos (K := K) (j+1); grind
    have fq := OrderedRing.mul_le_mul_of_nonneg_left qa fp
    have o1 := hE 0 (j+1+r) (j+j+4+r) (by grind)
    have o2 := sq_bound (w'.o0 0 (j+1+r) (j+j+4+r)) i1
    have o3 : o' 0 (j+1+r+1) (j+j+4+r) ≤ 16/10000 * X (j+1+r+1) := by
      rw [hX (j+1+r)]
      have := OrderedRing.mul_nonneg x0 x0
      grind
    have g1 := w'.go 0 (j+1+r+1) (j+j+4+r) (by grind)
    have y := yL_c h w'.good h0 h1 t j l r j
    have e2 : j + 1 + r + 2 + j = j + j + 3 + r := by omega
    have e3 : j + 1 + (j + 1 + r) + 1 = j + j + 3 + r := by omega
    rw [e2] at y
    rw [e3] at x2
    have qn2 := Q_nonneg h0 (j+j+3+r)
    have s := w'.g2 0 (j+1+r+1) (j+j+3+r)
    have e4 : j + j + 3 + r + 1 = j + j + 4 + r := by omega
    have e5 : j + j + 3 + r + 2 = j + j + 4 + (r + 1) := by omega
    rw [e4, e5] at s
    have fin := w'.og 0 (j+1+r+1) (j+j+4+(r+1))
    show o' 0 (j+1+r+1) (j+j+4+(r+1)) ≤ 37/1000 * X (j+1+r+1)
    grind

#print axioms area
#print axioms area_e
#print axioms temp_area

/-
Algebra of the doubling step in Theorem 1 of anchor-gap-v2.md, for boxes of arbitrary shape in four directions.
L a b c d stands for log Z of the box with sides (2^a n0, 2^b n1, 2^c n2, 2^d n3).
Hypotheses: (A) d_i >= 0, (B) d_i(n) <= 1/10 -> d_i(E_i n) <= (3/5) d_i(n)^2   (Lemma 1.2, proved by hand in the text).
Conclusion: eps <= 1/100 -> every bracket of the doubled box is <= 50 eps^2.
The values lie in an arbitrary linearly ordered field K, so the statement covers the real numbers.
-/
set_option linter.unusedSectionVars false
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

theorem small_sq {e : K} (h0 : 0 ≤ e) (h : e ≤ 1/100) : e * e ≤ (1/100) * e :=
  OrderedRing.mul_le_mul_of_nonneg_right h h0

structure Good (L : Box K) : Prop where
  A0 : ∀ a b c d, 0 ≤ d0 L a b c d
  A1 : ∀ a b c d, 0 ≤ d1 L a b c d
  A2 : ∀ a b c d, 0 ≤ d2 L a b c d
  A3 : ∀ a b c d, 0 ≤ d3 L a b c d
  B0 : ∀ a b c d, d0 L a b c d ≤ 1/10 → d0 L (a+1) b c d ≤ 3/5 * (d0 L a b c d * d0 L a b c d)
  B1 : ∀ a b c d, d1 L a b c d ≤ 1/10 → d1 L a (b+1) c d ≤ 3/5 * (d1 L a b c d * d1 L a b c d)
  B2 : ∀ a b c d, d2 L a b c d ≤ 1/10 → d2 L a b (c+1) d ≤ 3/5 * (d2 L a b c d * d2 L a b c d)
  B3 : ∀ a b c d, d3 L a b c d ≤ 1/10 → d3 L a b c (d+1) ≤ 3/5 * (d3 L a b c d * d3 L a b c d)

/-- Lemma 1.3 for the pairs (0,1), (0,2), (0,3); the others are the same identity. -/
theorem cross01 (L : Box K) (g : Good L) (a b c d : Nat) :
    d0 L a (b+1) c d ≤ 2 * d0 L a b c d + d1 L (a+1) b c d := by
  have := g.A1 a b c d
  simp only [d0, d1] at *
  grind

theorem cross02 (L : Box K) (g : Good L) (a b c d : Nat) :
    d0 L a b (c+1) d ≤ 2 * d0 L a b c d + d2 L (a+1) b c d := by
  have := g.A2 a b c d
  simp only [d0, d2] at *
  grind

theorem cross03 (L : Box K) (g : Good L) (a b c d : Nat) :
    d0 L a b c (d+1) ≤ 2 * d0 L a b c d + d3 L (a+1) b c d := by
  have := g.A3 a b c d
  simp only [d0, d3] at *
  grind

theorem cross21 (L : Box K) (g : Good L) (a b c d : Nat) :
    d2 L a (b+1) c d ≤ 2 * d2 L a b c d + d1 L a b (c+1) d := by
  have := g.A1 a b c d
  simp only [d1, d2] at *
  grind

theorem cross31 (L : Box K) (g : Good L) (a b c d : Nat) :
    d3 L a (b+1) c d ≤ 2 * d3 L a b c d + d1 L a b c (d+1) := by
  have := g.A1 a b c d
  simp only [d1, d3] at *
  grind

theorem cross32 (L : Box K) (g : Good L) (a b c d : Nat) :
    d3 L a b (c+1) d ≤ 2 * d3 L a b c d + d2 L a b c (d+1) := by
  have := g.A2 a b c d
  simp only [d2, d3] at *
  grind

/-- a bound x <= c e with 0 <= x, squared and multiplied by 3/5 -/
theorem sq_bound {x c e : K} (h0 : 0 ≤ x) (h : x ≤ c * e) :
    3/5 * (x * x) ≤ 3/5 * (c * c) * (e * e) := by
  have := sq_mono h0 h
  grind

/-- The doubling step for direction 0. -/
theorem step0 (L : Box K) (g : Good L) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h0 : d0 L 0 1 1 1 ≤ e) (h1 : d1 L 1 0 1 1 ≤ e) (h2 : d2 L 1 1 0 1 ≤ e) (h3 : d3 L 1 1 1 0 ≤ e) :
    d0 L 1 2 2 2 ≤ 50 * (e * e) := by
  have hee := small_sq he0 he
  have hnn : (0:K) ≤ e * e := OrderedRing.mul_nonneg he0 he0
  -- step 1: brackets of the doubled box, first form
  have s1 : d1 L 1 1 1 1 ≤ 3/5 * (e * e) := by
    have := g.B1 1 0 1 1 (by grind)
    have := sq_mono (g.A1 1 0 1 1) h1
    grind
  have s2 : d2 L 1 1 1 1 ≤ 3/5 * (e * e) := by
    have := g.B2 1 1 0 1 (by grind)
    have := sq_mono (g.A2 1 1 0 1) h2
    grind
  -- step 2
  have t0 : d0 L 0 2 1 1 ≤ 2006/1000 * e := by
    have := cross01 L g 0 1 1 1
    grind
  have t2 : d2 L 1 2 0 1 ≤ 2006/1000 * e := by
    have := cross21 L g 1 1 0 1
    grind
  have t3 : d3 L 1 2 1 0 ≤ 2006/1000 * e := by
    have := cross31 L g 1 1 1 0
    grind
  -- step 3
  have u2 : d2 L 1 2 1 1 ≤ 242/100 * (e * e) := by
    have := g.B2 1 2 0 1 (by grind)
    have := sq_bound (g.A2 1 2 0 1) t2
    grind
  have v0 : d0 L 0 2 2 1 ≤ 404/100 * e := by
    have := cross02 L g 0 2 1 1
    grind
  have v3 : d3 L 1 2 2 0 ≤ 404/100 * e := by
    have := cross32 L g 1 2 1 0
    grind
  -- step 4
  have w3 : d3 L 1 2 2 1 ≤ 98/10 * (e * e) := by
    have := g.B3 1 2 2 0 (by grind)
    have := sq_bound (g.A3 1 2 2 0) v3
    grind
  have x0 : d0 L 0 2 2 2 ≤ 82/10 * e := by
    have := cross03 L g 0 2 2 1
    grind
  -- step 5
  have := g.B0 0 2 2 2 (by grind)
  have := sq_bound (g.A0 0 2 2 2) x0
  grind

/-! Permutations of the axes give the other three directions. -/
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

/-- Doubling step of Theorem 1: all four brackets of the box 2n are at most 50 eps^2. -/
theorem box_step (L : Box K) (g : Good L) (e : K) (he0 : 0 ≤ e) (he : e ≤ 1/100)
    (h0 : d0 L 0 1 1 1 ≤ e) (h1 : d1 L 1 0 1 1 ≤ e) (h2 : d2 L 1 1 0 1 ≤ e) (h3 : d3 L 1 1 1 0 ≤ e) :
    d0 L 1 2 2 2 ≤ 50 * (e * e) ∧ d1 L 2 1 2 2 ≤ 50 * (e * e) ∧
    d2 L 2 2 1 2 ≤ 50 * (e * e) ∧ d3 L 2 2 2 1 ≤ 50 * (e * e) :=
  ⟨step0 L g e he0 he h0 h1 h2 h3,
   step0 (swap01 L) (good01 g) e he0 he h1 h0 h2 h3,
   step0 (swap02 L) (good02 g) e he0 he h2 h1 h0 h3,
   step0 (swap03 L) (good03 g) e he0 he h3 h1 h2 h0⟩

#print axioms box_step

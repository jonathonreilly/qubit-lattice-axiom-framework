import Init

/-!
Finite certificate for row 1843, equations (2)–(7), at β = 88/201.
The same-section Green entries are computed by the returning axial walk
series. The square checks are a second calculation from the matrix radical.
The graph, the Green identities and the Wilson comparison are hand analysis.
See library/gap-strong-edge-astra62.md, sections 2–4.
-/

namespace StrongEdge.Strip438

set_option Elab.async false
set_option maxRecDepth 4096
set_option maxHeartbeats 0
set_option exponentiation.threshold 1024

def D : Nat := 201
def s : Nat := 22
def rootScale : Nat := 100000
def entryScale : Nat := 10000000
def micro : Nat := 1000000

/-- Unreduced signed fractions. Every comparison checks both denominator signs. -/
structure F where
  num : Int
  den : Int

def frac (a b : Nat) : F := ⟨Int.ofNat a, Int.ofNat b⟩
instance (n : Nat) : OfNat F n := ⟨frac n 1⟩
instance : Add F := ⟨fun a b => ⟨a.num * b.den + b.num * a.den, a.den * b.den⟩⟩
instance : Sub F := ⟨fun a b => ⟨a.num * b.den - b.num * a.den, a.den * b.den⟩⟩
instance : Mul F := ⟨fun a b => ⟨a.num * b.num, a.den * b.den⟩⟩
instance : Div F := ⟨fun a b => ⟨a.num * b.den, a.den * b.num⟩⟩

abbrev below (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den < b.num * a.den
abbrev atMost (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den ≤ b.num * a.den
abbrev same (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den = b.num * a.den

def beta := frac 88 201
def x := frac s D
def shortWeight := frac 333 250
def q := frac 999945 micro

/- Eliminate the two outer equations in (4). The normal equation becomes
   zN = drive + feedback * zN. Its finite geometric sum and exact remainder
   also fix the solution independently of the three printed fractions. -/
def denomZ := (D - 5 * s) * (D - 2 * s)
def drive := frac s denomZ * (frac (D - 2 * s) 1 + frac (2 * s) 1 * shortWeight)
def feedback := frac (12 * s * s) denomZ
def zN := drive / (1 - feedback)
def zM := frac s (D - 2 * s) * (shortWeight + 8 * zN)
def zO := frac s (D - 2 * s) * (shortWeight + 4 * zN)

/-- Numerator of the first k+1 terms of the geometric sum, denominator b^k. -/
def geomNum (a b : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => b ^ (k + 1) + a * geomNum a b k

def zPartial := drive * frac (geomNum (12 * s * s) denomZ 31) (denomZ ^ 31)
def zRest := frac ((12 * s * s) ^ 32) (denomZ ^ 32) * zN

abbrev ZChecks :=
  same x (beta / 4) ∧ below 0 feedback ∧ below feedback 1 ∧
  same zN (frac 592922 1059875) ∧ same zM (frac 135412849 166400375) ∧
  same zO (frac 83235713 166400375) ∧
  same ((1 - 5 * x) * zN) (x * (1 + zM + zO)) ∧
  same ((1 - 2 * x) * zM) (x * (shortWeight + 8 * zN)) ∧
  same ((1 - 2 * x) * zO) (x * (shortWeight + 4 * zN)) ∧
  same zN (zPartial + zRest) ∧ below 0 zRest ∧ below zRest (frac 1 (10 ^ 12))

theorem z_checked : ZChecks := by decide +kernel

/- Write a section operator as c I + t T, where T² = h T + j I.
   In the rational basis T has rows (h,j) and (1,0). Thus the two
   diagonal entries are c+h*t and c, and the coefficient e is t.
   For a scalar mode use only c. -/
structure Poly where
  c : Nat
  t : Nat

structure Mode where
  h : Nat
  j : Nat
  u : Poly
  den : Nat

/-- R = (I-xT)⁻¹ = D U / den. -/
def block (h j : Nat) : Mode :=
  ⟨h, j, ⟨D - h * s, s⟩, D * (D - h * s) - j * s * s⟩

/-- Here b = D - λs, positive also for the negative scalar modes. -/
def scalar (b : Nat) : Mode := ⟨0, 0, ⟨1, 0⟩, b⟩
def evenMode := block 3 12
def oddMode := block 1 4
def bZero := D
def bOne := D - s
def bNegOne := D + s
def bNegThree := D + 3 * s

/-- Both coefficients of (D I - s T) U = den I. -/
abbrev BlockInverse (m : Mode) :=
  D * m.u.c = m.den + s * m.j * m.u.t ∧ D * m.u.t = s * (m.u.c + m.h * m.u.t)

def plus (a b : Poly) : Poly := ⟨a.c + b.c, a.t + b.t⟩
def scale (k : Nat) (a : Poly) : Poly := ⟨k * a.c, k * a.t⟩
def times (m : Mode) (a b : Poly) : Poly :=
  ⟨a.c * b.c + m.j * a.t * b.t, a.c * b.t + a.t * b.c + m.h * a.t * b.t⟩

def fac : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fac n

/-- C(2n,n) = centralTop n / n!, by the consecutive coefficient ratio. -/
def centralTop : Nat → Nat
  | 0 => 1
  | n + 1 => (4 * n + 2) * centralTop n

def central (n : Nat) := centralTop n / fac n

theorem central_majorant (n : Nat) : centralTop n ≤ 4 ^ n * fac n := by
  induction n with
  | zero => decide +kernel
  | succ n ih =>
    change (4 * n + 2) * centralTop n ≤ 4 ^ (n + 1) * ((n + 1) * fac n)
    rw [Nat.pow_succ]
    calc
      _ ≤ (4 * (n + 1)) * (4 ^ n * fac n) := Nat.mul_le_mul (by omega) ih
      _ = _ := by ac_rfl

/-- (s² U²) raised to the power 2^level. -/
def stepPower (m : Mode) : Nat → Poly
  | 0 => scale (s * s) (times m m.u m.u)
  | k + 1 =>
    let a := stepPower m k
    times m a a

/-- Binary evaluation of consecutive coefficients starting at 'first'.
    A length-L chunk has denominator den^(2*(L-1)). Joining two
    length-L halves shifts the upper half by L powers of s² U². -/
def chunk (m : Mode) : Nat → Nat → Poly
  | 0, first => ⟨central first, 0⟩
  | k + 1, first =>
    let len := 2 ^ k
    plus (scale (m.den ^ (2 * len)) (chunk m k first))
         (times m (stepPower m k) (chunk m k (first + len)))

def depth : Nat := 5
def terms : Nat := 2 ^ depth
def partialNum (m : Mode) := scale D (times m m.u (chunk m depth 0))
def partialDen (m : Mode) := m.den ^ (2 * terms - 1)

/-- U(4,1) ≤ cap*(4,1), with the rational basis used above. -/
def cap (m : Mode) : Nat :=
  max ((4 * (m.u.c + m.h * m.u.t) + m.j * m.u.t + 3) / 4) (4 * m.u.t + m.u.c)

abbrev Majorant (m : Mode) :=
  0 < m.den ∧
  4 * (m.u.c + m.h * m.u.t) + m.j * m.u.t ≤ 4 * cap m ∧
  4 * m.u.t + m.u.c ≤ cap m ∧
  D * cap m ≤ 3 * m.den ∧ 4 * (3 * (s * cap m) ^ 2) ≤ m.den ^ 2

/-- Uⁿ applied to the positive weight vector. -/
def weightOrbit (m : Mode) : Nat → Nat × Nat
  | 0 => (4, 1)
  | n + 1 =>
    let w := weightOrbit m n
    ((m.u.c + m.h * m.u.t) * w.1 + (m.j * m.u.t) * w.2, m.u.t * w.1 + m.u.c * w.2)

private theorem boundedRow {a b u v c k : Nat} (hr : 4 * a + b ≤ c)
    (hu : u ≤ 4 * k) (hv : v ≤ k) : a * u + b * v ≤ c * k := by
  calc
    a * u + b * v ≤ a * (4 * k) + b * k :=
      Nat.add_le_add (Nat.mul_le_mul_left a hu) (Nat.mul_le_mul_left b hv)
    _ = (4 * a + b) * k := by rw [Nat.add_mul] <;> ac_rfl
    _ ≤ c * k := Nat.mul_le_mul_right k hr

theorem orbit_bound (m : Mode) (h : Majorant m) (n : Nat) :
    (weightOrbit m n).1 ≤ 4 * cap m ^ n ∧ (weightOrbit m n).2 ≤ cap m ^ n := by
  induction n with
  | zero => exact ⟨Nat.le_refl 4, Nat.le_refl 1⟩
  | succ n ih =>
    constructor
    · calc
        (weightOrbit m (n + 1)).1 ≤ (4 * cap m) * cap m ^ n := boundedRow h.2.1 ih.1 ih.2
        _ = 4 * cap m ^ (n + 1) := by rw [Nat.pow_succ] <;> ac_rfl
    · calc
        (weightOrbit m (n + 1)).2 ≤ cap m * cap m ^ n := boundedRow h.2.2.1 ih.1 ih.2
        _ = cap m ^ (n + 1) := by rw [Nat.pow_succ] <;> ac_rfl

private theorem powOrder {a b : Nat} (h : a ≤ b) (n : Nat) : a ^ n ≤ b ^ n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ n ih => simpa only [Nat.pow_succ] using Nat.mul_le_mul ih h

private theorem powProduct (a b n : Nat) : (a * b) ^ n = a ^ n * b ^ n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [Nat.pow_succ, ih] <;> ac_rfl

/-- After clearing denominators, the nth norm majorant is at most 3/3ⁿ.
    The factor 3ⁿ from that comparison is on the left. -/
abbrev ReturnTermBound (m : Mode) (n : Nat) :=
  (D * cap m) * (centralTop n * (3 * (s * cap m) ^ 2) ^ n) ≤
    (3 * m.den) * (fac n * (m.den ^ 2) ^ n)

theorem return_term_bound (m : Mode) (h : Majorant m) (n : Nat) : ReturnTermBound m n := by
  apply Nat.mul_le_mul h.2.2.2.1
  calc
    centralTop n * (3 * (s * cap m) ^ 2) ^ n ≤ (4 ^ n * fac n) * (3 * (s * cap m) ^ 2) ^ n :=
      Nat.mul_le_mul_right _ (central_majorant n)
    _ = fac n * (4 * (3 * (s * cap m) ^ 2)) ^ n := by
      rw [powProduct 4 (3 * (s * cap m) ^ 2) n] <;> ac_rfl
    _ ≤ fac n * (m.den ^ 2) ^ n := Nat.mul_le_mul_left _ (powOrder h.2.2.2.2 n)

/-- Each omitted term in the weighted norm is at most 3*(1/3)^n.
    geomThree k is the numerator used to sum any k consecutive powers. -/
def geomThree : Nat → Nat
  | 0 => 0
  | k + 1 => 1 + 3 * geomThree k

theorem geom_three_exact (k : Nat) : 2 * geomThree k + 1 = 3 ^ k := by
  induction k with
  | zero => decide +kernel
  | succ k ih =>
    change 2 * (1 + 3 * geomThree k) + 1 = 3 ^ (k + 1)
    rw [Nat.pow_succ, ← ih] <;> omega

def tailDen : Nat := 2 * 3 ^ terms
def returnTail := frac 9 tailDen

/-- The sum of k geometric majorants after the cut is
    9*geomThree k / (3^terms * 3^k). Cross multiplication leaves a
    strictly positive gap, independent of the number of further terms. -/
theorem tail_gap (k : Nat) :
    tailDen * (9 * geomThree k) + 9 * 3 ^ terms = 9 * (3 ^ terms * 3 ^ k) := by
  calc
    _ = (9 * 3 ^ terms) * (2 * geomThree k + 1) := by
      unfold tailDen
      rw [Nat.mul_add, Nat.mul_one] <;> ac_rfl
    _ = _ := by rw [geom_three_exact] <;> ac_rfl

abbrev CoefficientChecks :=
  (List.range terms).all (fun i => decide (0 < fac i ∧ central i * fac i = centralTop i ∧
    central i * fac i * fac i = fac (2 * i))) = true ∧
  terms = 32 ∧ below returnTail (frac 1 (10 ^ 14))

theorem coefficients_checked : CoefficientChecks := by decide +kernel

structure Digits where
  a : Nat
  d : Nat
  e : Nat
  deriving DecidableEq

def integerParts (m : Mode) : Digits :=
  let p := partialNum m
  let digit := fun n => entryScale * n / partialDen m
  ⟨digit (p.c + m.h * p.t), digit p.c, digit p.t⟩

/-- Test i/S < num/den and num/den + tail < (i+1)/S. -/
abbrev InWalkCell (num den i : Nat) :=
  0 < den ∧ i * den < entryScale * num ∧
  entryScale * (num * tailDen + 9 * den) < (i + 1) * den * tailDen

/-- On any common denominator den*tailDen*k, add any rational remainder
    between zero and 9/tailDen. The completed value stays in the same cell. -/
abbrev CompletedCell (num den i k err : Nat) :=
  i * (den * tailDen * k) < entryScale * (num * tailDen * k + err) ∧
  entryScale * (num * tailDen * k + err) < (i + 1) * (den * tailDen * k)

theorem completion_in_cell {num den i k err : Nat} (h : InWalkCell num den i)
    (hk : 0 < k) (he : err ≤ 9 * den * k) : CompletedCell num den i k err := by
  have hp : 0 < tailDen * k := Nat.mul_pos (by decide +kernel) hk
  constructor
  · calc
      i * (den * tailDen * k) = (tailDen * k) * (i * den) := by ac_rfl
      _ < (tailDen * k) * (entryScale * num) := Nat.mul_lt_mul_of_pos_left h.2.1 hp
      _ = entryScale * (num * tailDen * k) := by ac_rfl
      _ ≤ entryScale * (num * tailDen * k + err) := Nat.mul_le_mul_left _ (by omega)
  · calc
      entryScale * (num * tailDen * k + err)
          ≤ entryScale * (num * tailDen * k + 9 * den * k) :=
        Nat.mul_le_mul_left _ (Nat.add_le_add (Nat.le_refl _) he)
      _ = entryScale * ((num * tailDen + 9 * den) * k) := by
        rw [Nat.add_mul (num * tailDen) (9 * den) k]
      _ = k * (entryScale * (num * tailDen + 9 * den)) := by ac_rfl
      _ < k * ((i + 1) * den * tailDen) := Nat.mul_lt_mul_of_pos_left h.2.2 hk
      _ = (i + 1) * (den * tailDen * k) := by ac_rfl

abbrev BlockCells (m : Mode) (v : Digits) :=
  Majorant m ∧ integerParts m = v ∧ BlockInverse m ∧
  InWalkCell ((partialNum m).c + m.h * (partialNum m).t) (partialDen m) v.a ∧
  InWalkCell (partialNum m).c (partialDen m) v.d ∧
  InWalkCell (partialNum m).t (partialDen m) v.e

abbrev ScalarCell (b i : Nat) :=
  Majorant (scalar b) ∧ (integerParts (scalar b)).d = i ∧
  InWalkCell (partialNum (scalar b)).c (partialDen (scalar b)) i

def evenDigits : Digits := ⟨21775625, 14016271, 2586451⟩
def oddDigits : Digits := ⟨12355157, 10925727, 1429429⟩
def g0Digit : Nat := 10248568
def g1Digit : Nat := 11584485
def gm1Digit : Nat := 9194199
def gm3Digit : Nat := 7632440

theorem even_walk : BlockCells evenMode evenDigits := by decide +kernel
theorem odd_walk : BlockCells oddMode oddDigits := by decide +kernel
theorem zero_walk : ScalarCell bZero g0Digit := by decide +kernel
theorem one_walk : ScalarCell bOne g1Digit := by decide +kernel
theorem neg_one_walk : ScalarCell bNegOne gm1Digit := by decide +kernel
theorem neg_three_walk : ScalarCell bNegThree gm3Digit := by decide +kernel

/- Square checks of the hand evaluation. A positive difference is given by
   an addition identity, so truncated natural subtraction cannot pass a test. -/
def blockA (m : Mode) := (D - m.h * s) ^ 2 + (m.j - 4) * s ^ 2
def blockB (m : Mode) := D ^ 2 + (m.j - 4) * s ^ 2
def blockC (m : Mode) := s * (2 * D - m.h * s)

structure Roots where
  a0 : Nat
  b0 : Nat
  c0 : Nat
  hSq : Nat
  u : Nat
  v : Nat
  hLowRem : Nat
  hHighRem : Nat
  jLowRem : Nat
  jHighRem : Nat

def evenRoots : Roots :=
  ⟨22097, 44273, 7392, 322600513, 1796108329, 31983146,
   496827759, 3095388900, 37742684, 26023609⟩
def oddRoots : Roots :=
  ⟨32041, 40401, 8360, 1014930041, 3185796668, 36899584,
   160097776, 6211495561, 34226944, 39372225⟩

abbrev difference (big small remn : Nat) := big = small + remn ∧ 0 < remn

/-- u/S < H < (u+1)/S and v/S < J < (v+1)/S, checked at both ends. -/
abbrev RootSquares (m : Mode) (r : Roots) :=
  m.h * s < D ∧ 4 ≤ m.j ∧ 0 < r.u ∧ 0 < r.v ∧
  blockA m = r.a0 ∧ blockB m = r.b0 ∧ blockC m = r.c0 ∧
  r.a0 * r.b0 = r.hSq + m.j * r.c0 ^ 2 ∧
  difference (rootScale ^ 2 * r.hSq) (r.u ^ 2) r.hLowRem ∧
  difference ((r.u + 1) ^ 2) (rootScale ^ 2 * r.hSq) r.hHighRem ∧
  difference (rootScale ^ 2 * (r.a0 + r.b0) + 2 * rootScale * r.u) (r.v ^ 2) r.jLowRem ∧
  difference ((r.v + 1) ^ 2) (rootScale ^ 2 * (r.a0 + r.b0) + 2 * rootScale * (r.u + 1)) r.jHighRem

abbrev RadicalCell (r : Roots) (i nLo nHi : Nat) :=
  below (frac i entryScale) (frac (D * rootScale * nLo) ((r.u + 1) * (r.v + 1))) ∧
  nLo ≤ nHi ∧
  below (frac (D * rootScale * nHi) (r.u * r.v)) (frac (i + 1) entryScale)

abbrev BlockRadical (m : Mode) (r : Roots) (v : Digits) :=
  RootSquares m r ∧
  RadicalCell r v.a (r.b0 * rootScale + r.u) (r.b0 * rootScale + r.u + 1) ∧
  RadicalCell r v.d (r.a0 * rootScale + r.u) (r.a0 * rootScale + r.u + 1) ∧
  RadicalCell r v.e (r.c0 * rootScale) (r.c0 * rootScale)

abbrev ScalarSquare (b n i : Nat) :=
  b ^ 2 = n + 4 * s ^ 2 ∧ 0 < n ∧ i ^ 2 * n < (D * entryScale) ^ 2 ∧
  (D * entryScale) ^ 2 < (i + 1) ^ 2 * n

theorem even_radical : BlockRadical evenMode evenRoots evenDigits := by decide +kernel
theorem odd_radical : BlockRadical oddMode oddRoots oddDigits := by decide +kernel
theorem scalar_squares :
    ScalarSquare bZero 38465 g0Digit ∧ ScalarSquare bOne 30105 g1Digit ∧
    ScalarSquare bNegOne 47793 gm1Digit ∧ ScalarSquare bNegThree 69353 gm3Digit := by
  decide +kernel

/- Exact endpoint arithmetic in (5)–(7). Multiplication uses nonnegative
   intervals. Division also requires a strictly positive lower divisor.
   'ok' carries each such check from the leaves to the requested bounds. -/
structure Band where
  lo : F
  hi : F
  ok : Bool

def closed (a b : F) : Band := ⟨a, b, decide (atMost a b)⟩
def point (a : F) := closed a a
def cell (i : Nat) := closed (frac i entryScale) (frac (i + 1) entryScale)
instance (n : Nat) : OfNat Band n := ⟨point (frac n 1)⟩
instance : Add Band := ⟨fun a b => ⟨a.lo + b.lo, a.hi + b.hi, a.ok && b.ok⟩⟩
instance : Sub Band := ⟨fun a b => ⟨a.lo - b.hi, a.hi - b.lo, a.ok && b.ok⟩⟩
instance : Mul Band := ⟨fun a b =>
  ⟨a.lo * b.lo, a.hi * b.hi, a.ok && b.ok && decide (atMost 0 a.lo ∧ atMost 0 b.lo)⟩⟩
instance : Div Band := ⟨fun a b =>
  ⟨a.lo / b.hi, a.hi / b.lo, a.ok && b.ok && decide (atMost 0 a.lo ∧ below 0 b.lo)⟩⟩

abbrev valid (b : Band) := b.ok = true ∧ atMost b.lo b.hi
abbrev upper (b : Band) (cutoff : F) := valid b ∧ below b.hi cutoff
abbrev lower (b : Band) (cutoff : F) := valid b ∧ below cutoff b.lo

structure GreenDigits where
  evenBlock : Digits
  oddBlock : Digits
  zero : Nat
  one : Nat
  negOne : Nat
  negThree : Nat

def fromWalks : GreenDigits :=
  ⟨integerParts evenMode, integerParts oddMode, (integerParts (scalar bZero)).d,
   (integerParts (scalar bOne)).d, (integerParts (scalar bNegOne)).d,
   (integerParts (scalar bNegThree)).d⟩
def printed : GreenDigits := ⟨evenDigits, oddDigits, g0Digit, g1Digit, gm1Digit, gm3Digit⟩

theorem recovered_digits : fromWalks = printed := by
  simp only [fromWalks, printed, even_walk.2.1, odd_walk.2.1, zero_walk.2.1,
    one_walk.2.1, neg_one_walk.2.1, neg_three_walk.2.1]

structure Pins (α : Type) where
  zn : α
  zo : α
  nn : α
  perp : α
  crossRow : α
  oo : α
  no : α

/-- Project the modes, then kill the middle rung by one Schur complement. -/
def firstPin (v : GreenDigits) : Pins Band :=
  let ap := cell v.evenBlock.a
  let dp := cell v.evenBlock.d
  let ep := cell v.evenBlock.e
  let am := cell v.oddBlock.a
  let dm := cell v.oddBlock.d
  let em := cell v.oddBlock.e
  let g0 := cell v.zero
  let g1 := cell v.one
  let gm := cell v.negOne
  let g3 := cell v.negThree
  let m := (2 * dp + g0) / 3
  let t := (dp - g0) / 3
  let normPin := ep * ep / m
  let nn := (ap + am + 2 * (g1 + gm) + gm + g3) / 8
  let perp := (ap + am - gm - g3) / 8
  let crossRow := (ap - am + 2 * (g1 - gm) + gm - g3) / 8
  let oo := ((dp + 2 * g0) / 3 + dm) / 2
  let no := (ep + em) / 2
  ⟨point zN - ep * point zM / m, point zO - t * point zM / m,
   nn - normPin, perp - normPin, crossRow - normPin, oo - t * t / m, no - ep * t / m⟩

def pinLimits : Pins F :=
  ⟨frac 394479 micro, frac 420119 micro, frac 1104010 micro, frac 163875 micro,
   frac 144609 micro, frac 1109150 micro, frac 175337 micro⟩

abbrev SevenBounds (v : GreenDigits) :=
  upper (firstPin v).zn pinLimits.zn ∧ lower (firstPin v).zo pinLimits.zo ∧
  upper (firstPin v).nn pinLimits.nn ∧ lower (firstPin v).perp pinLimits.perp ∧
  lower (firstPin v).crossRow pinLimits.crossRow ∧ upper (firstPin v).oo pinLimits.oo ∧
  lower (firstPin v).no pinLimits.no

theorem seven_bounds : SevenBounds fromWalks := by
  rw [recovered_digits]
  decide +kernel

structure Costs (α : Type) where
  p : α
  k : α
  o : α

/-- The same three expressions apply to intervals and to the seven one-sided cutoffs. -/
def secondPin {α : Type} [OfNat α 1] [Sub α] [Mul α] [Div α] (g : Pins α) : Costs α :=
  ⟨g.zn * (1 - g.perp / g.nn), g.zn * (1 - g.crossRow / g.nn), g.zn - g.zo * g.no / g.oo⟩

def costLimits : Costs F := ⟨frac 335925 micro, frac 342809 micro, frac 328066 micro⟩

/-- Check the actual propagated intervals, the substitution of the seven rounded
    bounds, and the last rounding in each line of (6). -/
abbrev CostBounds (v : GreenDigits) :=
  upper (secondPin (firstPin v)).p (secondPin pinLimits).p ∧
  upper (secondPin (firstPin v)).k (secondPin pinLimits).k ∧
  upper (secondPin (firstPin v)).o (secondPin pinLimits).o ∧
  below (secondPin pinLimits).p costLimits.p ∧ below (secondPin pinLimits).k costLimits.k ∧
  below (secondPin pinLimits).o costLimits.o

theorem cost_bounds : CostBounds fromWalks := by
  rw [recovered_digits]
  decide +kernel

/- A finite circle agrees with the line through walk length 239 by the
   strip argument. Bound the first 240 steps by 8x per step. Use 9x
   per step thereafter and L ≤ 3/2 at the start. -/
def middleWeight := frac 3 2
def middleLoad := (8 + 2 * middleWeight) / middleWeight
def outerLoad : F := 4 + 2
def normalLoad := middleWeight + 1 + 1 + 2 + 2
def axialLoad := (8 + 2 + 2 * middleWeight) / middleWeight

abbrev LocalWeights :=
  same middleLoad (frac 22 3) ∧ same outerLoad 6 ∧ same normalLoad (frac 15 2) ∧
  atMost middleLoad 8 ∧ atMost outerLoad 8 ∧ atMost normalLoad 8 ∧
  atMost (middleLoad + 1) 9 ∧ atMost (outerLoad + middleWeight) 9 ∧
  atMost (normalLoad + middleWeight) 9 ∧ same axialLoad (frac 26 3) ∧ atMost axialLoad 9 ∧
  atMost shortWeight (frac 4 3) ∧ same (x * frac 4 3 / (1 - 8 * x)) (frac 88 75)

theorem local_weights : LocalWeights := by decide +kernel

def axialPrice := x * frac 4 3 * frac 3 2 / (1 - 8 * x)
def cutoff : Nat := 240
def circleTail := 16 * x / (1 - 9 * x) * frac 3 2 * frac ((8 * s) ^ cutoff) (D ^ cutoff)
def eventTail := frac 176 (2 ^ 40)
def rowTail := 4 * eventTail

abbrev CircleChecks :=
  same (9 * x) (frac 66 67) ∧ below (9 * x) 1 ∧ below (8 * x) (frac 8 9) ∧
  same axialPrice (frac 44 25) ∧ below axialPrice 2 ∧
  same (16 * x / (1 - 9 * x)) (frac 352 3) ∧
  2 * cutoff + 2 < 512 ∧ 2 * 8 ^ 6 < 9 ^ 6 ∧
  2 ^ 40 * 8 ^ cutoff < 9 ^ cutoff ∧ below circleTail eventTail ∧
  below rowTail (frac 1 (10 ^ 8))

theorem circle_tail_checked : CircleChecks := by decide +kernel

structure Rows where
  normal : F
  short : F
  axial : F

/-- Add the tail once per event, before dividing by the directional budget. -/
def rowRatios (c : Costs F) (ax extra : F) : Rows :=
  ⟨2 * (c.p + extra) + (c.o + extra),
   (8 * (c.o + extra) + 4 * (c.k + extra)) / (3 * shortWeight),
   10 * (ax + extra) / (2 * 16)⟩

def bulk := rowRatios costLimits 2 0
abbrev AllBelow (r : Rows) (bound : F) :=
  below r.normal bound ∧ below r.short bound ∧ below r.axial bound

abbrev RoundedRows :=
  same bulk.normal (frac 999916 micro) ∧
  same (8 * costLimits.o + 4 * costLimits.k) (frac 3995764 micro) ∧
  same (3 * shortWeight) (frac 999 250) ∧ same bulk.short (frac 998941 999000) ∧
  same bulk.axial (frac 5 8) ∧ AllBelow bulk (frac 999942 micro) ∧
  atMost (2 + 1) 4 ∧ atMost (12 / (3 * shortWeight)) 4 ∧ atMost (10 / (2 * 16)) 4 ∧
  below (bulk.normal + rowTail) q ∧ below (bulk.short + rowTail) q ∧
  below (bulk.axial + rowTail) q ∧ AllBelow (rowRatios costLimits 2 eventTail) q ∧
  same (rowRatios costLimits 2 eventTail).normal (frac 1073651630202409 1073741824000000) ∧
  same (rowRatios costLimits 2 eventTail).short (frac 1072604731924009 1072668082176000) ∧
  same (rowRatios costLimits 2 eventTail).axial (frac 687194767415 1099511627776)

theorem rounded_rows : RoundedRows := by decide +kernel

def upperCosts (v : GreenDigits) : Costs F :=
  let c := secondPin (firstPin v)
  ⟨c.p.hi, c.k.hi, c.o.hi⟩

/-- Direct route from the walk cells to each cost and each finite-circle row. -/
abbrev StripBounds (v : GreenDigits) :=
  upper (secondPin (firstPin v)).p costLimits.p ∧
  upper (secondPin (firstPin v)).k costLimits.k ∧
  upper (secondPin (firstPin v)).o costLimits.o ∧
  AllBelow (rowRatios (upperCosts v) axialPrice circleTail) q

theorem strip_bounds : StripBounds fromWalks := by
  rw [recovered_digits]
  decide +kernel

/-- Rational constants used after (2) in the orientation and tilt estimates. -/
def theta := frac 19999 20000
def eta := frac 1 150
def y := 3 * eta / 2
abbrev TiltNumbers :=
  below q theta ∧ below (frac 5 micro) (1 - q / theta) ∧
  below (16 + shortWeight + 1 + 1) 20 ∧ same y (frac 1 100) ∧
  same theta (1 - y * y / 2) ∧ below (frac 1 (5 * 10 ^ 8)) (5 * y * y * y * y / 24) ∧
  4 * 2 * 4000000 * (5 * 10 ^ 8) < 2 ^ 54

theorem tilt_numbers : TiltNumbers := by decide +kernel

/-- All finite inputs, including the tail premises and the analytic formula's
    independent square brackets. There is no parameter for a presumed cost. -/
structure NumericalCore : Prop where
  stationary : ZChecks
  coefficients : CoefficientChecks
  centralBound : ∀ n, centralTop n ≤ 4 ^ n * fac n
  sectionWeights : ∀ m, Majorant m → ∀ n,
    (weightOrbit m n).1 ≤ 4 * cap m ^ n ∧ (weightOrbit m n).2 ≤ cap m ^ n
  termBounds : ∀ m, Majorant m → ∀ n, ReturnTermBound m n
  geometricSum : ∀ k, 2 * geomThree k + 1 = 3 ^ k
  omittedTail : ∀ k, tailDen * (9 * geomThree k) + 9 * 3 ^ terms = 9 * (3 ^ terms * 3 ^ k)
  completion : ∀ {num den i k err}, InWalkCell num den i → 0 < k → err ≤ 9 * den * k →
    CompletedCell num den i k err
  evenSeries : BlockCells evenMode evenDigits
  oddSeries : BlockCells oddMode oddDigits
  zeroSeries : ScalarCell bZero g0Digit
  oneSeries : ScalarCell bOne g1Digit
  negOneSeries : ScalarCell bNegOne gm1Digit
  negThreeSeries : ScalarCell bNegThree gm3Digit
  evenSquares : BlockRadical evenMode evenRoots evenDigits
  oddSquares : BlockRadical oddMode oddRoots oddDigits
  scalarSquares : ScalarSquare bZero 38465 g0Digit ∧ ScalarSquare bOne 30105 g1Digit ∧
    ScalarSquare bNegOne 47793 gm1Digit ∧ ScalarSquare bNegThree 69353 gm3Digit
  digits : fromWalks = printed
  firstPinBounds : SevenBounds fromWalks
  secondPinBounds : CostBounds fromWalks
  localWeights : LocalWeights
  circle : CircleChecks
  roundedRows : RoundedRows
  finiteRows : StripBounds fromWalks
  tilt : TiltNumbers

theorem stripEdge438 : NumericalCore where
  stationary := z_checked
  coefficients := coefficients_checked
  centralBound := central_majorant
  sectionWeights := orbit_bound
  termBounds := return_term_bound
  geometricSum := geom_three_exact
  omittedTail := tail_gap
  completion := completion_in_cell
  evenSeries := even_walk
  oddSeries := odd_walk
  zeroSeries := zero_walk
  oneSeries := one_walk
  negOneSeries := neg_one_walk
  negThreeSeries := neg_three_walk
  evenSquares := even_radical
  oddSquares := odd_radical
  scalarSquares := scalar_squares
  digits := recovered_digits
  firstPinBounds := seven_bounds
  secondPinBounds := cost_bounds
  localWeights := local_weights
  circle := circle_tail_checked
  roundedRows := rounded_rows
  finiteRows := strip_bounds
  tilt := tilt_numbers

end StrongEdge.Strip438

#print axioms StrongEdge.Strip438.stripEdge438

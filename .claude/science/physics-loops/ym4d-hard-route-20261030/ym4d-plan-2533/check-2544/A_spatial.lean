import Std
/-! Row 2544, own kernel encoding, part A: INPUT (2)-(3), (6), (8)-(10), and the test's failure at the
radiation reading. Statements hold over any linearly ordered field, with all quantifiers shown.
Nothing here asserts a continuum, action or November statement. -/
set_option autoImplicit false
namespace Check2544
open Lean.Grind Std

def fac : Nat → Nat | 0 => 1 | n+1 => (n+1) * fac n
/-- `I_{6+2n} = (-1)^n odd7 n ((1/t)d/dt)^n I_6` for the radial moments `I_k = ∫ p^k e^{-tE}/E dp`. -/
def odd7 : Nat → Nat | 0 => 1 | n+1 => (2*n+7) * odd7 n

/-- All orders of INPUT (3), first identity: the weighted-ball coefficient `15/((2n+1)!(2n+3)(2n+5))` times
the moment factor `odd7 n` is `1/(2^n n!)`, the Taylor coefficient of `C(sqrt(t^2+r^2))` in `r^2/2` along `(1/t)d/dt`. -/
theorem weightedAverage (n : Nat) :
    15 * 2^n * fac n * odd7 n = fac (2*n+1) * ((2*n+3)*(2*n+5)) := by
  induction n with
  | zero => decide
  | succ n ih =>
    have e : fac (2*(n+1)+1) = (2*n+3)*((2*n+2)*fac (2*n+1)) := rfl
    have e1 : fac (n+1) = (n+1)*fac n := rfl
    have e2 : odd7 (n+1) = (2*n+7)*odd7 n := rfl
    rw [e, e1, e2, Nat.pow_succ]
    generalize fac (2*n+1) = F at *
    generalize fac n = f at *
    generalize odd7 n = o at *
    generalize 2^n = p at *
    have h := congrArg (fun z => z * (2*(n+1)*(2*n+7))) ih
    grind
#print axioms weightedAverage

section Field
variable {R : Type} [Field R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

/-- `U = D + r D'/5`, `P = U + r U'/3` on the power `r^{2n}`: the operator used for INPUT (13), the
ball/sphere coefficients, and the value 7/3 at `n=1`. -/
theorem averageOperators (n : R) :
    (1 + 2*n/5)*(1 + 2*n/3) = 1 + 4/3*n + 4/15*(n*(n-1)) ∧
    15*(1 + 2*n/5) = 3*(2*n+5) ∧ ((1:R)+2/5)*(1+2/3) = 7/3 := by
  refine ⟨?_, ?_, ?_⟩ <;> grind
#print axioms averageOperators

/-- INPUT (2), second reading: `r D' = (r^2/w) C'(w)/C(t)` at `r^2 = 3t^2`, `w = 2t`, `g = -w C'(w)/C(w)`. -/
theorem uniformReading (t Ct Cw C' g : R) (ht : t ≠ 0) (hC : Ct ≠ 0) (hg : g*Cw = -(2*t)*C') :
    Cw/Ct + (3*t^2/(2*t))*C'/Ct/5 = Cw/Ct*(1 - 3/20*g) := by
  grind
#print axioms uniformReading

/-- INPUT (6), lower half by another route: `r = K_2/K_3` solves `r' = r^2 + 5r/x - 1`;
`1-5/(2x)` has slope above the right side by `35/(4x^2)`. -/
theorem riccatiBarrier (x : R) (hx : 0 < x) :
    5/(2*x^2) - ((1-5/(2*x))^2 + 5/x*(1-5/(2*x)) - 1) = 35/(4*x^2) := by
  have : x ≠ 0 := by grind
  grind
#print axioms riccatiBarrier

/-- INPUT line 138: the one-orbit gain. -/
theorem orbitGain (x h d1 d2 : R) (h1 : d1 ≤ x + 6*h) (h2 : 2*x + 7/2*h ≤ d2) :
    d1 - 17/2*h ≤ d2 - d1 := by grind
#print axioms orbitGain

structure Pt (R : Type) where (w y A B : R)
def tot (f : Pt R → R) : List (Pt R) → R | [] => 0 | p::ps => f p + tot f ps

/-- INPUT (8): integrating a majorant `p = c0+c1 y+c2 A` over any finite law. -/
theorem majorant (c0 c1 c2 : R) (law : List (Pt R)) (hw : ∀ p ∈ law, 0 ≤ p.w)
    (hB : ∀ p ∈ law, p.B ≤ c0 + c1*p.y + c2*p.A) :
    tot (fun p => p.w*p.B) law ≤
      c0*tot (fun p => p.w) law + c1*tot (fun p => p.w*p.y) law + c2*tot (fun p => p.w*p.A) law := by
  induction law with
  | nil => simp only [tot]; grind
  | cons p ps ih =>
    have := ih (fun q hq => hw q (List.mem_cons_of_mem _ hq)) (fun q hq => hB q (List.mem_cons_of_mem _ hq))
    have h1 := OrderedRing.mul_le_mul_of_nonneg_left (hB p List.mem_cons_self) (hw p List.mem_cons_self)
    simp only [tot]; grind
#print axioms majorant

/-- INPUT (8): value of the interpolant at the two prescribed moments. -/
theorem contactValue (c0 c1 c2 q k Ak Bk : R) (h6 : c0 + c1*6 + c2*64 = 1/64) (hk : c0 + c1*k + c2*Ak = Bk) :
    c0 + c1*((1-q)*6+q*k) + c2*((1-q)*64+q*Ak) = (1-q)/64 + q*Bk := by grind
#print axioms contactValue

/-- INPUT line 120: sign of `B - p` from the four- and three-column determinants, for any four rows. -/
theorem interpolationSign (det3 det4 B p : R) (h3 : 0 < det3) (h4 : det4 < 0) (e : det4 = (B-p)*det3) : B < p := by
  false_or_by_contra
  have := OrderedRing.mul_nonneg (show 0 ≤ B-p by grind) (show 0 ≤ det3 by grind)
  grind
#print axioms interpolationSign

/-- INPUT (9) and line 146: the one-step bound from `(aB(k))^2 ≤ 1/8` and `a(1-q) ≤ 16`. -/
theorem oneStep (a q Bk : R) (ha : 0 < a) (hB : 0 ≤ Bk) (hq : q ≤ 1)
    (hq' : a*(1-q) ≤ 16) (horb : (a*Bk)^2 ≤ 1/8) : a*((1-q)/64 + q*Bk) < 3/4 := by
  have h0 : 0 ≤ a*Bk := OrderedRing.mul_nonneg (by grind) hB
  have h1 : a*Bk < 1/2 := by
    false_or_by_contra
    have h2 : 1/2 ≤ a*Bk := by grind
    have h3 := OrderedRing.mul_le_mul_of_nonneg_left h2 h0
    grind
  have h4 := OrderedRing.mul_le_mul_of_nonneg_left hq h0
  grind
#print axioms oneStep

theorem band (a q : R) (ha : a ≤ 2048) (hq : 127/128 ≤ q) (hq1 : q ≤ 1) : a*(1-q) ≤ 16 := by
  have h1 := OrderedRing.mul_le_mul_of_nonneg_right ha (show 0 ≤ 1-q by grind)
  grind
#print axioms band

/-- INPUT line 153: three gains above `log(4/3)` exceed one octave. -/
theorem threeDoublings (x y z : R) (hx : 4/3 < x) (hy : 4/3 < y) (hz : 4/3 < z) : 2 < x*y*z := by
  have h1 := OrderedRing.mul_lt_mul_of_pos_left hy (show 0 < x by grind)
  have h2 : 16/9 < x*y := by grind
  have h3 := OrderedRing.mul_lt_mul_of_pos_left hz (show 0 < x*y by grind)
  grind
#print axioms threeDoublings

/-- INPUT line 317: at the radiation reading `ab=1` with `b` strictly below the envelope, `Psi < 1/a` fails. -/
theorem uvTestFails (a b Psi : R) (ha : 0 < a) (hab : a*b = 1) (hb : b < Psi) : 1 < a*Psi := by
  have := OrderedRing.mul_lt_mul_of_pos_left hb ha; grind
#print axioms uvTestFails

/-- INPUT line 323: at the critical point `1-q ≤ 64/a`, division-free. -/
theorem criticalWeight (a q Bk : R) (ha : 0 < a) (hq : 0 ≤ q) (hB : 0 ≤ Bk) (hc : a*((1-q)/64 + q*Bk) = 1) :
    a*(1-q) ≤ 64 := by
  have := OrderedRing.mul_nonneg (show 0 ≤ a by grind) (OrderedRing.mul_nonneg hq hB)
  grind
#print axioms criticalWeight

/-- INPUT line 323: `x = 2^{2/3}`; `G/d` tends to a number below 2 on the thin soft tail. -/
theorem thinRatio (x : R) (hx : 1 < x) (h3 : x^3 = 4) : 2/3*x < 2*(x-1) := by
  false_or_by_contra
  have h : x ≤ 3/2 := by grind
  have a1 := OrderedRing.mul_le_mul_of_nonneg_left h (show 0 ≤ x by grind)
  have a2 : x*x ≤ 9/4 := by grind
  have a3 := OrderedRing.mul_le_mul_of_nonneg_left a2 (show 0 ≤ x by grind)
  grind
#print axioms thinRatio
end Field
end Check2544

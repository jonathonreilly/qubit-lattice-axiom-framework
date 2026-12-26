import Std
/-! Part B: INPUT (11)-(13), the trap recursion, the forced soft weight, the pointwise bound in (13). -/
set_option autoImplicit false
set_option linter.unusedSectionVars false
namespace Check2544
open Lean.Grind Std
section Field
variable {R : Type} [Field R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

theorem powPos (c : R) (hc : 0 < c) : ∀ n : Nat, 0 < c^n := by
  intro n; induction n with
  | zero => have := OrderedRing.zero_lt_one (R := R); rw [Semiring.pow_zero]; exact this
  | succ n ih => rw [Semiring.pow_succ]; exact OrderedRing.mul_pos ih hc
#print axioms powPos

/-- INPUT (11) iterated; `h j` is `H_{j+1}`: `H_{j+1} a^j ≥ 1`. -/
theorem trapPowers (a : R) (ha : 0 < a) (h : Nat → R) (h0 : h 0 = 1) (trap : ∀ j, h j ≤ a*h (j+1)) :
    ∀ j, 1 ≤ a^j*h j := by
  intro j
  induction j with
  | zero => rw [h0, Semiring.pow_zero]; grind
  | succ j ih =>
    have hp : (0:R) ≤ a^j := by have := powPos a ha j; grind
    have h1 := OrderedRing.mul_le_mul_of_nonneg_left (trap j) hp
    have e : a^(j+1)*h (j+1) = a^j*(a*h (j+1)) := by rw [Semiring.pow_succ, Semiring.mul_assoc]
    rw [e]; exact Std.le_trans ih h1
#print axioms trapPowers

/-- INPUT (12), division-free. `mu j` is the weight of `sqrt x ≤ 2 log(2a) 2^{-j-1}`; `split` is the two-region
bound of the text with the index shifted by one: near region `≤ 64^{-j}`, far region `≤ 1/(2a)` of the previous one. -/
theorem softWeight (a : R) (ha : 0 < a) (h mu : Nat → R) (h0 : h 0 = 1) (trap : ∀ j, h j ≤ a*h (j+1))
    (split : ∀ j, 2*a*(64^(j+1)*h (j+1)) ≤ 2*a*mu (j+1) + 64^(j+1)*h j) :
    ∀ j, (64:R)^(j+1) ≤ 2*(a^(j+1)*mu (j+1)) := by
  intro j
  have hP := trapPowers a ha h h0 trap (j+1)
  have ht := trap j
  have hs := split j
  have p64 := powPos (64:R) (by grind) (j+1)
  have pa := powPos a ha (j+1)
  generalize (64:R)^(j+1) = s at *
  generalize a^(j+1) = p at *
  generalize h (j+1) = H at *
  generalize h j = H0 at *
  generalize mu (j+1) = m at *
  have s1 := OrderedRing.mul_le_mul_of_nonneg_left ht (show 0 ≤ s by grind)
  have s2 : a*(s*H) ≤ a*(2*m) := by grind
  have s3 : s*H ≤ 2*m := by
    false_or_by_contra
    have := OrderedRing.mul_lt_mul_of_pos_left (show 2*m < s*H by grind) ha
    grind
  have s4 := OrderedRing.mul_le_mul_of_nonneg_left s3 (show 0 ≤ p by grind)
  have s5 := OrderedRing.mul_le_mul_of_nonneg_left hP (show 0 ≤ s by grind)
  have e : p*(s*H) = s*(p*H) := by grind
  grind
#print axioms softWeight

/-- INPUT (13): the polynomial is below the cubic Taylor polynomial of `e^{z/2}` for every `z ≥ 0`. -/
theorem taylorBound (z : R) (hz : 0 ≤ z) :
    1 - 4/3*z + 4/15*z^2 ≤ 1 + z/2 + z^2/8 + z^3/48 := by
  have h1 := @OrderedRing.sq_nonneg R _ _ _ _ _ _ (10*z-34)
  have h2 := OrderedRing.mul_nonneg hz (show 0 ≤ (10*z-34)^2 + 7644 by grind)
  grind
#print axioms taylorBound

/-- INPUT line 211 and (14): with `r_L^2 = 3/(28L)` the two bounds in (13) become `d/(4L)` and `d/(56L)`. -/
theorem displacementConstants (L d r2 : R) (hr : 28*L*r2 = 3) :
    4*L*(7/3*r2*d) = d ∧ 56*L*(r2*d/6) = d := by
  constructor <;> grind
#print axioms displacementConstants
/-- INPUT line 155, whole future, ideal soft endpoint: `s` keeps at least 1/64 per doubling, the rest `r` keeps
at most 1/64, and `r 0 ≤ s 0`. Then every later doubling keeps at least 1/128 of the total. -/
theorem noLaterGain (s r : Nat → R) (hr : ∀ j, 0 ≤ r j) (hs : ∀ j, s j ≤ 64*s (j+1))
    (hrest : ∀ j, 64*r (j+1) ≤ r j) (h0 : r 0 ≤ s 0) :
    ∀ j, r j ≤ s j ∧ s j + r j ≤ 128*(s (j+1) + r (j+1)) := by
  have dom : ∀ j, r j ≤ s j := by
    intro j; induction j with
    | zero => exact h0
    | succ j ih => have := hs j; have := hrest j; grind
  intro j
  have := dom j; have := hs j; have := hr (j+1)
  exact ⟨dom j, by grind⟩
#print axioms noLaterGain

/-- With `a ≥ 1024` and positive total this is strictly above the trap line `h j / a` of (11): no gain ever. -/
theorem retentionBeatsTrap (a h h' : R) (ha : 1024 ≤ a) (hp : 0 < h) (hk : h ≤ 128*h') : h < a*h' := by
  have h1 : 0 < h' := by grind
  have := OrderedRing.mul_le_mul_of_nonneg_right ha (show 0 ≤ h' by grind)
  grind
#print axioms retentionBeatsTrap
end Field
end Check2544

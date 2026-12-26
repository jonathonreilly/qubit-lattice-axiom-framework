import Init

/-! Finite Bernstein thinning in the pressure test of row 2054.
    Each trial either keeps the count or adds one to it. -/
namespace ActionPressure
open Lean.Grind

section Algebra
variable {R : Type} [CommRing R]

def trial (p : R) (f : Nat → R) (i : Nat) : R :=
  (1-p)*f i + p*f (i+1)

def trials (p : R) : Nat → (Nat → R) → Nat → R
  | 0, f => f
  | n+1, f => trials p n (trial p f)

theorem trials_linear (p a b : R) (n : Nat) (f g : Nat → R) (k : Nat) :
    trials p n (fun i => a*f i+b*g i) k = a*trials p n f k+b*trials p n g k := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    have step : trial p (fun i => a*f i+b*g i) =
        fun i => a*trial p f i+b*trial p g i := by
      funext i
      unfold trial
      grind
    simp only [trials, step, ih]

/-- Conditional binomial count followed by independent thinning. -/
theorem thinning (x z : R) (n : Nat) (f : Nat → R) (k : Nat) :
    trials x n (fun j => trials z j f k) 0 = trials (x*z) n f k := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    have mix : trial (x*z) f = fun i => (1-x)*f i+x*trial z f i := by
      funext i
      unfold trial
      grind
    have step : trial x (fun j => trials z j f k) =
        fun j => trials z j (trial (x*z) f) k := by
      funext j
      rw [mix, trials_linear]
      rfl
    simp only [trials, step, ih]

/-- Alternating inclusion-exclusion over the available plaquettes. -/
def differences {α : Type} (f : List α → R) : List α → List α → R
  | [], chosen => f chosen
  | a :: rest, chosen => differences f rest (a :: chosen) - differences f rest chosen

theorem differences_const {α : Type} (c : R) (faces chosen : List α) :
    differences (fun _ => c) faces chosen = (if faces.isEmpty then c else 0) := by
  induction faces generalizing chosen with
  | nil => rfl
  | cons a rest ih =>
    simp only [differences, ih, List.isEmpty_cons, Bool.false_eq_true, ite_false]
    grind

theorem differences_add {α : Type} (f g : List α → R) (faces chosen : List α) :
    differences (fun l => f l+g l) faces chosen =
      differences f faces chosen + differences g faces chosen := by
  induction faces generalizing chosen with
  | nil => rfl
  | cons a rest ih =>
    simp only [differences, ih]
    grind

/-- If the two log masses add on all sublists, their mixed coefficient vanishes. -/
theorem forest_split {α β : Type} (f : List α → R) (g : List β → R)
    (a : α) (as : List α) (b : β) (bs : List β) :
    differences (fun xs => differences (fun ys => f xs+g ys) (b::bs) [])
      (a::as) [] = 0 := by
  have cancel (xs : List α) :
      differences (fun ys => f xs + g ys) (b::bs) [] = differences g (b::bs) [] := by
    rw [differences_add (fun _ => f xs) g, differences_const]
    simp
    grind
  simp only [cancel, differences_const, List.isEmpty_cons, Bool.false_eq_true, ite_false]

end Algebra

section Order
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

theorem trial_order (p : R) (hp : 0 ≤ p) (hp' : p ≤ 1) (f g : Nat → R)
    (h : ∀ i, f i ≤ g i) (k : Nat) : trial p f k ≤ trial p g k := by
  have hq : 0 ≤ 1-p := by grind
  have h₀ : 0 ≤ g k-f k := by have := h k; grind
  have h₁ : 0 ≤ g (k+1)-f (k+1) := by have := h (k+1); grind
  have := OrderedRing.mul_nonneg hq h₀
  have := OrderedRing.mul_nonneg hp h₁
  unfold trial
  grind

theorem trials_order (p : R) (hp : 0 ≤ p) (hp' : p ≤ 1) (n : Nat)
    (f g : Nat → R) (h : ∀ i, f i ≤ g i) (k : Nat) :
    trials p n f k ≤ trials p n g k := by
  induction n generalizing f g with
  | zero => exact h k
  | succ n ih => exact ih _ _ (trial_order p hp hp' f g h)

/-- Monotone Bernstein coefficients stay monotone after thinning. -/
theorem thinned_coefficients (z : R) (hz : 0 ≤ z) (hz' : z ≤ 1)
    (f : Nat → R) (increasing : ∀ i, f i ≤ f (i+1)) (j k : Nat) :
    trials z j f k ≤ trials z (j+1) f k := by
  apply trials_order z hz hz' j f (trial z f)
  intro i
  have hd : 0 ≤ f (i+1)-f i := by have := increasing i; grind
  have := OrderedRing.mul_nonneg hz hd
  unfold trial
  grind

/-- Allow four approximation errors after smoothing by the eight-copy law. -/
theorem cut_budget (massBound error mark : R) (hq : 256*error ≤ massBound)
    (hm : 32*mark ≤ massBound+128*error) (hp : 0 ≤ massBound) :
    16*mark ≤ massBound := by grind

/-- The bare endpoint allowance is at most 1/128 of its positive center. -/
theorem magnetic_margin (u a g d tol : R) (hpos : 0 ≤ a*u)
    (scale : 2*u*a = 3*d) (envelope : 4*u^2*g ≤ 1) (allowance : 8*tol = a*g) :
    128*u^3*tol ≤ 6*d := by
  have diff : 0 ≤ 1-4*u^2*g := by grind
  have := OrderedRing.mul_nonneg hpos diff
  have := congrArg (fun v : R => 16*u^3*v) allowance
  grind

end Order

#print axioms trials_linear
#print axioms thinning
#print axioms differences_const
#print axioms differences_add
#print axioms forest_split
#print axioms trial_order
#print axioms trials_order
#print axioms thinned_coefficients
#print axioms cut_budget
#print axioms magnetic_margin
end ActionPressure

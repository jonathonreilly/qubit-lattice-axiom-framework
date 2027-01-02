import Std

namespace AngularPrice

-- Counts and powers in J9, J13, J21 and J25.
theorem counts :
    2 * (4 - 1) = (6 : Nat) ∧ 3 * 2^3 = (24 : Nat) ∧
    3 * (2 * 3) = (18 : Nat) ∧ 2 * 3 = (6 : Nat) ∧
    1 + 2 * 3 = (7 : Nat) ∧ 1 + 2 * 2 + 2 * 3 = (11 : Nat) ∧
    6 + 2 = (8 : Nat) ∧ 8 + 1 < (10 : Nat) ∧ 11 < 2 * (10 : Nat) := by
  decide +kernel
#print axioms counts

theorem channel (x : Rat) : 2*x - x*x = 1 - (1-x)*(1-x) := by
  grind
#print axioms channel

-- k(k-1) ≤ 2(2^k-1), written without subtraction.
theorem exponentialCost (k : Nat) :
    k+1 ≤ 2^k ∧ k*k + 2 ≤ k + 2*2^k := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [Nat.pow_succ]
    obtain ⟨h1,h2⟩ := ih
    grind
#print axioms exponentialCost

theorem productWeight (k : Nat) : k + k*(k-1) = k*k := by
  cases k with
  | zero => rfl
  | succ k =>
    rw [Nat.succ_sub_one]
    grind
#print axioms productWeight

-- Scalar identity in J15 after the three missing-coordinate pairings vanish.
theorem twoCopies (z f a b c : Rat) (ha : z*a = 0)
    (hb : z*b = 0) (hc : z*c = 0) (hf : z*f = z*z) :
    z*((a-f)-(b-f)-(c-f)) = z*z := by
  grind
#print axioms twoCopies

-- Coefficients of a pair of unordered pairs in the sum of stars.
def hit (i k l : Nat) : Nat := if i = k ∨ i = l then 1 else 0
theorem starCount (i j k l : Nat) (h : i < j) (g : k < l) :
    hit i k l + hit j k l =
      (if i = k ∨ i = l ∨ j = k ∨ j = l then 1 else 0) +
      (if i = k ∧ j = l then 1 else 0) := by
  unfold hit
  split <;> split <;> split <;> split <;> omega
#print axioms starCount

theorem starCost (L Z r s t u : Rat) :
    (2*L*Z+r)+(2*L*Z+s)+(L*L*Z+t)+2*Z+u =
    (L*L+4*L+2)*Z+(r+s+t+u) := by
  grind
#print axioms starCost

-- Cross term cancellation in the sum of two squared norms.
theorem separatedBlocks (a b c d : Rat) (h : a*b = c*d) :
    (a+b)*(a+b)+(c-d)*(c-d) = a*a+b*b+c*c+d*d := by
  grind
#print axioms separatedBlocks

theorem heatExponent (a R C v ell : Rat)
    (h : a*R = 2*ell) (g : 2*C*a*v = R) :
    -a*R + C*a*a*v = -ell := by
  have h' : a * (2*C*a*v) = a*R := congrArg (a * ·) g
  grind
#print axioms heatExponent

-- Window arithmetic in normalized units, x = J/(2 I).
theorem pairPrice (x a z : Rat) (ha : 0 ≤ a) (hz : 0 ≤ z)
    (h : x*x ≤ a*x + z*z) : 2*x ≤ 2*(a+z) := by
  by_cases hh : x ≤ a+z
  · grind
  · have h1 : 0 < x-z := by grind
    have h2 : 0 < x-a-z := by grind
    have h3 := Rat.mul_pos h1 h2
    have h4 := Rat.mul_nonneg hz (show 0 ≤ 2*x-a-2*z by grind)
    grind
#print axioms pairPrice

abbrev Atom := Rat × Rat
def valid (t : Atom) := 0 ≤ t.2 ∧ (t.1 = 0 ∨ 1 ≤ t.1)
def response (t : Atom) := t.1*t.2
def partners (t : Atom) := (t.1-1)*response t
def lost (K : Rat) (t : Atom) := if K+1 ≤ t.1 then response t else 0
def amount (f : Atom → Rat) : List Atom → Rat
  | [] => 0
  | t :: ts => f t + amount f ts

-- Rational versions for integer degrees. K+1 protects the endpoint k=K.
theorem tail (ts : List Atom) (K : Rat)
    (h : ∀ t ∈ ts, valid t) :
    K * amount (lost K) ts ≤ amount partners ts := by
  induction ts with
  | nil => simp [amount]
  | cons t ts ih =>
    have ht := ih (fun s hs => h s (by simp [hs]))
    obtain ⟨hw,hd⟩ := h t (by simp)
    have hn : 0 ≤ response t := Rat.mul_nonneg (by grind) hw
    have he : K * lost K t ≤ partners t := by
      unfold lost partners
      split
      · have hp := Rat.mul_nonneg (show 0 ≤ t.1-1-K by grind) hn
        grind
      · rcases hd with hz | hp
        · simp [response, hz]
        · have he' := Rat.mul_nonneg (show 0 ≤ t.1-1 by grind) hn
          grind
    simp only [amount]
    grind
#print axioms tail

theorem retention (K I J lost : Rat) (hk : 0 < K)
    (a : K*lost ≤ J) (b : 2*J ≤ K*I) :
    I ≤ 2*(I-lost) := by
  apply Rat.le_of_mul_le_mul_left _ hk
  grind
#print axioms retention

theorem intersect (good bad joint n : Nat)
    (h : good ≤ joint + bad) (a : 2 * bad ≤ n) (b : n ≤ good) :
    n ≤ 2 * joint := by
  omega
#print axioms intersect

theorem effectivePrice (s t c w H U d : Rat)
    (hc : 0 ≤ c) (h : c*H ≤ U) (g : U ≤ d*(s-t))
    (area : w*t ≤ H) :
    (d+w*c)*t ≤ d*s := by
  have aux := Rat.mul_nonneg hc (show 0 ≤ H-w*t by grind)
  grind
#print axioms effectivePrice

-- Expanding by all possible choices of hit sites in J24.
def subsets : List Rat → List (List Rat)
  | [] => [[]]
  | x :: xs => subsets xs ++ (subsets xs).map (x :: ·)

def prod : List Rat → Rat
  | [] => 1
  | x :: xs => x * prod xs

def mass : List (List Rat) → Rat
  | [] => 0
  | s :: ss => prod s + mass ss

theorem massAdd (ss tt : List (List Rat)) :
    mass (ss ++ tt) = mass ss + mass tt := by
  induction ss with
  | nil => simp only [List.nil_append, mass]; grind
  | cons s ss ih =>
    simp only [List.cons_append, mass, ih]
    grind
#print axioms massAdd

theorem massMul (x : Rat) (ss : List (List Rat)) :
    mass (ss.map (x :: ·)) = x * mass ss := by
  induction ss with
  | nil => simp [mass]
  | cons s ss ih =>
    simp only [List.map_cons, mass, prod, ih]
    grind
#print axioms massMul

theorem expansion (xs : List Rat) :
    mass (subsets xs) = prod (xs.map (1 + ·)) := by
  induction xs with
  | nil => decide +kernel
  | cons x xs ih =>
    rw [subsets, massAdd, massMul, ih, List.map_cons, prod]
    grind
#print axioms expansion

-- The Hausdorff count is for two endpoints of q in the union
-- of two spatial balls, with three spatial directions.
theorem ballCount (r : Nat) : (2*(3*r^3))^2 = 36*r^6 := by
  grind
#print axioms ballCount

end AngularPrice

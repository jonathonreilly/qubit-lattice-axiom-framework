import Std

/-!
Check 2563 (Jc).  Finite algebra used by the checker's own derivations, by routes
different from `Price.lean` where one was available.  Rational and natural-number
statements only.  Nothing here formalises an operator estimate, a conditional
Wilson measure, a polar integral or a limit.
-/

namespace CheckJ

theorem sqNonneg (r : Rat) : 0 ≤ r*r := by
  by_cases h : 0 ≤ r
  · exact Rat.mul_nonneg h h
  · have h' : 0 ≤ -r := by grind
    have h2 := Rat.mul_nonneg h' h'
    grind
#print axioms sqNonneg

-- (J2).  t stands for a spectral value of K*K.  One-site factor 2t - t^2 ≤ 1.
theorem channelOne (t : Rat) : 2*t - t*t ≤ 1 := by
  have h := sqNonneg (1 - t)
  grind
#print axioms channelOne

-- Checker's remark N1: the active part t - t^2 is at most 1/4.
theorem channelQuarter (t : Rat) : 4*(t - t*t) ≤ 1 := by
  have h := sqNonneg (1 - 2*t)
  grind
#print axioms channelQuarter

-- (J3), weight k(k-1): the sharp constant is 6/7, attained at k = 3.
-- 7 k (k-1) ≤ 6 (2^k - 1), written without subtraction.
theorem sharpAux (k : Nat) :
    7*(k+3) ≤ 3*2^(k+3) ∧ 7*((k+3)*(k+3)) + 6 ≤ 7*(k+3) + 6*2^(k+3) := by
  induction k with
  | zero => decide
  | succ k ih =>
    obtain ⟨h1, h2⟩ := ih
    have e : 2^(k+1+3) = 2 * 2^(k+3) := by
      rw [show k+1+3 = (k+3)+1 by omega, Nat.pow_succ]; omega
    have sq : (k+1+3)*(k+1+3) = (k+3)*(k+3) + 2*k + 7 := by grind
    rw [e, sq]
    omega
#print axioms sharpAux

theorem sharpCost (k : Nat) : 7*(k*k) + 6 ≤ 7*k + 6*2^k := by
  match k with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | k+3 => exact (sharpAux k).2
#print axioms sharpCost

theorem sharpAttained : 7*(3*3) + 6 = 7*3 + 6*2^3 := by decide
#print axioms sharpAttained

-- (J29): k/(2^k - 1) decreases for k ≥ 1.  With p in place of 2^k:
-- (k+1)(p - 1) ≤ k(2p - 1), written without subtraction.
theorem tailStep (k p : Nat) (hk : 1 ≤ k) : (k+1)*p + k ≤ k*(2*p) + (k+1) := by
  have h2 : k + 1 ≤ 2*k := by omega
  have h3 : (k+1)*p ≤ (2*k)*p := Nat.mul_le_mul_right p h2
  have h4 : (2*k)*p = k*(2*p) := by grind
  omega
#print axioms tailStep

-- J:579-583: on degrees k ≥ K+1 one has K k ≤ k (k-1).
theorem tailDegree (K k : Nat) (h : K + 1 ≤ k) : K * k ≤ k * (k - 1) := by
  have h1 : K ≤ k - 1 := by omega
  calc K * k = k * K := Nat.mul_comm K k
    _ ≤ k * (k - 1) := Nat.mul_le_mul_left k h1
#print axioms tailDegree

theorem leOfSqLe (u v : Rat) (hv : 0 ≤ v) (h : u*u ≤ v*v) : u ≤ v := by
  by_cases hh : u ≤ v
  · exact hh
  · have h1 : 0 < u - v := by grind
    have h2 : 0 < u + v := by grind
    have h3 := Rat.mul_pos h1 h2
    grind
#print axioms leOfSqLe

-- (J27) by completing the square.  x = J/(2I), s stands for a number with s^2 ≥ D w.
theorem price (x D A w s : Rat) (hD : 0 ≤ D) (hA : 0 ≤ A) (hs : 0 ≤ s)
    (hw : D*w ≤ s*s) (h : x*x ≤ D*(A*x + w)) : x ≤ D*A + s := by
  have hDA : 0 ≤ D*A := Rat.mul_nonneg hD hA
  have hc : 0 ≤ (D*A)*s := Rat.mul_nonneg hDA hs
  have key : (2*x - D*A)*(2*x - D*A) ≤ (D*A + 2*s)*(D*A + 2*s) := by grind
  have h5 := leOfSqLe (2*x - D*A) (D*A + 2*s) (by grind) key
  grind
#print axioms price

-- P (14) and (2) on one window, from the five facts used, without division.
-- S = S_{hn}, S' = S_{(h+1)n}, w = n a.
theorem window (S S' H I J U M d lam w : Rat)
    (hU : 0 ≤ U) (hM : 0 ≤ M) (hlam : 0 ≤ lam)
    (cs : I*I ≤ U*(I+J)) (hJ : J ≤ M*I) (hloss : U ≤ d*(S - S'))
    (hresp : lam*H ≤ I) (harea : w*S' ≤ H) :
    (d*(1+M) + w*lam)*S' ≤ d*(1+M)*S := by
  have hIU : I ≤ (1+M)*U := by
    by_cases h0 : I ≤ (1+M)*U
    · exact h0
    · have hpos : 0 < I - (1+M)*U := by grind
      have hUM : 0 ≤ (1+M)*U := Rat.mul_nonneg (by grind) hU
      have hIpos : 0 < I := by grind
      have h1 := Rat.mul_pos hIpos hpos
      have h2 := Rat.mul_nonneg hU (show 0 ≤ M*I - J by grind)
      grind
  have h3 := Rat.mul_nonneg hlam (show 0 ≤ H - w*S' by grind)
  have h4 := Rat.mul_nonneg (show 0 ≤ 1+M by grind) (show 0 ≤ d*(S - S') - U by grind)
  grind
#print axioms window

-- Subtraction of two exceptional counts from a candidate count (finite stage).
theorem survive (c g e1 e2 t : Nat) (h : c ≤ g + e1 + e2) (hc : t ≤ c)
    (h1 : 4*e1 ≤ t) (h2 : 4*e2 ≤ t) : t ≤ 2*g := by
  omega
#print axioms survive

-- I (61): successive log drops are counted at most twice.
def drops (L : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => drops L n + (L n - L (n+2))

theorem telescope (L : Nat → Rat) (n : Nat) :
    drops L n = L 0 + L 1 - L n - L (n+1) := by
  induction n with
  | zero => simp only [drops]; grind
  | succ n ih => simp only [drops, ih]; grind
#print axioms telescope

theorem twice (L : Nat → Rat) (n : Nat) (h01 : L 1 ≤ L 0) (hn : L (n+1) ≤ L n) :
    drops L n ≤ 2*(L 0 - L (n+1)) := by
  rw [telescope]; grind
#print axioms twice

def total : List Rat → Rat
  | [] => 0
  | d :: ds => d + total ds

def big (B : Rat) : List Rat → Rat
  | [] => 0
  | d :: ds => (if B < d then 1 else 0) + big B ds

theorem markov (B : Rat) (ds : List Rat) (h : ∀ d ∈ ds, 0 ≤ d) :
    B * big B ds ≤ total ds := by
  induction ds with
  | nil => simp only [big, total]; grind
  | cons d ds ih =>
    have ih' := ih (fun e he => h e (by simp [he]))
    have hd := h d (by simp)
    simp only [big, total]
    split <;> grind
#print axioms markov

-- (J17): the coefficient of ⟨u_p, u_q⟩ in the sum of squared stars, for unordered pairs
-- p = {i<j}, q = {k<l}.  Exhaustive over five labels (four suffice for every pattern).
def meet (i j k l : Nat) : Nat :=
  (if i = k then 1 else 0) + (if i = l then 1 else 0) +
  (if j = k then 1 else 0) + (if j = l then 1 else 0)

def starOK (i j k l : Nat) : Bool :=
  decide (i < j → k < l →
    meet i j k l =
      (if i = k ∨ i = l ∨ j = k ∨ j = l then 1 else 0) + (if i = k ∧ j = l then 1 else 0))

theorem starFin :
    ((List.range 5).all fun i => (List.range 5).all fun j =>
      (List.range 5).all fun k => (List.range 5).all fun l => starOK i j k l) = true := by
  decide +kernel
#print axioms starFin

-- (J14): total coefficient.  Stars 4 L Z, disjoint pairs (L^2 + 2) Z.
theorem fourCopy (L Z : Rat) : 4*L*Z + (L*L + 2)*Z = (L*L + 4*L + 2)*Z := by
  grind
#print axioms fourCopy

-- §6.3: both ends of q in the union of two balls with at most 24 r^3 links each;
-- ordered choices, and the exponents used in (J13), (J21), (J25).
theorem countPairs (r : Nat) : (2*(24*r^3)) * (2*(24*r^3)) = 2304 * r^6 := by
  grind
#print axioms countPairs

theorem exponents :
    1 + 2*2 + 2*3 = (11 : Nat) ∧ 11 < 2*(6 : Nat) ∧ 6 + 2 + 1 < (10 : Nat) ∧
    1 + 6 = (7 : Nat) ∧ 6*3 = (18 : Nat) ∧ 3*2^3 = (24 : Nat) := by
  decide
#print axioms exponents

-- (J19): exponent with α D = 2 ℓ and 4 C ℓ v = D^2, ℓ = ω log D ≠ 0.
theorem heat (a D C v l : Rat) (hl : l ≠ 0) (h1 : a*D = 2*l) (h2 : 4*C*l*v = D*D) :
    -(a*D) + C*a*a*v = -l := by
  have e1 : (a*D)*(a*D) = (2*l)*(2*l) := by rw [h1]
  have e2 : a*a*(4*C*l*v) = a*a*(D*D) := by rw [h2]
  have e3 : 4*l*(C*a*a*v) = 4*l*l := by grind
  have e4 : 4*l*(C*a*a*v - l) = 0 := by grind
  have e5 : C*a*a*v - l = 0 := by
    rcases Rat.mul_eq_zero.mp e4 with h | h
    · rcases Rat.mul_eq_zero.mp h with h' | h'
      · grind
      · exact absurd h' hl
    · exact h
  grind
#print axioms heat

-- Checker's new argument N3 (unchecked as an argument): its scalar step.
-- y = max(Δ, Δ^-)/I, x = J/(2I), T a bound for S_h/I, s^2 ≥ y T.
theorem directRate (x y d A T s : Rat) (hy : 0 ≤ y) (hd : 0 ≤ d) (hA : 0 ≤ A)
    (hs : 0 ≤ s) (hT : y*T ≤ s*s) (hp : x*x ≤ y*(A*x + T))
    (hU : 1 ≤ d*y*(1 + 2*x)) : 1 ≤ d*y*(1 + 2*(y*A + s)) := by
  have hx := price x y A T s hy hA hs hT hp
  have hdy : 0 ≤ d*y := Rat.mul_nonneg hd hy
  have h3 := Rat.mul_nonneg hdy (show 0 ≤ (y*A + s) - x by grind)
  grind
#print axioms directRate

end CheckJ

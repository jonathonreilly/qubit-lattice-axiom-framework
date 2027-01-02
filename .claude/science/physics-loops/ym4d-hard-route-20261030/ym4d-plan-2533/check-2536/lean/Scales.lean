import Std

/- Check 2536. Own encoding of the finite inputs of PLAN §1.2-1.4 and of the cited hole theorem.
   Integers scaled by common denominators; general lemmas where PLAN uses a general statement.
   Nothing here is a statement about a field theory. -/
namespace Scales2536

/-- Hole theorem, units a/16 = 1, everything multiplied by 4, K = 4|k| arbitrary.
    Both tips lie in the zero region 9/4-|k| < w < 31/4; the point (3,k,y), |y|<=4, is strictly inside
    the double cone; the dependence ball from |w|<1/2 at time 3 has radius < 4. -/
theorem tips (K : Int) (hK : 0 ≤ K) :
    (9 - K < 30 ∧ (30 : Int) < 31) ∧ (9 - (K + 80) < 10 - 80 ∧ (10 - 80 : Int) < 31) ∧
    ((20 : Int)*20 < 25*25) ∧ ((16 : Int) < 30 - 12) ∧
    ((80 : Int)*80 + 16*16 < (12 - (10 - 80))*(12 - (10 - 80))) ∧ ((12 : Int) + 2 < 16) := by
  omega
#print axioms tips

/-- (1): values of f = log C at t,2t,3t,4t. -/
theorem balance (f1 f2 f3 f4 : Int) :
    2*(f1 - f2) - (f2 - f4) = 2*(f1 + f3 - 2*f2) + (f2 + f4 - 2*f3) ∧
    (f1 + f3 - 2*f2) = (f1 - f2) - (f2 - f3) := by
  omega
#print axioms balance

/-- Concentric tents: larger half width dominates pointwise. -/
theorem tents (h H x : Int) (hh : h ≤ H) : max 0 (h - x) ≤ max 0 (H - x) := by
  omega
#print axioms tents

/-- d(3t/2) <= (3/2) d(t) and d(t) < 2X give d(3t/2) < 4X (X = 2^k). -/
theorem levelAbove (d d' X : Int) (h1 : d < 2*X) (h2 : 2*d' ≤ 3*d) (hX : 0 < X) : d' < 4*X := by
  omega
#print axioms levelAbove

/-- Scaled geometric column: 2^(n-1) * sum_{m<n} 2^(-m) = 2^n - 1, for every n. -/
def geo : Nat → Nat
  | 0 => 0
  | n+1 => 2*geo n + 1
theorem geoSum (n : Nat) : geo n + 1 = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [geo, Nat.pow_succ]; omega
#print axioms geoSum
/-- Hence each column is < 8 (i>=1, first entry 4) and < 4 (i=0, first entry 2). -/
theorem columns (n : Nat) : 4*geo n < 4*2^n ∧ 2*geo n < 2*2^n := by
  have := geoSum n; omega
#print axioms columns

/-- One step with 2B <= d. -/
theorem step (d B : Int) (h : 2*B ≤ d) : 3*d ≤ 2*(2*d - B) := by omega
#print axioms step
/-- A third visit to the level [X,2X) is impossible. -/
theorem thirdVisit (X a b c : Int) (hX : 0 < X) (ha : X ≤ a) (hb : 3*a ≤ 2*b) (hc : 3*b ≤ 2*c) :
    2*X < c := by omega
#print axioms thirdVisit

/-- Summation over visits, for all lengths. e is the series, l the level of the j-th visit. -/
def sum (e : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => sum e n + e n
theorem sum_mono (e : Nat → Nat) (a b : Nat) (h : a ≤ b) : sum e a ≤ sum e b := by
  induction b with
  | zero => have : a = 0 := by omega
            subst this; exact Nat.le_refl _
  | succ b ih =>
    by_cases hb : a = b+1
    · subst hb; exact Nat.le_refl _
    · have h1 := ih (by omega)
      have h2 : sum e (b+1) = sum e b + e b := rfl
      omega
#print axioms sum_mono
theorem strictSub (e s : Nat → Nat) (hs : ∀ j, s j + 1 ≤ s (j+1)) (n : Nat) :
    sum (fun j => e (s j)) n ≤ sum e (s n) := by
  induction n with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    have h1 := sum_mono e (s n + 1) (s (n+1)) (hs n)
    have h2 : sum e (s n + 1) = sum e (s n) + e (s n) := rfl
    have h3 : sum (fun j => e (s j)) (n+1) = sum (fun j => e (s j)) n + e (s n) := rfl
    omega
#print axioms strictSub
/-- At most two visits per level (l(j+2) >= l(j)+1): the visited terms cost at most twice the series. -/
theorem twoVisits (e l : Nat → Nat) (hl : ∀ j, l j + 1 ≤ l (j+2)) (n : Nat) :
    sum (fun j => e (l (2*j))) n + sum (fun j => e (l (2*j+1))) n
      ≤ sum e (l (2*n)) + sum e (l (2*n+1)) := by
  have h1 := strictSub e (fun j => l (2*j)) (fun j => hl (2*j)) n
  have h2 := strictSub e (fun j => l (2*j+1)) (fun j => hl (2*j+1)) n
  exact Nat.add_le_add h1 h2
#print axioms twoVisits

/-- exp(2z) >= 1+2z+2z^2 >= 1/(1-z) for 0<=z<=1/2: the polynomial part of log(1-z) >= -2z. -/
theorem logPart {R : Type} [Lean.Grind.CommRing R] (z : R) :
    (1 - z)*(1 + 2*z + 2*z^2) - 1 = z*(1 - 2*z^2) := by grind
#print axioms logPart
theorem logPartSign : (1 : Rat) - 2*(1/2)^2 > 0 := by decide +kernel
#print axioms logPartSign

/-- Converse for (H): [X/2, 3*2X] lies in the four dyadic intervals from X/2 to 8X. -/
theorem fourIntervals (X : Int) (hX : 0 < X) : 6*X < 8*X ∧ 8*X = 2*(2*(2*(2*X))) - 8*X := by omega
#print axioms fourIntervals

/-- With 2.718 < e < 2.7183: 6 log 2 > 4 and 4 < 10 log 2 < 8. So levels 0,1 of (H) are empty and d* is in level 2. -/
theorem levels : (27183/10000 : Rat)^4 < 2^6 ∧ (27183/10000 : Rat)^4 < 2^10 ∧ (2 : Rat)^10 < (2718/1000)^8 := by
  decide +kernel
#print axioms levels

/-- Thin tail exp(-1/s): (2x-1-y)/(x-1) > 0.15 where x^3=4, y^3=9; rational enclosures. And b^3 = 27/4. -/
theorem thinTail :
    (15873/10000 : Rat)^3 < 4 ∧ (4 : Rat) < (15875/10000)^3 ∧ (9 : Rat) < (20801/10000)^3 ∧
    (15/100 : Rat)*(15875/10000 - 1) < 2*(15873/10000) - 1 - 20801/10000 ∧ (3 : Rat)^3/4 = 27/4 := by
  decide +kernel
#print axioms thinTail

/-- m_phys >= (2 m_W)/16. -/
theorem eighth : (2 : Rat)/16 = 1/8 := by decide +kernel
#print axioms eighth

end Scales2536

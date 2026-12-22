import Std
/-! Finite and algebraic steps of (K12)-(K18), stated as implications and proved for all rational inputs. -/
namespace Steps
/-- (K13), last step: with 0 <= m <= min(1, 32 r p) and r >= 1, (1+32r^2) m <= 1056 min(r^2, r^3 p). -/
theorem price (r p m : Rat) (hr : 1 ≤ r) (hm : 0 ≤ m) (h1 : m ≤ 1) (h2 : m ≤ 32*r*p) :
    (1+32*r^2)*m ≤ 1056*r^2 ∧ (1+32*r^2)*m ≤ 1056*(r^3*p) := by
  have r1 : 0 ≤ (r-1)*(r+1) := Rat.mul_nonneg (by grind) (by grind)
  have r2 : 0 ≤ r^2 := by grind
  have a1 : (1+32*r^2)*m ≤ (33*r^2)*m := Rat.mul_le_mul_of_nonneg_right (by grind) hm
  have a2 : (33*r^2)*m ≤ (33*r^2)*1 := Rat.mul_le_mul_of_nonneg_left h1 (by grind)
  have a3 : (33*r^2)*m ≤ (33*r^2)*(32*r*p) := Rat.mul_le_mul_of_nonneg_left h2 (by grind)
  constructor <;> grind
#print axioms price

def num : Nat → Rat
  | 0 => 0
  | k+1 => num k + 1
theorem num_nonneg (k : Nat) : 0 ≤ num k := by
  induction k with
  | zero => simp [num]
  | succ k ih => simp only [num]; grind
#print axioms num_nonneg
/-- a sequence with nonnegative second differences and value 0 at 0: s(k)/k does not decrease -/
theorem slope (s : Nat → Rat) (n : Nat) (h0 : s 0 = 0)
    (hc : ∀ k, k < n → 2*s (k+1) ≤ s k + s (k+2)) :
    ∀ k, k ≤ n → num (k+1) * s k ≤ num k * s (k+1) := by
  intro k
  induction k with
  | zero => intro _; simp [num, h0]
  | succ k ih =>
    intro hk
    have i1 := ih (by omega)
    have c1 := hc k (by omega)
    have n0 := num_nonneg k
    have c2 : 0 ≤ (num k + 1) * (s k + s (k+2) - 2*s (k+1)) := Rat.mul_nonneg (by grind) (by grind)
    simp only [num] at *; grind
#print axioms slope
/-- discrete maximum principle behind (K14): nonnegative second differences on layers 1..n, zero at both ends, imply s <= 0 -/
theorem below (s : Nat → Rat) (n : Nat) (h0 : s 0 = 0) (h1 : s (n+1) = 0)
    (hc : ∀ k, k < n → 2*s (k+1) ≤ s k + s (k+2)) : ∀ i, i ≤ n → s (n+1-i) ≤ 0 := by
  have sl := slope s n h0 hc
  intro i
  induction i with
  | zero => intro _; simp [h1]
  | succ i ih =>
    intro hi
    have h := ih (by omega)
    have e : n+1-i = (n+1-(i+1))+1 := by omega
    rw [e] at h
    have g := sl (n+1-(i+1)) (by omega)
    have nn := num_nonneg (n+1-(i+1))
    have up : num (n+1-(i+1)) * s ((n+1-(i+1))+1) ≤ 0 := by
      have := Rat.mul_nonneg nn (show 0 ≤ - s ((n+1-(i+1))+1) by grind); grind
    rcases (Rat.le_total (a := s (n+1-(i+1))) (b := 0)) with q | q
    · exact q
    · have pos : 0 ≤ num (n+1-(i+1)) * s (n+1-(i+1)) := Rat.mul_nonneg nn q
      simp only [num] at g; grind
#print axioms below

/-- (K13): two-step resolvent identity for symmetric 3x3 matrices D, V that need not commute.
    b = (D+V)p and D u = V p, so D^{-1} b = p+u. -/
theorem twoStep (a b c d e f A B C D E F p q r u v w : Rat)
    (h1 : a*u+b*v+c*w = A*p+B*q+C*r) (h2 : b*u+d*v+e*w = B*p+D*q+E*r) (h3 : c*u+e*v+f*w = C*p+E*q+F*r) :
    let x := (a*p+b*q+c*r)+(A*p+B*q+C*r)
    let y := (b*p+d*q+e*r)+(B*p+D*q+E*r)
    let z := (c*p+e*q+f*r)+(C*p+E*q+F*r)
    x*(p+u)+y*(q+v)+z*(r+w) = (x*p+y*q+z*r) + (p*(A*p+B*q+C*r)+q*(B*p+D*q+E*r)+r*(C*p+E*q+F*r))
      + (u*(A*p+B*q+C*r)+v*(B*p+D*q+E*r)+w*(C*p+E*q+F*r)) := by
  intro x y z; simp only [x, y, z]; grind
#print axioms twoStep

/-- (K11) to (K12): s = sqrt P_low, x^2 = R, y^2 = P_all. -/
theorem absorb (P Q R s x y : Rat) (hs : 0 ≤ s) (_ : 0 ≤ x) (_ : 0 ≤ y) (hR : x^2 = R) (hP : y^2 = P)
    (h : s ≤ x + y/2) (hc : P ≤ s^2 + 2*Q) : P ≤ 4*(Q+R) := by
  have t : s*s ≤ (x+y/2)*(x+y/2) := by
    have a := Rat.mul_le_mul_of_nonneg_left h hs
    have b := Rat.mul_le_mul_of_nonneg_right h (show 0 ≤ x+y/2 by grind)
    grind
  have q : 0 ≤ (x-y/2)*(x-y/2) := by
    rcases (Rat.le_total (a := 0) (b := x-y/2)) with k | k
    · exact Rat.mul_nonneg k k
    · have := Rat.mul_nonneg (show 0 ≤ -(x-y/2) by grind) (show 0 ≤ -(x-y/2) by grind); grind
  grind
#print axioms absorb

/-- (K18): sqrt P_all - sqrt K <= sqrt(P_all-K) when K <= P_all. -/
theorem roots (x y d : Rat) (hy : 0 ≤ y) (hxy : y ≤ x) (hd : 0 ≤ d) (h : x^2 - y^2 ≤ d^2) : x - y ≤ d := by
  rcases (Rat.le_total (a := x-y) (b := d)) with k | k
  · exact k
  · have a : 0 ≤ (x-y-d)*(x-y+d) := Rat.mul_nonneg (by grind) (by grind)
    have b : 0 ≤ (x-y)*y := Rat.mul_nonneg (by grind) hy
    have e : (x-y-d)*(x-y+d) = 0 := by grind
    rcases Rat.mul_eq_zero.mp e with z | z <;> grind
#print axioms roots

/-- exponent in (K16) with the radius of (K17): if 262144 r^4 L <= beta then beta/(8192 r^4) >= 32 L, stated without division -/
theorem exponent (R L b : Rat) (h : 262144*R*L ≤ b) : 32*L*(8192*R) ≤ b := by grind
#print axioms exponent
/-- one-arc reserve by the rotated trial law: with alpha = q/(5+q) the value is (5-4q)/(5+q), at least 1/6 on [0,1] -/
theorem trial (q s : Rat) (hs : s*(5+q) = 1) :
    1-(1-q*s)^2*q-5*(q*s)^2 = (5-4*q)*s ∧ (q ≤ 1 → 5+q ≤ 6*(5-4*q)) := by
  constructor
  · have : s*5 = 1 - s*q := by grind
    grind
  · intro h; grind
#print axioms trial
end Steps

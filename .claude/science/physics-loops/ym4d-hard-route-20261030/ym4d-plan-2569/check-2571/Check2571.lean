import Std

/- Row 2571, check 0 of the row 2569 plan. Own statements, exact algebra only.
   No Hilbert space, spectrum, continuation or physical hypothesis is formalized here. -/
namespace Check2571
open Std Lean.Grind
open Lean.Grind.OrderedRing Lean.Grind.OrderedAdd

/- Sign of one term of i * (d_b T_{cd}) under the conjugating reflection in axis a:
   -1 from conjugating i, and -1 for each index equal to a. Index 0 is time. -/
def sgn (a : Fin 4) (l : List (Fin 4)) : Int :=
  l.foldl (fun s b => if b = a then -s else s) (-1)

theorem reflections :
    sgn 0 [2,0,3] = 1 ∧ sgn 0 [3,0,2] = 1 ∧ sgn 1 [2,0,3] = -1 ∧ sgn 1 [3,0,2] = -1 := by decide
#print axioms reflections

-- M a c = d_c T_{0a}. W a b = d_a T_{0b} - d_b T_{0a}. rot = generator x_i e_j - x_j e_i at the origin.
def dl (a b : Fin 3) : Int := if a = b then 1 else 0
def W (M : Fin 3 → Fin 3 → Int) (a b : Fin 3) : Int := M b a - M a b
def rot (i j : Fin 3) (M : Fin 3 → Fin 3 → Int) (a c : Fin 3) : Int :=
  dl c i * M a j - dl c j * M a i + dl a i * M j c - dl a j * M i c

theorem curl_rotation (M : Fin 3 → Fin 3 → Int) (i j k : Fin 3)
    (h1 : i ≠ j) (h2 : j ≠ k) (h3 : i ≠ k) : W (rot i j M) i k = W M j k := by
  simp [W, rot, dl, h1, h2, h3, Ne.symm h1, Ne.symm h2, Ne.symm h3]
#print axioms curl_rotation

section Ordered
variable {R : Type} [CommRing R] [LE R] [LT R] [IsLinearOrder R] [LawfulOrderLT R] [OrderedRing R]

theorem cancel_pos {a b c : R} (hc : 0 < c) (h : a * c ≤ b * c) : a ≤ b := by
  apply Classical.byContradiction; intro hn
  have hlt : b < a := by grind
  have h2 := mul_lt_mul_of_pos_right hlt hc
  grind
#print axioms cancel_pos

theorem pow_nonneg' {a : R} (h : 0 ≤ a) : ∀ n : Nat, 0 ≤ a ^ n
  | 0 => by have : (0:R) ≤ 1 := by grind
            grind
  | n+1 => by have := mul_nonneg (pow_nonneg' h n) h
              grind
#print axioms pow_nonneg'

theorem mul_le_mul' {a b c d : R} (h1 : a ≤ b) (h2 : c ≤ d) (ha : 0 ≤ a) (hd : 0 ≤ d) : a*c ≤ b*d :=
  Std.IsPreorder.le_trans _ _ _ (mul_le_mul_of_nonneg_left h2 ha) (mul_le_mul_of_nonneg_right h1 hd)
#print axioms mul_le_mul'

/- m j = |A^j v| for a symmetric operation on an invariant span. -/
theorem ratio (m : Nat → R) (h0 : ∀ j, 0 ≤ m j)
    (hc : ∀ j, m (j+1) * m (j+1) ≤ m j * m (j+2)) : ∀ n, m 1 * m n ≤ m 0 * m (n+1)
  | 0 => by grind
  | n+1 => by
      have ih := ratio m h0 hc n
      by_cases hp : 0 < m (n+1)
      · have a1 := mul_le_mul_of_nonneg_left (hc n) (h0 1)
        have a2 := mul_le_mul_of_nonneg_right ih (h0 (n+2))
        apply cancel_pos hp
        have e1 : m 1 * m (n+1) * m (n+1) = m 1 * (m (n+1) * m (n+1)) := by grind
        have e2 : m 1 * (m n * m (n+2)) = m 1 * m n * m (n+2) := by grind
        have e3 : m 0 * m (n+1+1) * m (n+1) = m 0 * m (n+1) * m (n+2) := by grind
        rw [e1, e3]
        exact Std.IsPreorder.le_trans _ _ _ a1 (e2 ▸ a2)
      · have hz : m (n+1) = 0 := by have := h0 (n+1); grind
        have := mul_nonneg (h0 0) (h0 (n+1+1))
        rw [hz]; grind
#print axioms ratio

theorem root_step (m : Nat → R) (h0 : ∀ j, 0 ≤ m j)
    (hc : ∀ j, m (j+1) * m (j+1) ≤ m j * m (j+2)) : ∀ n, m 1 ^ (n+1) ≤ m 0 ^ n * m (n+1)
  | 0 => by grind
  | n+1 => by
      have ih := root_step m h0 hc n
      have a1 := mul_le_mul_of_nonneg_left ih (h0 1)
      have a2 := mul_le_mul_of_nonneg_left (ratio m h0 hc (n+1)) (pow_nonneg' (h0 0) n)
      have e1 : m 1 ^ (n+1+1) = m 1 * m 1 ^ (n+1) := by grind
      have e2 : m 1 * (m 0 ^ n * m (n+1)) = m 0 ^ n * (m 1 * m (n+1)) := by grind
      have e3 : m 0 ^ (n+1) * m (n+1+1) = m 0 ^ n * (m 0 * m (n+1+1)) := by grind
      rw [e1, e3]
      exact Std.IsPreorder.le_trans _ _ _ a1 (e2 ▸ a2)
#print axioms root_step

/- Step (6) to (2): the cost E of the end words enters once, whatever the length n. -/
theorem ends_cost_once (m d : Nat → R) (E : R) (h0 : ∀ j, 0 ≤ m j)
    (hc : ∀ j, m (j+1) * m (j+1) ≤ m j * m (j+2)) (hE : ∀ j, m j ^ 4 ≤ E * d j) (n : Nat) :
    (m 1 ^ (n+1)) ^ 4 ≤ (m 0 ^ n) ^ 4 * (E * d (n+1)) := by
  have a := root_step m h0 hc n
  have hl := pow_nonneg' (h0 1) (n+1)
  have hr := mul_nonneg (pow_nonneg' (h0 0) n) (h0 (n+1))
  have s2 := mul_le_mul' a a hl hr
  have s4 := mul_le_mul' s2 s2 (mul_nonneg hl hl) (mul_nonneg hr hr)
  have t := mul_le_mul_of_nonneg_left (hE (n+1)) (pow_nonneg' (pow_nonneg' (h0 0) n) 4)
  have e1 : (m 1 ^ (n+1)) ^ 4 = m 1 ^ (n+1) * m 1 ^ (n+1) * (m 1 ^ (n+1) * m 1 ^ (n+1)) := by grind
  have e2 : (m 0 ^ n) ^ 4 * m (n+1) ^ 4 =
      m 0 ^ n * m (n+1) * (m 0 ^ n * m (n+1)) * (m 0 ^ n * m (n+1) * (m 0 ^ n * m (n+1))) := by grind
  rw [e1]
  exact Std.IsPreorder.le_trans _ _ _ s4 (e2 ▸ t)
#print axioms ends_cost_once

/- Square root of (t+is)^2+v^2 = (x+iy)^2, y = q s, including the cancellation of s. -/
theorem radius (x y t v s q : R) (hs : 0 < s) (re : x*x - y*y = t*t + v*v - s*s)
    (im : x*y = t*s) (hy : y = q*s) : (1-q*q)*(t*t+v*v+q*q*(s*s)) = v*v := by
  have h : x*q*s = t*s := by grind
  have l1 : x*q ≤ t := cancel_pos hs (by grind)
  have l2 : t ≤ x*q := cancel_pos hs (by grind)
  have h2 : x*q = t := by grind
  grind
#print axioms radius

/- Boost of a cell and of the exterior unit band: U = b D, h = b^2 D, D >= 1. -/
theorem cell_boost (h D b : R) (hb : 0 ≤ b) (hD : 1 ≤ D) (e : b*b*D = h) :
    (b*D)*(b*D) = h*D ∧ b*(b*D) = h ∧ b ≤ b*D := by
  have := mul_le_mul_of_nonneg_left hD hb
  refine ⟨?_, ?_, ?_⟩ <;> grind
#print axioms cell_boost

/- From (13) with R_j^5 = 4^5 q, tail weight t, q^2 t = 1, to the normalized recurrence (16). -/
theorem normalise (B q K x x' e t : R) (hB : 0 ≤ B) (hq : 0 ≤ q) (ht : q*q*t = 1)
    (h : x' ≤ K*q*(x*x+e*e*t)) : B*q*x' ≤ K*B*((q*x)*(q*x)+e*e) := by
  have a := mul_le_mul_of_nonneg_left h (mul_nonneg hB hq)
  have e1 : B*q*(K*q*(x*x+e*e*t)) = K*B*((q*x)*(q*x)+e*e*(q*q*t)) := by grind
  rw [e1, ht] at a
  grind
#print axioms normalise

theorem stays (L M e : R) (z : Nat → R) (hL : 0 ≤ L) (hM : 0 ≤ M) (he : 0 ≤ e)
    (h0 : z 0 ≤ M*e) (hz : ∀ j, 0 ≤ z j) (rec : ∀ j, z (j+1) ≤ L*(z j*z j + e*e))
    (small : L*(M*M+1)*e ≤ M) : ∀ j, z j ≤ M*e
  | 0 => h0
  | j+1 => by
      have ih := stays L M e z hL hM he h0 hz rec small j
      have sq := mul_le_mul' ih ih (hz j) (mul_nonneg hM he)
      have a1 : L*(z j*z j + e*e) ≤ L*(M*e*(M*e) + e*e) := mul_le_mul_of_nonneg_left (by grind) hL
      have a2 := mul_le_mul_of_nonneg_right small he
      have e1 : L*(M*e*(M*e) + e*e) = L*(M*M+1)*e*e := by grind
      exact Std.IsPreorder.le_trans _ _ _ (rec j) (Std.IsPreorder.le_trans _ _ _ a1 (e1 ▸ a2))
#print axioms stays

/- Real part identity used in the second derivation of (12). -/
theorem laplace (a e : R) : (1+a)*(a*a+e*e) - a*((1+a)*(1+a)+e*e) = e*e - a - a*a := by grind
#print axioms laplace

/- Its lower bound: for e >= 2 and 0 <= 4a <= e. -/
theorem laplace_bound (a e : R) (ha : 0 ≤ a) (h1 : 4*a ≤ e) (h2 : 2 ≤ e) :
    3*(((1+a)*(1+a)+e*e)*(a*a+e*e)) ≤ 16*(e*e*(e*e-a-a*a)) := by
  have he : 0 ≤ e := by grind
  have p0 := mul_nonneg he he
  have k1 := mul_le_mul_of_nonneg_right h2 he
  have k2 := mul_le_mul' h1 h1 (by grind) he
  have k3 := mul_le_mul' (show 4*(1+a) ≤ 3*e by grind) (show 4*(1+a) ≤ 3*e by grind) (by grind) (by grind)
  have u1 : 16*((1+a)*(1+a)+e*e) ≤ 25*(e*e) := by grind
  have u2 : 16*(a*a+e*e) ≤ 17*(e*e) := by grind
  have n1 : 0 ≤ 16*((1+a)*(1+a)+e*e) := by
    have := mul_nonneg (show 0 ≤ 1+a by grind) (show 0 ≤ 1+a by grind); grind
  have u3 := mul_le_mul' u1 u2 n1 (by grind)
  have l1 : 13*(e*e) ≤ 16*(e*e-a-a*a) := by grind
  have l2 := mul_le_mul_of_nonneg_left l1 p0
  have q0 := mul_nonneg p0 p0
  grind
#print axioms laplace_bound

theorem pair_normal (t c : R) : (2*t)^10*(3*c) = 3*2^10*(t^10*c) := by grind
#print axioms pair_normal
end Ordered

theorem tail_exact (j : Nat) : 2^(20*j) = (2^10)^j * (2^10)^j := by
  rw [← Nat.pow_mul, ← Nat.pow_add]; congr 1; omega
#print axioms tail_exact

/- N = 19 already fails the matching at j = 1, so N = 20 is the least exponent for these radii. -/
theorem tail_minimal : ¬ ((2^10)^1 * (2^10)^1 ≤ 2^(19*1)) := by decide
#print axioms tail_minimal

theorem charge_cost (j : Nat) : (4^(j+1))^5 = 4^5 * (2^10)^j := by
  rw [show (4:Nat) = 2^2 from rfl, ← Nat.pow_mul, ← Nat.pow_mul, ← Nat.pow_mul, ← Nat.pow_mul, ← Nat.pow_add]
  congr 1; omega
#print axioms charge_cost

end Check2571

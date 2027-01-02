import Std

/- Finite identities for E. Cleared algebra over a commutative ring.
   The integral and probability inputs to these certificates are on paper. -/
namespace Dip2574
open Std Lean.Grind

theorem dimensions :
    2 + 4 + 2 + 2 = 10 ∧ 2 + 4 = 6 ∧ 6+2 = 8 ∧
    2 * 5 = 10 ∧ 10-8 = 2 ∧ 2 * 2^8 = (2^9 : Nat) ∧
    2 * 4 = 8 ∧ 2 + 4*2 = 10 ∧ 12 - 10 = 2 ∧ 4 < (12 : Nat) := by decide
#print axioms dimensions

section Algebra
variable {R : Type} [CommRing R]

theorem second_radial (q u : R) :
    5 * (q^2-u) + 15*q^2 = 20*(q^2-u) + 15*u := by grind
#print axioms second_radial

-- D(D-6)I with D=2u d/du. The difference is u times the integrated identity.
theorem radial_ode (u I J K : R) :
    (-10*u*J + 15*u^2*K) - 6*(-5*u*J) - 4*u*I =
       u*(20*J + 15*u*K - 4*I) := by grind
#print axioms radial_ode

-- The second physical-time proof with the common 4 pi r^6/(t E) removed.
theorem physical_radial (r E t : R) :
    (2*r^2*t - 7*E) + (7*E - 2*t*r^2) = 0 := by grind
#print axioms physical_radial

-- Multiply the 00 decomposition and (3) by 24.
theorem stress_cost (u I a b : R) :
    4*u*I*(3*a+2*b) = 8*u*I*b+12*u*I*a := by grind
#print axioms stress_cost

-- Clear 3 from dR in the axial components. Null entries cancel as well.
theorem spin_only (s n a b z : R) :
    let r := 3*a + 2*b
    let A := n^2*r+z
    let H := n*(n+s)*r+3*n*s*b+z
    let K := n^2*r+9*n*s*a+z
    3*H-2*A-K = 15*n*s*b := by
  dsimp
  grind
#print axioms spin_only

theorem primitive_cost (V F : R) :
    12*F + 2*V = 2*(6*F+V) := by grind
#print axioms primitive_cost

-- Pair sum and difference from the reflected projections. b is the real cross term.
theorem pair_readout (a b c : R) :
    (a + 2*b + c) + (a - 2*b + c) = 2*(a+c) ∧
    a-b+b-c = a-c := by
  constructor <;> grind
#print axioms pair_readout

-- Orbit weights l,r and unnormalized score l-r.
theorem orbit_flip (l r x y : R) :
    l*(x-y) + r*(y-x) = (l-r)*(x-y) ∧
    (l*(l-r)+r*(r-l))*(l+r) = l*(l-r)^2+r*(r-l)^2 ∧
    (l+r)^2-(l-r)^2 = 4*l*r := by
  constructor
  · grind
  constructor <;> grind
#print axioms orbit_flip

theorem signed_dilation (a c l : R) :
    (1+l)*(a-c)-(l-1)*(a+c)=2*(a-l*c) ∧
    (a+c)+(a-c)=2*a ∧ (a+c)-(a-c)=2*c := by
  constructor
  · grind
  constructor <;> grind
#print axioms signed_dilation

theorem derivative_cost (I Z tau : R) :
    4 * (25*I-5*(Z+8*I)) + (9*8*I + 9*Z + tau) =
         12*I + tau - 11*Z := by grind
#print axioms derivative_cost

theorem conditional_cost (w q : R) :
    q-(1-w)*q = w*q ∧ (1-w)-(1-w)^2 = w*(1-w) := by
  constructor <;> grind
#print axioms conditional_cost

-- Cost of completing the square in (20). Multiply by theta^2.
theorem projected_square (p q d t : R) :
    (t^2*q - 2*t*d + p) - (1-t^2)*p = t*(t*(p+q) - 2*d) := by grind
#print axioms projected_square

-- A finite walk with steps -1,0,0,+1. The operator is not divided by four.
def walk (F : Int → R) : Nat → Int → R
  | 0, i => F i
  | n+1, i => walk F n (i-1) + 2 * walk F n i + walk F n (i+1)

-- Holds for every step count, under the Chebyshev three-term identity.
theorem filter (F : Int → R) (x : R)
    (h : ∀ i : Int, F (i-1) + F (i+1) = 2*(2*x-1)*F i)
    (n : Nat) (i : Int) :
    walk F n i = (4*x)^n * F i := by
  induction n generalizing i with
  | zero => rw [walk, Semiring.pow_zero, Semiring.one_mul]
  | succ n ih =>
    rw [walk, ih, ih, ih, Semiring.pow_succ]
    have step := h i
    generalize (4*x)^n = b
    calc
      _ = b*((F (i-1)+F (i+1))+2*F i) := by grind
      _ = _ := by rw [step]; grind
#print axioms filter

-- Binomial finite differences on a geometric progression.
def diff (F : Nat → R) : Nat → Nat → R
  | 0, j => F j
  | n+1, j => diff F n j - diff F n (j+1)

theorem monomial (r : R) (n j : Nat) :
    diff (fun i => r^i) n j = r^j*(1-r)^n := by
  induction n generalizing j with
  | zero => rw [diff, Semiring.pow_zero, Semiring.mul_one]
  | succ n ih =>
    rw [diff, ih, ih, Semiring.pow_succ r j, Semiring.pow_succ (1-r) n]
    grind
#print axioms monomial

theorem mellin (z : R) :
    (-2*z)*(-2*z-6) = 4*z*(z+3) := by grind
#print axioms mellin
end Algebra

theorem coeff_step (h k c : Nat) (hh : h ≤ c) (hk : k ≤ 7*c) :
    6*k + h ≤ 7*(7*c) := by omega
#print axioms coeff_step

section Sums
variable {R : Type} [CommRing R] [LE R] [LT R] [IsLinearOrder R]
  [LawfulOrderLT R] [OrderedRing R]

def leftSum (x : Nat → R) : Nat → R
  | 0 => 0
  | n+1 => leftSum x n + x n

-- z contains the octave sup times the averaging constant.
-- b j denotes B(t_{a-1+j}).
theorem telescope (b z : Nat → R) (h : ∀ j, z j ≤ b j - b (j+2)) (n : Nat) :
    leftSum z n ≤ b 0 + b 1 - b n - b (n+1) := by
  induction n with
  | zero => rw [leftSum]; grind
  | succ n ih =>
    rw [leftSum]
    have hn := h n
    grind
#print axioms telescope

theorem octave (b z : Nat → R) (h : ∀ j, z j ≤ b j - b (j+2))
    (hb : ∀ j, b (j+1) ≤ b j) (n : Nat) :
    leftSum z n ≤ 2*(b 0-b (n+1)) := by
  have t := telescope b z h n
  have h0 := hb 0
  have hn := hb n
  grind
#print axioms octave
end Sums

end Dip2574

import Std
/- Finite algebra in the written conditional argument. No analytic assertions. -/
namespace WilsonLower
open Std Lean.Grind
open Lean.Grind.OrderedRing Lean.Grind.OrderedAdd

-- Through five, an even nonconstant invariant with at least two jets.
theorem jet_weights (i j rest : Nat) (limit : i+2+(j+2)+rest ≤ 5)
    (even : (i+j+rest) % 2 = 0) : i = 0 ∧ j = 0 ∧ rest = 0 := by omega
#print axioms jet_weights

-- Symmetry of coefficients in the order 12,13,14,23,24,34.
theorem edges (a b c d e f : Rat) (flip : a = -a ∧ b = -d ∧ c = -e ∧ f = -f)
    (other : b = c) : a=0 ∧ c=b ∧ d= -b ∧ e= -b ∧ f=0 := by grind
#print axioms edges

theorem residual_orders (k l : Int) (hk : k ≥ 9) (hl : l ≥ 4) :
    k-4 ≥ 5 ∧ (k-4)+(l-4) ≥ 5 ∧ 5*4-1 > 4*4 := by omega
#print axioms residual_orders

-- j=log t, h=log radius, without log factors.
theorem boost_costs (j h : Int) (hj : j ≥ 0) (hh : h ≤ 0) :
    (4*j - 2*j - 3*j + 4*h) + 2*j - 2*h = j + 2*h ∧
    (4*j - 4*j - j + 6*h) + 2*j - 2*h ≤ j + 2*h ∧
    (4*j - 6*j + 8*h) + 2*j - 2*h ≤ j + 2*h := by omega
#print axioms boost_costs

-- d=2^-n, L=2^n, doubled exponents. T=sqrt R, R rounded up from eps^-4.
theorem dyadic (n k r : Int) (h : 4*k ≤ r) :
    n + 3*n + 2*n - 2*n = 4*n ∧
    4*k - 12*(r-2*k) ≤ -20*k ∧ 2*r - 12*(r-k) ≤ -28*k := by omega
#print axioms dyadic

theorem taper_slack (l : Nat) (large : l ≥ 6) : 3*l + 6 ≤ 4*l := by omega
#print axioms taper_slack

theorem mass_shift (j n : Int) :
    2*n - 2*(n+2*j) = -4*j ∧ j-3*j-4*j = -6*j ∧
    3*j - 2*j - 6*j = -5*j ∧ j-4*j-5*j = -8*j := by omega
#print axioms mass_shift

theorem adaptive (i j : Int) (h : 3*i ≤ j) :
    3*i-j ≤ 0 ∧ 3*i-(j+1) = (3*i-j)-1 ∧ 3*i - 2*i = i := by omega
#print axioms adaptive

-- Homogeneous inequalities with denominators cleared.
theorem deficit (q p a e : Int) (ha : p-e ≤ a) :
    q ≤ a + max 0 (q-p) + e ∧ (p ≥ q → 2*a < q → q < 2*e) := by omega
#print axioms deficit

variable {R : Type} [CommRing R]

-- Ordered minus reverse at a symmetric pair of arguments.
theorem reversal (m f g : R) :
    m*f + (-m)*g - (m*g + (-m)*f) = 2*(m*f+(-m)*g) := by grind
#print axioms reversal

-- Coordinate Hessian for the quotient in (18), after taking expectations.
-- h=E[Y], i=E[Y w], j=E[Y z], k=E[Y w z], c=E[w z].
theorem centered (h i j k c w z : R) :
    k - h*c - z*(i-h*w) - w*(j-h*z) =
    k - i*z - j*w + 2*h*w*z - h*c := by grind
#print axioms centered

theorem plaquette (a b c d : R) :
    4*(a^2+b^2+c^2+d^2)-(a+b+c+d)^2 =
    (a-b)^2+(a-c)^2+(a-d)^2+(b-c)^2+(b-d)^2+(c-d)^2 := by grind
#print axioms plaquette

theorem cut_counts : (4:Nat)*6=24 ∧ 2*3=6 := by decide
#print axioms cut_counts

theorem tree_count (s : R) :
    (4*(s-1)*s^3-s^4+1) - 3*(s-1)^2*s^2 = 2*s^3-3*s^2+1 := by grind
#print axioms tree_count

theorem rotor (a b c d : R) :
    (a^2+b^2+c^2+d^2)^2 = (a^2-b^2-c^2-d^2)^2 +
    (2*a*b)^2 + (2*a*c)^2 + (2*a*d)^2 := by grind
#print axioms rotor

theorem weak_constants :
    (15:Rat)/4-(3/2)^2=3/2 ∧ (2:Rat)*(3/2)/3=1 ∧
    (3:Rat)/2/6^2=1/24 ∧ ((1:Rat)-2/6)^2=4/9 ∧
    ((1:Rat)-(1-1)/6)*(-1-(1-1)/6)= -1 := by decide +kernel
#print axioms weak_constants

-- Q = p^2 I - p p^t, C=3(Qk)(Qk)^t-Q(k^t Q k).
-- x=p^2, y=k^2, z=p.k.
theorem transverse (x y z : R) :
    x*z - z*x = 0 ∧
    3*(x^2*y-2*x*z*z+z^2*x) - (4*x-x)*(x*y-z^2) = 0 ∧
    z^2*z - z*(y*x+z*z) + y*z*x = 0 ∧
    4*z^2-2*z*z+y*x=2*z^2+y*x := by grind
#print axioms transverse

theorem incoming (s z : R) (h : 2*z= -s) :
    2*(2*z^2) = s^2 := by
  have e : 2*(2*z^2)=(2*z)^2 := by grind
  rw [e,h]
  grind
#print axioms incoming

-- The two coefficients of k.A(k,p), and its trace with four diagonal entries.
theorem tensor_leg (x y z : R) :
    z^2-z*z=0 ∧ -z*y+y*z=0 ∧
    z^2-z*z+y*x+z^2+z^2 = 2*z^2+y*x := by grind
#print axioms tensor_leg

-- Lie derivatives along the three quaternion directions applied twice.
def turn (a b c x y z w : R) : R × R × R × R :=
  (-a*y-b*z-c*w, a*x+b*w-c*z, b*x+c*y-a*w, c*x+a*z-b*y)

theorem second_turn (a b c x y z w : R) :
    let v := turn a b c x y z w
    let l := -(a^2+b^2+c^2)
    turn a b c v.1 v.2.1 v.2.2.1 v.2.2.2 = (l*x, l*y, l*z, l*w) := by
  simp [turn]
  constructor
  · grind
  constructor
  · grind
  constructor <;> grind
#print axioms second_turn

end WilsonLower

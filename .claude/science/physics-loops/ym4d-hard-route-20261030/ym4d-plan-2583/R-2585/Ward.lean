import Std

namespace R2585

-- Unit-quaternion chord and product, with squared Euclidean norms.
theorem chord (a b c d : Int) :
    (1-a)^2+b^2+c^2+d^2 = 2*(1-a)+(a^2+b^2+c^2+d^2-1) := by
  grind
#print axioms chord

theorem quaternion_norm (a b c d e f g h : Int) :
    (a*e-b*f-c*g-d*h)^2+(a*f+b*e+c*h-d*g)^2+
    (a*g-b*h+c*e+d*f)^2+(a*h+b*g-c*f+d*e)^2 =
    (a^2+b^2+c^2+d^2)*(e^2+f^2+g^2+h^2) := by
  grind
#print axioms quaternion_norm

-- Dotting a commutator of imaginary quaternions with the input.
theorem skew (a b c x y z : Int) :
    x*(y*c-z*b-b*z+c*y)+y*(z*a-x*c-c*x+a*z)+
      z*(x*b-y*a-a*y+b*x) = 0 := by
  grind
#print axioms skew

-- Squared norm lost when averaging two paths, one coordinate.
theorem pair_loss (a b : Int) :
    2*(a^2+b^2)-(a+b)^2 = (a-b)^2 := by
  grind
#print axioms pair_loss

-- Mesh refinement discrepancy after dividing by mesh, common integer grid.
theorem refine (v : Nat → Nat) (c : Nat)
    (h : ∀ k, v (k+1) ≤ v k + 2*c) (j : Nat) :
    v j ≤ v 0 + j*(2*c) := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.succ_mul]
    have hj := h j
    omega
#print axioms refine

-- Scalar part of the localization estimate. Average the endpoint weights.
theorem edge_square (a b u v : Int) :
    2*(v-u)*(b*v-a*u) = (a+b)*(v-u)^2+(b-a)*(v^2-u^2) := by
  grind
#print axioms edge_square

-- Centered adjoint product, with the exact second difference left over.
theorem face_center (a b c u v : Int) :
    2*((a+b)*u-(b+c)*v) =
      4*b*(u-v) - (c-a)*(u+v) + (a+c-2*b)*(u-v) := by
  grind
#print axioms face_center

theorem move_again (a b c u v : Int) :
    (a+b)*u-(b+c)*v = 2*b*(u-v)+(a-b)*u-(c-b)*v := by
  grind
#print axioms move_again

theorem oriented_cross (a b : Int) :
    (a-b)^2 = a^2 + b^2 - 2*a*b := by
  grind
#print axioms oriented_cross

-- D times the link count, and the coefficient in (L) after multiplying by 2.
theorem geometry (D : Nat) :
    D*(2*D)^3=8*D^4 ∧ 4*(2*D)*3=2*(12*D) := by
  constructor <;> grind
#print axioms geometry

-- Sum of the exponential series through n, multiplied by n!.
def expNum (x : Nat) : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*expNum x n + x^(n+1)
def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

theorem window : 5041 * fac 15 < expNum 9 15 ∧ 640 < 5041 ∧
    3*18=2*27 ∧ 2*18-27=9 ∧ 18 ≤ 21 ∧ 21 ≤ 27 := by
  decide +kernel
#print axioms window

-- The power constraints for the error terms of (B), (I), (II).
theorem scale (k l R β : Nat) (hk : k ≤ R) (hl : l ≤ R) (hb : R^4 ≤ β) :
    k^3*l ≤ β ∧ R^2*R^2 ≤ β := by
  constructor
  · have h1 : k^3 ≤ R^3 := Nat.pow_le_pow_left hk 3
    exact Nat.le_trans (Nat.mul_le_mul h1 hl) (by simpa [Nat.pow_succ] using hb)
  · rw [← Nat.pow_add]
    exact hb
#print axioms scale

-- At a separated split the filter can be replaced by a full moment here.
-- Algebra of the vacuum subtraction and the variance in a probability grid.
theorem variance (n a b p : Int) :
    (n+p)*(n*a-b*b) + p*b*b = n*((n+p)*a-b*b) := by
  grind
#print axioms variance

end R2585

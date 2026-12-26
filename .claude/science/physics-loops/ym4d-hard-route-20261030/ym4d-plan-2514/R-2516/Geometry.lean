import Std
namespace Geometry
-- x = Tr_2 U. Tr_2(U^2) = x^2-2. The two thresholds have the same distance from the ends.
theorem threshold (z e : Int) :
    (z-2)^2 - (2-e)^2 = (z-e)*(z-(4-e)) := by
  grind
#print axioms threshold

theorem traces (a b c d : Int) :
    a*a + b*c + c*b + d*d = (a+d)^2 - 2*(a*d-b*c) := by
  grind
#print axioms traces

-- Adjoint quaternion rotation diagonal; check against the squared trace up to the sphere relation.
theorem adjoint (a b c d : Int) :
    (a^2+b^2-c^2-d^2)+(a^2-b^2+c^2-d^2)+(a^2-b^2-c^2+d^2) =
    (2*a)^2-(a^2+b^2+c^2+d^2) := by grind
#print axioms adjoint

-- Coordinates of the commutator for skew matrices, in the three cyclic positions.
def cross (u v : Int × Int × Int) : Int × Int × Int :=
  (u.2.1*v.2.2-u.2.2*v.2.1, u.2.2*v.1-u.1*v.2.2, u.1*v.2.1-u.2.1*v.1)
def dot (u v : Int × Int × Int) : Int :=
  u.1*v.1 + u.2.1*v.2.1 + u.2.2*v.2.2

theorem cross_commutator (u v w : Int × Int × Int) :
    cross (cross u v) w =
    ((cross u (cross v w)).1 - (cross v (cross u w)).1,
     (cross u (cross v w)).2.1 - (cross v (cross u w)).2.1,
     (cross u (cross v w)).2.2 - (cross v (cross u w)).2.2) := by
  simp [cross]
  grind
#print axioms cross_commutator

theorem pairing (u v : Int × Int × Int) :
    dot (cross u (1,0,0)) (cross v (1,0,0)) +
    dot (cross u (0,1,0)) (cross v (0,1,0)) +
    dot (cross u (0,0,1)) (cross v (0,0,1)) = 2*dot u v := by
  simp [dot, cross]
  grind
#print axioms pairing

theorem lengths : 4*4+2 = 18 ∧ 2*4 ≤ 18 ∧ 2*4 + 1 < 12 := by decide +kernel
#print axioms lengths

-- A centered low indicator L and a centered upper contaminant U.
theorem complements (p q x y : Int) :
    ((1-p) - (1-x)) * ((p+q)-(x+y)) =
    -((p-x)^2) - (p-x)*(q-y) := by grind
#print axioms complements

-- Spatial orientations independent of colour. Eigenvalue on the constant vector and on a difference.
theorem eigen (a b : Int) :
    2*(a-b) - 6*(a+2*b) = -4*a-14*b ∧
    2*(3*a+6*b) - 3*(2*(a-b)) = 18*b := by omega
#print axioms eigen
end Geometry
